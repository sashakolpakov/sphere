"""Exact completion formula and the two-child inverse at a marked long rim."""

import argparse
from collections import Counter
from itertools import combinations, pairwise, permutations, product
from math import comb, factorial

from verify_circular_arch_port_reassembly import banks_and_cut, matchings
from verify_neutral_arch_repair import IDENTITY, Example3, Triangulation3, join_at
from verify_one_vertex_face_port_return import Perm4


class Components:
    def __init__(self, size):
        self.parent = list(range(size))

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def join(self, x, y):
        a, b = self.find(x), self.find(y)
        self.parent[a] = b
        return a != b


def forest_data(owners, kept):
    nports = len(owners)
    nowners = max(owners) + 1
    paths = Components(nports)
    occupied = set()
    for a, b in kept:
        assert a != b and a not in occupied and b not in occupied
        occupied.update((a, b))
        paths.join(a // 2, b // 2)
    incidence = Components(nowners + nports)
    for j, owner in enumerate(owners):
        if not incidence.join(owner, nowners + paths.find(j)):
            return None
    free_paths = {paths.find(b // 2) for b in range(2 * nports) if b not in occupied}
    seats = Counter(incidence.find(nowners + p) for p in free_paths)
    return [seats[c] for c in {incidence.find(v) for v in owners}]


def formula(owners, kept):
    seats = forest_data(owners, kept)
    if seats is None:
        return 0
    m, total = len(seats), sum(seats)
    if total == 0:
        return int(m == 1)
    if min(seats) == 0:
        return 0
    groups = total - m + 1
    numerator = 2 ** (m - 1) * factorial(m - 1) * comb(total - 1, groups - 1)
    for n in seats:
        numerator *= n
    assert numerator % groups == 0
    return numerator // groups


def all_partial(available):
    if not available:
        yield []
        return
    a, rest = available[0], available[1:]
    yield from all_partial(rest)
    for j, b in enumerate(rest):
        for tail in all_partial(rest[:j] + rest[j + 1 :]):
            yield [(a, b)] + tail


def combinatorial(degree):
    # Chain with its two physical banks at each shore of each old join.
    owners = [a for i in range(degree) for a in (i, i + 1)]
    ends = list(range(4 * degree))
    completions = Counter()
    for matching in matchings(ends):
        port_graph = Components(len(owners))
        piece_graph = Components(degree + 1)
        for a, b in matching:
            port_graph.join(a // 2, b // 2)
            piece_graph.join(owners[a // 2], owners[b // 2])
        circle_count = len({port_graph.find(i) for i in range(len(owners))})
        if circle_count != degree or len({piece_graph.find(i) for i in owners}) != 1:
            continue
        for k in range(len(matching) + 1):
            completions.update(combinations(matching, k))
    count = 0
    for fixed in all_partial(ends):
        assert formula(owners, fixed) == completions[tuple(fixed)]
        count += 1
    return count


def oriented_maps(tri, left, right, signs=None):
    i, f = left
    j, g = right
    a, b = tri.tetrahedron(i), tri.tetrahedron(j)
    corners = [[v for v in IDENTITY if v != h] for h in (f, g)]
    apex = []
    for t, face in zip((a, b), corners, strict=True):
        locations = [t.vertex(v).index() for v in face]
        (p,) = [
            v
            for v, location in zip(face, locations, strict=True)
            if locations.count(location) == 1
        ]
        apex.append(p)
    sign = -a.orientation() * b.orientation() if signs is None else -signs[i] * signs[j]
    choices = {False: [], True: []}
    for p in permutations(IDENTITY):
        perm = Perm4(*p)
        if perm[f] == g and perm.sign() == sign:
            choices[perm[apex[0]] == apex[1]].append(perm)
    assert len(choices[False]) == 2 and len(choices[True]) == 1
    return choices


def weld(tri, banks, order, breaks):
    # Compute the maps on cut balls while both old apex colours are distinct.
    jobs = []
    for i, j in zip(order, order[1:] + order[:1], strict=True):
        left, right = banks[i][1], banks[j][0]
        choices = oriented_maps(tri, left, right)
        jobs.append((left, right, choices[i not in breaks][0]))
    for (i, f), (j, _), perm in jobs:
        tri.tetrahedron(i).join(f, tri.tetrahedron(j), perm)
    return [
        tri.tetrahedron(banks[i][1][0]).triangle(banks[i][1][1]).index() for i in order
    ]


def blocks(sizes):
    base = Triangulation3.fromIsoSig("dLQbcccaacr")
    stock = []
    for source in (base, Example3.bingsHouse(), Example3.threeSphere()):
        old, pair = join_at(source, 0, base, 0)
        _, opened = banks_and_cut(old, [pair])
        seed = next(
            c for c in opened.triangulateComponents() if c.size() == source.size() + 5
        )
        tip = next(
            t
            for t in seed.tetrahedra()
            if sum(t.adjacentTetrahedron(f) is None for f in IDENTITY) == 2
        )
        faces = [f for f in IDENTITY if tip.adjacentTetrahedron(f) is None]
        stock.append((seed, tip.index(), faces))
    tri, banks = Triangulation3(), []
    for i in range(sum(sizes)):
        seed, tid, faces = stock[(i + i // 3) % len(stock)]
        banks.append([(tri.size() + tid, f) for f in faces])
        tri.insertTriangulation(seed)
    return tri, banks


def riffs():
    sizes = (5, 6)
    template, banks = blocks(sizes)
    original = Triangulation3(template)
    left = list(range(sizes[0]))
    right = list(range(sizes[0], sum(sizes)))
    weld(original, banks, left, set())
    weld(original, banks, right, set())
    truth = sorted(c.isoSig() for c in original.triangulateComponents())
    total = 0
    for a in (2, 3):
        for left_cuts, right_cuts in product(
            combinations(left[:-1], a - 1), combinations(right[:-1], a - 1)
        ):
            runs = []
            for part, cuts in ((left, left_cuts), (right, right_cuts)):
                starts = [0] + [part.index(x) + 1 for x in cuts] + [len(part)]
                runs.append([part[p:q] for p, q in pairwise(starts)])
            order = [v for pair in zip(*runs) for run in pair for v in run]
            breaks = {run[-1] for parts in runs for run in parts}
            tri = Triangulation3(template)
            faces = weld(tri, banks, order, breaks)
            assert tri.isSphere()
            witness = {f for i, f in zip(order, faces, strict=True) if i in breaks}
            face = tri.triangle(min(witness))
            rim = face.edge(0).index()
            read = {
                f.index()
                for f in tri.triangles()
                if all(f.edge(i).index() == rim for i in range(3))
            }
            assert read == witness
            # Cut only the anomalous faces. Group alternate runs and close their
            # gaps by the unique oriented apex-preserving boundary map.
            signs = [t.orientation() for t in tri.tetrahedra()]
            across = {}
            cuts = []
            for face_id in read:
                left_bank, right_bank = [
                    (emb.simplex().index(), emb.face()) for emb in tri.triangle(face_id)
                ]
                across[left_bank], across[right_bank] = right_bank, left_bank
                cuts.append(left_bank)
            for i, f in cuts:
                tri.tetrahedron(i).unjoin(f)
            assert tri.countComponents() == 2 * a
            boundary = {}
            for bank in across:
                owner = tri.tetrahedron(bank[0]).component().index()
                boundary.setdefault(owner, []).append(bank)
            run_banks = []
            entry = min(across)
            while True:
                owner = tri.tetrahedron(entry[0]).component().index()
                (exit_bank,) = [b for b in boundary[owner] if b != entry]
                run_banks.append((entry, exit_bank))
                entry = across[exit_bank]
                if entry == run_banks[0][0]:
                    break
            assert len(run_banks) == 2 * a
            cap_jobs = []
            for j, (_, left_bank) in enumerate(run_banks):
                right_bank = run_banks[(j + 2) % len(run_banks)][0]
                perm = oriented_maps(tri, left_bank, right_bank, signs)[True][0]
                cap_jobs.append((left_bank, right_bank, perm))
            for (i, f), (j, _), perm in cap_jobs:
                tri.tetrahedron(i).join(f, tri.tetrahedron(j), perm)
            assert sorted(c.isoSig() for c in tri.triangulateComponents()) == truth
            total += 1
    return total


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--three",
        action="store_true",
        help="also count every partial matching of 12 banks",
    )
    args = parser.parse_args()
    for degree in range(1, 4 if args.three else 3):
        print(
            f"{degree} joins: {combinatorial(degree)} partial matchings gave their exact sphere completion counts"
        )
    print(
        f"{riffs()} sparse binary riffles passed the native sphere, marked-rim, and two-child signature checks"
    )


if __name__ == "__main__":
    main()
