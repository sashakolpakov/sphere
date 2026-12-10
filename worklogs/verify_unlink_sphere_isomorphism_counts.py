#!/usr/bin/env python3
"""Exact sphere census for the repository's three-tetrahedron unlink cover.

Replay from the repository root, with Regina on Python's import path:
  python3 -B worklogs/verify_unlink_sphere_isomorphism_counts.py --max-degree 8
Regina 7.4 was used for the saved result.

Only the sphere subfamily of this particular cover construction is enumerated.
For c=(0,...,d-1), enumerate A with |A|+|A^{-1}c|=d-1 and put B=A^{-1}c.
There are Cat(d) such pairs. Every transitive sphere pair has full-cycle product;
conjugating that product to c leaves exactly the cyclic rotation ambiguity.
Thus rotation orbits count covers with projection but without a marked sheet.
Regina isoSig then forgets the projection and counts bare triangulations.

The gluing data and lift are imported, not retyped, from verify_branched_base.py.
Every geodesic pair is built and checked; every distinct bare output is recognized
by isSphere. There is no normal-surface recognition cutoff. Assertions are actual
errors (not merely printed mismatch counters), and incomplete output says so.
As a separate coverage check, all transitive labelled pairs through degree five
are built by default, their integral homology is tested, and their sphere-output
isoSig sets are compared with the fixed-product enumeration.
"""

import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
from itertools import permutations
import json
from math import comb, factorial, gcd
from pathlib import Path
import platform
import random
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from verify_branched_base import ROWS, count_cycles, lift, transitive

try:
    from regina import engine as regina
    regina.Triangulation3
except (ImportError, AttributeError):
    import regina


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def inverse(p):
    ans = [0] * len(p)
    for i, j in enumerate(p):
        ans[j] = i
    return tuple(ans)


def rotate(p, shift):
    """Conjugate p by c**shift, where c(i)=i+1 modulo d."""
    d = len(p)
    return tuple((p[(i - shift) % d] + shift) % d for i in range(d))


def canonical_pair(a, b):
    """Canonical simultaneous conjugacy representative of a transitive pair."""
    encodings = []
    for root in range(len(a)):
        order = [root]
        index = {root: 0}
        for old in order:
            for dest in (a[old], b[old]):
                if dest not in index:
                    index[dest] = len(order)
                    order.append(dest)
        require(len(order) == len(a), "Pair is not transitive")
        encodings.append((tuple(index[a[i]] for i in order),
                          tuple(index[b[i]] for i in order)))
    return min(encodings)


