#!/usr/bin/env python3
"""Read-only independent audit of a saved Euler-support census.

No facet-pairing or gluing enumeration is launched. Transition weights
are checked by a rollback union-find, independently of the runner's
successor-orbit calculation. The checkpoint is read once as a snapshot.
"""

import argparse
from fractions import Fraction
import hashlib
from itertools import product
import json
from math import prod
from pathlib import Path

try:
    from regina import engine as regina
except ImportError:
    import regina


TRANSITIONS = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))


def union_find_euler_count(face_mates):
    """Count transitions without closing an alternating cycle too early."""
    dart_count = len(face_mates)
    chamber_count = dart_count // 4
    parent = list(range(dart_count))
    sizes = [1] * dart_count
    changes = []
    components = dart_count

    def root(dart):
        while parent[dart] != dart:
            dart = parent[dart]
        return dart

    def join(first, second):
        nonlocal components
        first, second = root(first), root(second)
        if first == second:
            return False
        if sizes[first] < sizes[second]:
            first, second = second, first
        changes.append((second, first, sizes[first]))
        parent[second] = first
        sizes[first] += sizes[second]
        components -= 1
        return True

    def restore(snapshot):
        nonlocal components
        while len(changes) > snapshot:
            child, ancestor, old_size = changes.pop()
            parent[child] = child
            sizes[ancestor] = old_size
            components += 1

    for dart, mate in enumerate(face_mates):
        if dart < mate:
            assert join(dart, mate)

    def extend(chamber):
        if chamber == chamber_count:
            return int(components == 1)
        answer = 0
        for transition in TRANSITIONS:
            snapshot = len(changes)
            valid = True
            for position, (first, second) in enumerate(transition):
                merged = join(4 * chamber + first, 4 * chamber + second)
                if not merged and not (
                    chamber == chamber_count - 1 and position == 1 and components == 1
                ):
                    valid = False
                    break
            if valid:
                answer += extend(chamber + 1)
            restore(snapshot)
        return answer

    return extend(0)


def load_snapshot(path):
    if not path.exists():
        return [], None
    data = path.read_bytes()
    lines = data.splitlines(keepends=True)
    if lines and not lines[-1].endswith(b"\n"):
        lines.pop()  # A live writer may be appending this record.
    return [json.loads(line) for line in lines], hashlib.sha256(data).hexdigest()


def audit(prefix, require_complete=False):
    metadata_path = prefix.with_name(prefix.name + "-pairings.json")
    checkpoint_path = prefix.with_name(prefix.name + "-checkpoints.jsonl")
    metadata_bytes = metadata_path.read_bytes()
    metadata = json.loads(metadata_bytes)
    chamber_count = metadata["N"]
    assert metadata["regina"] == regina.versionString()
    records = metadata["pairings"]
    assert len(records) == metadata["canonical_pairings"]
    canonical_strings = set()
    total_weight = 0

    for index, record in enumerate(records):
        assert record["pairing"] == index
        text_representation = record["text_rep"]
        assert text_representation not in canonical_strings
        canonical_strings.add(text_representation)
        assert (
            hashlib.sha256(text_representation.encode()).hexdigest() == record["sha256"]
        )
        pairing = regina.FacetPairing3.fromTextRep(text_representation)
        assert pairing.size() == chamber_count and pairing.isCanonical()
        face_mates = [
            4 * pairing.dest(chamber, face).simp + pairing.dest(chamber, face).facet
            for chamber, face in product(range(chamber_count), range(4))
        ]
        assert face_mates == record["face_mates"]
        assert all(
            0 <= mate < 4 * chamber_count and mate != dart and face_mates[mate] == dart
            for dart, mate in enumerate(face_mates)
        )
        automorphism_count = len(pairing.findAutomorphisms())
        assert automorphism_count == record["automorphisms"]
        transition_count = union_find_euler_count(face_mates)
        assert transition_count == record["euler_transitions"]
        weight = Fraction(4 * chamber_count * transition_count, automorphism_count)
        assert weight.denominator == 1 and weight > 0
        assert weight.numerator == record["matching_mass"]
        total_weight += weight.numerator

    assert total_weight == metadata["matching_mass"]
    assert total_weight == prod(range(1, 2 * chamber_count, 2))
    rows, checkpoint_digest = load_snapshot(checkpoint_path)
    seen = set()
    supported_weight = completed_weight = supported_count = exhausted_count = 0
    for row in rows:
        index = row["pairing"]
        assert index not in seen and 0 <= index < len(records)
        seen.add(index)
        record = records[index]
        assert row["N"] == chamber_count and row["regina"] == metadata["regina"]
        assert row["graph_sha256"] == record["sha256"]
        assert row["matching_mass"] == record["matching_mass"]
        assert row["flags"] == {
            "orientable_only": True,
            "finite_only": True,
            "purge": "none",
        }
        assert 0 <= row["recognition_calls"] <= row["callbacks"]
        completed_weight += record["matching_mass"]
        if row["status"] == "supported":
            assert row["search_returned_normally"] is False
            triangulation = regina.Triangulation3.fromIsoSig(row["witness_isosig"])
            assert triangulation.size() == chamber_count
            assert triangulation.isValid() and triangulation.isClosed()
            assert triangulation.isOrientable() and not triangulation.isIdeal()
            assert triangulation.isSphere()
            canonical, _ = regina.FacetPairing3(triangulation).canonical()
            assert canonical.textRep() == record["text_rep"]
            supported_count += 1
            supported_weight += record["matching_mass"]
        else:
            assert row["status"] == "exhausted"
            assert row["search_returned_normally"] is True
            assert row["witness_isosig"] is None
            exhausted_count += 1

    complete = len(seen) == len(records)
    if require_complete:
        assert complete, "The saved search is not yet complete."
    return {
        "N": chamber_count,
        "canonical_supports_audited": len(records),
        "independently_checked_matching_mass": total_weight,
        "completed_snapshot_rows": len(rows),
        "sphere_witnesses_validated": supported_count,
        "exhausted_records_checked": exhausted_count,
        "complete": complete,
        "q_lower": str(Fraction(supported_weight, total_weight)),
        "q_upper": str(
            Fraction(supported_weight + total_weight - completed_weight, total_weight)
        ),
        "q_exact": str(Fraction(supported_weight, total_weight)) if complete else None,
        "metadata_sha256": hashlib.sha256(metadata_bytes).hexdigest(),
        "checkpoint_snapshot_sha256": checkpoint_digest,
        "scope": "Weights and positive witnesses independently checked; negative exhaustiveness audited from the runner, not rerun.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prefix", type=Path, required=True)
    parser.add_argument("--require-complete", action="store_true")
    arguments = parser.parse_args()
    print(json.dumps(audit(arguments.prefix, arguments.require_complete), indent=2))


if __name__ == "__main__":
    main()
