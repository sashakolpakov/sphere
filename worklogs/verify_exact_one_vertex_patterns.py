"""Census of true five-tetrahedron guests, with the root on each possible tetrahedron.

Run with Regina's Python bindings, e.g. python3 -B worklogs/verify_exact_one_vertex_patterns.py.
By default all closed orientable tables through six tetrahedra are regenerated.
Use --through 7 for a larger test. With --reuse-empty the saved census totals
are used only on dual pairings proved to have no candidate shore at all.
"""

import argparse
import json
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb
from pathlib import Path

try:
    from regina import BoolSet, FacetPairing3, Flags_CensusPurge, GluingPermSearcher3
except ImportError:
    from regina.engine import (
        BoolSet,
        FacetPairing3,
        Flags_CensusPurge,
        GluingPermSearcher3,
    )

from verify_one_vertex_four_tetrahedron_join import (
    attach_stack,
    decode,
    guest_candidates,
    populate,
)
from verify_pillow_slit_words import (
    IDENTITY,
    ORDERS,
    Example3,
    Triangulation3,
    from_key,
    key,
    prepare,
)
from verify_three_pillow_face_join_geometry import canonical_banks, sites, transport

if not __debug__:
    raise RuntimeError("Run this verifier without Python optimization so that its checks are active")


def prepared_signatures(flags):
    signatures = set()
    for flag in flags:
        tri, index, semantic = prepare(flag)
        tri.tetrahedron(index).unjoin(semantic[3])
        assert tri.isBall() and tri.countBoundaryTriangles() == 2
        assert tri.countVertices() == 3
        signatures.add(tri.isoSig())
    return signatures


def connected(adjacency, subset):
    seen = {next(iter(subset))}
    queue = list(seen)
    for i in queue:
        for j in adjacency[i]:
            if j in subset and j not in seen:
                queue.append(j)
                seen.add(j)
    return seen == subset


def five_shores(pairing, n):
    """Graph test only. No assumptions on the signs or maps at the twin tetrahedra."""
    nodes = set(range(n))
    adjacency = [[pairing.dest(i, f).simp for f in IDENTITY] for i in range(n)]
    for choice in combinations(range(n), 5):
        shore = set(choice)
        if shore == nodes:
            continue
        exits = [i for i in shore for j in adjacency[i] if j not in shore]
        if len(exits) != 2:
            continue
        i, j = exits
        if i == j or adjacency[i].count(j) < 2:
            continue
        if connected(adjacency, shore) and connected(adjacency, nodes - shore):
            yield choice


def isolated_signature(tri, shore):
    sub = Triangulation3()
    cells = {i: sub.newTetrahedron() for i in shore}
    for i in shore:
        tet = tri.tetrahedron(i)
        for f in IDENTITY:
            j = tet.adjacentTetrahedron(f).index()
            gluing = tet.adjacentGluing(f)
            if j in cells and (i, f) < (j, gluing[f]):
                cells[i].join(f, cells[j], gluing)
    assert sub.isConnected() and sub.countBoundaryTriangles() == 2
    return sub.isoSig()


def flag_histogram(n, occurrences, automorphisms):
    multiplicities = Counter(sum(i not in shore for shore in occurrences) for i in range(n))
    result = Counter()
    for count, roots in multiplicities.items():
        flags, remainder = divmod(24 * roots, automorphisms)
        assert remainder == 0
        result[count] = flags
    return result


def check_forward(flags):
    flagged, unflagged = set(), set()
    for parent, guest, alignment in product(flags, flags, ORDERS):
        for site in sites(parent):
            output = populate(parent, {site: [(guest, alignment)]})
            flagged.add(key(output, 0, IDENTITY))
            unflagged.add(output.isoSig())
    assert len(flagged) == 2 * 6 * len(flags)**2 == 1728
    assert len(unflagged) == 42
    print(f"One insertion: {len(flagged)} distinct flagged outputs in {len(unflagged)} unflagged types",
          flush=True)
    return unflagged


def check_two_marks(flags, signatures):
    """Exhaust the planted two-mark images, including stacks on a single face."""
    parent = min(flags)
    letters = list(product(flags, ORDERS))
    outputs = set()
    for first_site, second_site in combinations_with_replacement(sites(parent), 2):
        for first, second in product(letters, repeat=2):
            stacks = {first_site: [first]}
            stacks.setdefault(second_site, []).append(second)
            outputs.add(populate(parent, stacks).isoSig())
    moment = 0
    for signature in outputs:
        tri = Triangulation3.fromIsoSig(signature)
        shores = [s for s in five_shores(FacetPairing3(tri), 11)
                  if isolated_signature(tri, s) in signatures]
        histogram = flag_histogram(11, shores, len(tri.findAllIsomorphisms(tri)))
        assert max(histogram) == 2
        moment += sum(comb(count, 2) * number for count, number in histogram.items())
    assert moment == len(flags) * comb(3, 2) * (6 * len(flags))**2 == 186624
    print(f"Two insertions: {len(outputs)} unflagged planted types at N=11, "
          f"reverse sum of binomial moments={moment}", flush=True)


def canonical_sites(tri, chosen):
    numbering = canonical_banks(tri, 0, IDENTITY)
    canonical = {old: (i, frame) for i, (old, frame) in enumerate(numbering)}
    result = []
    for old, face in chosen:
        tet = tri.tetrahedron(old)
        other = tet.adjacentTetrahedron(face).index()
        i, first = canonical[old]
        j, second = canonical[other]
        result.append(min((i, first.index(face)), (j, second.index(tet.adjacentFacet(face)))))
    assert len(set(result)) == len(result)
    return sorted(result)