def decode_bare_pair(tri):
    """Recover both directed monodromies using only the bare physical table.

    No tetrahedron indices, vertex labels, orientation, or source marking are
    assumed. Degrees are physical edge degrees, but endpoints below are local
    tetrahedron corners. In particular two appearances of one true vertex must
    not be collapsed when recognizing the local degree-five pattern.
    """
    n = tri.size()
    require(n % 3 == 0, "Bare table does not have 3d tetrahedra")
    kinds = {}
    b3 = {}
    for tet in tri.tetrahedra():
        high = [set(regina.Edge3.edgeVertex[e]) for e in range(6)
                if tet.edge(e).degree() == 5]
        disjoint = bool(high) and all(not (high[i] & high[j])
                                     for i in range(len(high)) for j in range(i))
        if disjoint:
            kinds[tet.index()] = "A"
        elif any(tet.edge(e).degree() == 1 for e in range(6)):
            kinds[tet.index()] = "C"
        else:
            kinds[tet.index()] = "B"
            require(len(high) == 2 and len(high[0] & high[1]) == 1,
                    "B degree-five local corners do not determine B3")
            b3[tet.index()] = next(iter(high[0] & high[1]))
    require(Counter(kinds.values()) == {"A": n // 3, "B": n // 3, "C": n // 3},
            "Bare tetrahedron-type counts are incorrect")
    a_tets = sorted(i for i in kinds if kinds[i] == "A")
    a_sheet = {i: j for j, i in enumerate(a_tets)}
    c_sheet = {}
    sheets = []
    used_b = set()
    for a_id in a_tets:
        tet = tri.tetrahedron(a_id)
        to_b = [f for f in range(4)
                if kinds[tet.adjacentTetrahedron(f).index()] == "B"]
        require(len(to_b) == 2, "A does not have two B faces")
        neighbours = {tet.adjacentTetrahedron(f).index() for f in to_b}
        require(len(neighbours) == 1, "The two A-to-B faces disagree on the sheet")
        b_id = neighbours.pop()
        require(b_id not in used_b, "Two A tetrahedra claim the same B")
        used_b.add(b_id)
        a1_candidates = []
        for f in to_b:
            perm = tet.adjacentGluing(f)
            a1_candidates.append(next(i for i in range(4) if perm[i] == b3[b_id]))
        require(len(set(a1_candidates)) == 1, "A1 differs between its B faces")
        a1 = a1_candidates[0]
        to_a = [f for f in range(4)
                if kinds[tet.adjacentTetrahedron(f).index()] == "A"]
        require(len(to_a) == 2 and a1 in to_a, "A1 is not an A-to-A face")
        a0 = next(f for f in to_a if f != a1)
        btet = tri.tetrahedron(b_id)
        to_c = [f for f in range(4)
                if kinds[btet.adjacentTetrahedron(f).index()] == "C"]
        require(len(to_c) == 2 and b3[b_id] in to_c, "B3 is not a B-to-C face")
        b2 = next(f for f in to_c if f != b3[b_id])
        c_id = btet.adjacentTetrahedron(b2).index()
        require(c_id not in c_sheet, "Two B2 faces claim the same C")
        c_sheet[c_id] = a_sheet[a_id]
        sheets.append((a_id, a0, b_id, b3[b_id]))
    a = tuple(a_sheet[tri.tetrahedron(ai).adjacentTetrahedron(a0).index()]
              for ai, a0, _, _ in sheets)
    b = tuple(c_sheet[tri.tetrahedron(bi).adjacentTetrahedron(bf).index()]
              for _, _, bi, bf in sheets)
    require(sorted(a) == list(range(n // 3)) and sorted(b) == list(range(n // 3)),
            "Decoded actions are not permutations")
    return a, b


def relabel_table(tri, rng):
    """Independently randomize all tetrahedron indices and all corner charts."""
    count = tri.size()
    order = list(range(count))
    rng.shuffle(order)
    charts = []
    for _ in range(count):
        chart = list(range(4))
        rng.shuffle(chart)
        charts.append(tuple(chart))
    result = regina.Triangulation3()
    tets = [result.newTetrahedron() for _ in range(count)]
    for source in range(count):
        old = tri.tetrahedron(source)
        for face in range(4):
            target = old.adjacentTetrahedron(face).index()
            perm = old.adjacentGluing(face)
            if 4 * source + face > 4 * target + perm[face]:
                continue
            inv_source = inverse(charts[source])
            mapped = tuple(charts[target][perm[inv_source[i]]] for i in range(4))
            tets[order[source]].join(charts[source][face], tets[order[target]],
                                     regina.Perm4(*mapped))
    return result


def build(a, b):
    gluings, _ = lift(a, b)
    tri = regina.Triangulation3()
    tets = [tri.newTetrahedron() for _ in range(3 * len(a))]
    joins = 0
    for slot, (target, perm) in enumerate(gluings):
        source, face = divmod(slot, 4)
        mate = 4 * target + perm[face]
        require(mate != slot, "Unexpected self-paired facet occurrence")
        if slot < mate:
            tets[source].join(face, tets[target], regina.Perm4(*perm))
            joins += 1
    require(joins == 6 * len(a), "Incomplete facet coverage")
    # Check the actual Regina table against every imported directed facet map.
    for slot, (target, perm) in enumerate(gluings):
        source, face = divmod(slot, 4)
        require(tets[source].adjacentTetrahedron(face).index() == target,
                "Regina adjacent tetrahedron differs from imported lift")
        actual = tets[source].adjacentGluing(face)
        require(tuple(actual[i] for i in range(4)) == perm,
                "Regina gluing differs from imported lift")
    return tri


def census_degree(d):
    started = time.monotonic()
    cat = comb(2 * d, d) // (d + 1)
    product = tuple((i + 1) % d for i in range(d))
    orbit_members = {}
    orbit_sigs = {}
    signature_records = {}
    fixed_by_rotation = [0] * d
    examined = accepted = 0
    rng = random.Random(7142026 + d)
    for a in permutations(range(d)):
        examined += 1
        inv_a = inverse(a)
        b = tuple(inv_a[product[i]] for i in range(d))
        if count_cycles(a) + count_cycles(b) != d + 1:
            continue
        accepted += 1
        require(tuple(a[b[i]] for i in range(d)) == product, "Wrong A B product")
        require(transitive(a, b), "Full-product pair was not transitive")
        rotations = [rotate(a, shift) for shift in range(d)]
        for shift, image in enumerate(rotations):
            fixed_by_rotation[shift] += image == a
        key = min(rotations)
        orbit_members.setdefault(key, set()).add(a)

        tri = build(a, b)
        expected_pair = canonical_pair(a, b)
        require(canonical_pair(*decode_bare_pair(tri)) == expected_pair,
                "Native bare-table decoder changed the directed monodromies")
        require(tri.size() == 3 * d, "Wrong tetrahedron count")
        require(tri.isValid() and tri.isClosed() and tri.isOrientable()
                and tri.isConnected(), "Cover is not a connected closed oriented manifold")
        require(tri.countVertices() == d + 1, "Unexpected branch-vertex cycle count")
        homology = tri.homology()
        require(homology.rank() == 0 and homology.countInvariantFactors() == 0,
                "Candidate is not an integral homology sphere")
        sig = tri.isoSig()
        previous = orbit_sigs.setdefault(key, sig)
        require(previous == sig, "Cyclic sheet relabelling changed bare isomorphism type")
        if sig not in signature_records:
            # Recognition is on the canonical reconstruction of the literal output.
            canonical = regina.Triangulation3.fromIsoSig(sig)
            require(canonical.size() == 3 * d, "isoSig reconstruction has wrong size")
            require(canonical_pair(*decode_bare_pair(canonical)) == expected_pair,
                    "Canonical isoSig table lost the directed monodromy pair")
            shuffled = relabel_table(canonical, rng)
            require(shuffled.isoSig() == sig, "Random coordinate relabelling changed the table")
            require(canonical_pair(*decode_bare_pair(shuffled)) == expected_pair,
                    "Randomly relabelled bare table decoded to the wrong pair")
            require(canonical.isSphere(), "Regina rejected a distinct sphere candidate")
            signature_records[sig] = {
                "isosig": sig, "representative_A": list(a), "representative_B": list(b),
                "sphere_recognized": True, "rooted_cover_count": 0,
                "unbased_cover_count": 0,
                "bare_decoder_canonical_and_random_relabel_checks": True,
            }
        signature_records[sig]["rooted_cover_count"] += 1

    require(examined == factorial(d), "Permutation enumeration incomplete")
    require(accepted == cat, "Geodesic rooted cover count is not Catalan")
    for key, members in orbit_members.items():
        expected = {rotate(key, shift) for shift in range(d)}
        require(members == expected, "Incomplete rotation orbit")
        stabilizer = sum(rotate(key, shift) == key for shift in range(d))
        require(len(members) * stabilizer == d, "Orbit-stabilizer disagreement")
        signature_records[orbit_sigs[key]]["unbased_cover_count"] += 1
    require(sum(fixed_by_rotation) % d == 0, "Nonintegral Burnside count")
    require(sum(fixed_by_rotation) // d == len(orbit_members),
            "Burnside count differs from canonical orbit count")
    for shift in range(1, d):
        order = d // gcd(d, shift)
        require(fixed_by_rotation[shift] == comb(2 * d // order, d // order),
                "Rotation fixed count disagrees with the central-binomial formula")
    closed_numerator = cat + sum(
        sum(gcd(j, order) == 1 for j in range(1, order + 1))
        * comb(2 * d // order, d // order)
        for order in range(2, d + 1) if d % order == 0)
    require(closed_numerator == d * len(orbit_members),
            "Divisor-sum Burnside formula disagrees with the enumerated cover count")
    require(sum(r["rooted_cover_count"] for r in signature_records.values()) == cat,
            "Lost rooted cover in isomorphism grouping")
    require(sum(r["unbased_cover_count"] for r in signature_records.values())
            == len(orbit_members), "Lost unbased cover in isomorphism grouping")
    require(len(signature_records) == len(orbit_members),
            "Bare decoder predicts injectivity, but two cover classes share an isoSig")
    return {
        "degree": d, "tetrahedra": 3 * d,
        "permutations_examined": examined,
        "rooted_sphere_covers": accepted,
        "catalan_expected": cat,
        "all_labelled_sphere_pairs_by_conjugacy": factorial(d - 1) * cat,
        "unbased_sphere_covers": len(orbit_members),
        "rotation_fixed_counts": fixed_by_rotation,
        "closed_burnside_expected": closed_numerator // d,
        "rotation_orbit_size_histogram": dict(sorted(Counter(map(len, orbit_members.values())).items())),
        "distinct_bare_sphere_triangulations": len(signature_records),
        "sphere_recognition_calls": len(signature_records),
        "bare_decoder_native_checks": accepted,
        "bare_decoder_arbitrary_coordinate_checks": 2 * len(signature_records),
        "bare_fibre_unbased_histogram": dict(sorted(Counter(
            r["unbased_cover_count"] for r in signature_records.values()).items())),
        "all_checks_passed": True,
        "elapsed_seconds": round(time.monotonic() - started, 6),
        "outputs": [signature_records[s] for s in sorted(signature_records)],
    }


def crosscheck_all_pairs(d, fixed_product_result):
    """Independent enumeration without normalizing the product permutation."""
    started = time.monotonic()
    perms = list(permutations(range(d)))
    tested = sphere_pairs = 0
    signatures = set()
    ranks = Counter()
    for a in perms:
        for b in perms:
            if not transitive(a, b):
                continue
            tested += 1
            tri = build(a, b)
            require(canonical_pair(*decode_bare_pair(tri)) == canonical_pair(a, b),
                    "Bare decoder failed on a general (possibly positive-Betti) cover")
            require(tri.isValid() and tri.isClosed() and tri.isOrientable()
                    and tri.isConnected(), "General cover is not an oriented closed manifold")
            expected_rank = d + 1 - count_cycles(a) - count_cycles(b)
            homology = tri.homology()
            require(homology.rank() == expected_rank
                    and homology.countInvariantFactors() == 0,
                    "General cover integral homology disagrees with free-rank formula")
            ranks[expected_rank] += 1
            if expected_rank == 0:
                sphere_pairs += 1
                require(count_cycles(tuple(a[b[i]] for i in range(d))) == 1,
                        "Sphere pair product is not a full cycle")
                signatures.add(tri.isoSig())
    require(sphere_pairs == fixed_product_result["all_labelled_sphere_pairs_by_conjugacy"],
            "All-pairs count disagrees with normalized-product count")
    expected_signatures = {row["isosig"] for row in fixed_product_result["outputs"]}
    require(signatures == expected_signatures,
            "Normalized product missed a bare sphere from all-pairs enumeration")
    return {
        "degree": d, "ordered_pairs_examined": factorial(d) ** 2,
        "transitive_pairs_checked": tested,
        "integral_homology_rank_histogram": dict(sorted(ranks.items())),
        "sphere_pairs": sphere_pairs,
        "sphere_output_signature_sets_equal": True,
        "bare_decoder_checks": tested,
        "sphere_recognition": "all distinct signatures already recognized in main census",
        "all_checks_passed": True,
        "elapsed_seconds": round(time.monotonic() - started, 6),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-degree", type=int, default=8)
    parser.add_argument("--all-pairs-through", type=int, default=5,
                        help="independent general transitive-pair coverage/homology check; 0 disables")
    parser.add_argument("--output", type=Path,
                        default=ROOT / "worklogs/unlink-sphere-isomorphism-counts.json")
    args = parser.parse_args()
    require(args.max_degree >= 1, "max-degree must be positive")
    require(args.all_pairs_through >= 0, "all-pairs-through must be nonnegative")
    record = {
        "schema": "unlink-sphere-isomorphism-counts-v1",
        "complete": False, "max_degree_requested": args.max_degree,
        "all_pairs_through_requested": min(args.all_pairs_through, args.max_degree),
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "python_version": platform.python_version(), "regina_version": regina.versionString(),
        "enumeration": "A B = (0 ... d-1), c(A)+c(B)=d+1; quotient by cyclic conjugation",
        "recognition_scope": "isSphere on every distinct bare output at every completed degree",
        "bare_decoder_scope": "all native tables, plus canonical and independently random coordinates for every distinct sphere output",
        "base_rows": ROWS,
        "source_sha256": {
            str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in (Path(__file__).resolve(), ROOT / "verify_branched_base.py")
        },
        "degrees": [], "all_pairs_crosschecks": [],
    }
    def save():
        args.output.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
    save()
    for d in range(1, args.max_degree + 1):
        row = census_degree(d)
        record["degrees"].append(row)
        save()
        print(f"d={d}: rooted={row['rooted_sphere_covers']}, "
              f"unbased covers={row['unbased_sphere_covers']}, "
              f"bare spheres={row['distinct_bare_sphere_triangulations']}, "
              f"all recognized ({row['elapsed_seconds']:.3f}s)", flush=True)
    for row in record["degrees"][:args.all_pairs_through]:
        check = crosscheck_all_pairs(row["degree"], row)
        record["all_pairs_crosschecks"].append(check)
        save()
        print(f"d={row['degree']} all-pairs coverage: "
              f"{check['transitive_pairs_checked']} transitive, "
              f"{check['sphere_pairs']} sphere pairs; exact signature sets agree "
              f"({check['elapsed_seconds']:.3f}s)", flush=True)
    record["complete"] = True
    record["total_distinct_sphere_recognitions"] = sum(
        row["sphere_recognition_calls"] for row in record["degrees"])
    record["total_native_lifts_checked"] = sum(
        row["rooted_sphere_covers"] for row in record["degrees"])
    record["additional_all_pairs_native_lifts_checked"] = sum(
        row["transitive_pairs_checked"] for row in record["all_pairs_crosschecks"])
    save()
    print(f"Saved complete audit to {args.output}", flush=True)


if __name__ == "__main__":
    main()