def check_planted_layers(depth=6):
    """At each new round, put a stack through every previously planted guest."""
    seed = Example3.threeSphere()
    flags = sorted({key(seed, 0, order) for order in permutations(IDENTITY)})
    library = prepared_signatures(flags)
    raw = flags[0]
    active = sites(raw)[:1]
    history = []
    for level in range(depth):
        tri = from_key(raw)
        stacks, next_sites = {}, []
        for j, site in enumerate(active):
            length = 1 + (2 if level == 0 else 1) * (j == 0)
            stack = [(flags[(3 * level + 2 * j + k) % len(flags)], ORDERS[(level + j + k) % 6])
                     for k in range(length)]
            start = tri.size()
            attach_stack(tri, site, stack)
            # Each old guest tetrahedron has face 3 attached to its inner collar.
            next_sites.extend((start + 5 * k, 3) for k in range(length))
            stacks[site] = stack
        history.append((raw, stacks))
        raw = key(tri, 0, IDENTITY)
        active = canonical_sites(tri, next_sites)

    final_size = len(raw) // 4
    widths = []
    for parent, expected_stacks in reversed(history):
        tri = from_key(raw)
        relabel = tri.randomiseLabelling(False)
        root, order = relabel.simpImage(0), transport(relabel.facetPerm(0), IDENTITY)
        candidates = [a for a in guest_candidates(tri, root) if len(a) == 5]
        assert all(isolated_signature(tri, a) in library for a in candidates)
        assert len(candidates) == sum(map(len, expected_stacks.values()))
        widths.append(len(candidates))
        raw, stacks = decode(tri, root, order, 5)
        assert (raw, stacks) == (parent, expected_stacks)
    assert raw == flags[0]
    print(f"Recovered all flagged tables, ordered stacks and alignments from {final_size} tetrahedra "
          f"at successive guest counts {widths}", flush=True)


def census_size(n, project, reuse_empty, one_flags, signatures):
    histogram, counts = Counter(), Counter()
    positive_types = set()
    archive = {}
    if reuse_empty and n >= 6:
        rows = (project / f"sphere_census_n{n}_checkpoints.jsonl").read_text().splitlines()
        archive = {row["pairing"]: row["counts"] for row in map(json.loads, rows)}

    def pairing(faces, autos):
        index = counts["pairings"]
        counts["pairings"] += 1
        shores = list(five_shores(faces, n))
        if not shores and archive:
            row = archive[index]
            histogram[0] += row.get("rooted_one", 0)
            counts["collar_free_flags"] += row.get("rooted_one", 0)
            counts["spheres"] += row.get("sphere_one", 0)
            counts["empty_cached"] += 1
            return

        def gluing(perms):
            tri = perms.triangulate()
            if tri.countVertices() != 1 or not tri.isSphere():
                return
            counts["spheres"] += 1
            if n == 1:
                one_flags.update(key(tri, 0, p) for p in permutations(IDENTITY))
            actual = [s for s in shores if isolated_signature(tri, s) in signatures]
            if n == 6 and actual:
                assert len(actual) == 2
                positive_types.add(tri.isoSig())
            counts["true_unrooted_shores"] += len(actual)
            counts["false_unrooted_shores"] += len(shores) - len(actual)
            table_flags = flag_histogram(n, actual, len(tri.findAllIsomorphisms(tri)))
            if not actual:
                # Through N=7 every collar has a one-cell side and hence a five-cell shore.
                counts["collar_free_flags"] += table_flags[0]
            histogram.update(table_flags)

        GluingPermSearcher3.findAllPerms(faces, autos, True, True, Flags_CensusPurge(), gluing)

    FacetPairing3.findAllPairings(n, BoolSet(False), 0, pairing)
    if archive:
        assert len(archive) == counts["pairings"]
    return histogram, counts, positive_types


def census(through, reuse_empty, two_marks):
    project = Path(__file__).resolve().parents[1]
    flagged_by_size = {}
    one_flags = set()
    signatures = set()
    forward_types = set()
    for n in range(1, through + 1):
        histogram, counts, positive_types = census_size(n, project, reuse_empty, one_flags, signatures)
        if n == 1:
            signatures = prepared_signatures(one_flags)
            assert len(one_flags) == sum(histogram.values())
            print(f"{len(one_flags)} flagged children give {len(signatures)} unframed cut-ball signatures")
            forward_types = check_forward(one_flags)
        if n == 6:
            assert forward_types == positive_types
        flagged_by_size[n] = sum(histogram.values())
        summary = json.loads((project / f"sphere_census_n{n}_summary.json").read_text())
        assert summary["complete"] and summary["counts"]["sphere_one"] == counts["spheres"]
        assert summary["counts"]["rooted_one"] == flagged_by_size[n]
        free_reference = {6: 1877376, 7: 27938580}
        assert counts["collar_free_flags"] == free_reference.get(n, flagged_by_size[n])
        moment = sum(number * flags for number, flags in histogram.items())
        expected = 0 if n <= 5 else flagged_by_size[n - 5] * 2 * (n - 5) * 6 * len(one_flags)
        assert moment == expected, (n, moment, expected)
        print(f"N={n} spheres={counts['spheres']} flags={dict(sorted(histogram.items()))} "
              f"moment={moment} collar-free flags={counts['collar_free_flags']} true/false graph shores="
              f"{counts['true_unrooted_shores']}/{counts['false_unrooted_shores']} "
              f"empty cached pairings={counts['empty_cached']}/{counts['pairings']}", flush=True)
    if two_marks:
        check_two_marks(one_flags, signatures)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=6, choices=range(1, 8))
    parser.add_argument("--reuse-empty", action="store_true")
    parser.add_argument("--two-marks", action="store_true",
                        help="also classify the two-insertion images of the size-one parent at N=11")
    args = parser.parse_args()
    check_planted_layers()
    census(args.through, args.reuse_empty, args.two_marks)
