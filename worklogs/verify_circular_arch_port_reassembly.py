"""Check native reassembly at arbitrary cyclic joins of double-repaired ports."""

import argparse
from collections import Counter
from itertools import permutations, product
from random import Random

from verify_neutral_arch_repair import (
    IDENTITY,
    ORDERS,
    Triangulation3,
    arch_sites,
    common_faces,
    double_repair,
    join_at,
    make_host,
    plant_arch,
    separating_candidates,
)
from verify_one_vertex_face_port_return import Perm4


def banks_and_cut(tri, pairs):
    cut = Triangulation3(tri)
    banks = []
    old_rims = set()
    for pair in pairs:
        a, b = (cut.tetrahedron(i) for i in sorted(pair))
        left, right = common_faces(a, b), common_faces(b, a)
        assert len(left) == len(right) == 2
        for face in left:
            assert len({a.triangle(face).edge(i).index() for i in range(3)}) == 1
        for t, faces in ((a, left), (b, right)):
            banks.extend((t.index(), f) for f in faces)
        # Measure private rim IDs before any earlier cut renumbers the edges.
        old_rims.add(tri.tetrahedron(a.index()).triangle(left[0]).edge(0).index())
        for f in left:
            a.unjoin(f)
    assert len(old_rims) == len(pairs)
    for index in range(0, len(banks), 2):
        face_edges = []
        for t, f in banks[index : index + 2]:
            face = cut.tetrahedron(t).triangle(f)
            counts = Counter(face.edge(i).index() for i in range(3))
            assert sorted(counts.values()) == [1, 2]
            face_edges.append(counts)
        equator = {e for e, number in face_edges[0].items() if number == 1}
        assert equator == face_edges[0].keys() & face_edges[1].keys()
        assert face_edges[1][next(iter(equator))] == 1
    assert cut.countComponents() == len(pairs) + 1
    return banks, cut


def matchings(items):
    if not items:
        yield []
        return
    a = items[0]
    for j, b in enumerate(items[1:], 1):
        for rest in matchings(items[1:j] + items[j + 1 :]):
            yield [(a, b)] + rest


def circle_sizes(matching):
    graph = [[] for _ in matching]
    for a, b in matching:
        graph[a // 2].append(b // 2)
        graph[b // 2].append(a // 2)
    unseen, sizes = set(range(len(graph))), []
    while unseen:
        stack, number = [unseen.pop()], 0
        while stack:
            a = stack.pop()
            number += 1
            for b in graph[a]:
                if b in unseen:
                    unseen.remove(b)
                    stack.append(b)
        sizes.append(number)
    return sorted(sizes)


def original_star(degree):
    seed = Triangulation3.fromIsoSig("dLQbcccaacr")
    out, pairs = Triangulation3(seed), []
    for i in range(degree):
        emb = seed.triangle(i).embedding(0)
        old_face = out.tetrahedron(emb.simplex().index()).triangle(emb.face()).index()
        out, pair = join_at(out, old_face, seed, 0)
        pairs.append(pair)
    assert set(separating_candidates(out, 0)) == set(pairs)
    return out, pairs


def compare(degree, exhaustive):
    old, pairs = original_star(degree)
    banks, cut = banks_and_cut(old, pairs)
    totals = Counter()
    rng = Random(40537)
    for matching in matchings(list(range(len(banks)))):
        circles = circle_sizes(matching)
        options = []
        for a, b in matching:
            i, f = banks[a]
            j, g = banks[b]
            front = [v for v in IDENTITY if v != f]
            valid = []
            # Fix one orientation on every original chamber.
            sign = -old.tetrahedron(i).orientation() * old.tetrahedron(j).orientation()
            for q in permutations(v for v in IDENTITY if v != g):
                mapping = dict(zip(front, q))
                mapping[f] = g
                p = Perm4(*(mapping[v] for v in IDENTITY))
                if p.sign() == sign:
                    valid.append(p)
            assert len(valid) == 3
            options.append(valid)
        if exhaustive or degree == 1:
            maps = product(*options)
        else:
            maps = [tuple(rng.choice(opts) for opts in options) for _ in range(4)]
        for assignment in maps:
            tri = Triangulation3(cut)
            for (a, b), p in zip(matching, assignment, strict=True):
                i, f = banks[a]
                tri.tetrahedron(i).join(f, tri.tetrahedron(banks[b][0]), p)
            assert tri.isValid() and tri.isOrientable()
            if not tri.isConnected():
                continue
            rank = degree - len(circles)
            homology = tri.homology()
            assert homology.rank() == rank and homology.countInvariantFactors() == 0
            group = tri.fundamentalGroup()
            assert group.countGenerators() == rank and group.countRelations() == 0
            assert tri.isSphere() == (rank == 0)
            totals[tuple(circles), tri.isClosed(), rank] += 1
    return totals


def original_chain(joins):
    seed = Triangulation3.fromIsoSig("dLQbcccaacr")
    old, pairs, port = Triangulation3(seed), [], 0
    for _ in range(joins):
        old, pair = join_at(old, port, seed, 0)
        pairs.append(pair)
        # Put the next original join on the far side, away from its tip collars.
        far = separating_candidates(old, 0)[pair]
        (tip,) = pair & far
        dist, queue = {tip: 0}, [tip]
        for v in queue:
            for f in IDENTITY:
                w = old.tetrahedron(v).adjacentTetrahedron(f).index()
                if w in far and w not in dist:
                    dist[w] = dist[v] + 1
                    queue.append(w)
        leaf = old.tetrahedron(max(far, key=dist.get))
        port = max((leaf.triangle(f) for f in IDENTITY), key=lambda face: min(
            dist[face.embedding(i).simplex().index()] for i in (0, 1))).index()
    assert set(separating_candidates(old, 0)) == set(pairs)
    return old, pairs


def sacrifice_and_cross(chunks):
    old, pairs = original_chain(2*chunks-1)
    banks, cut = banks_and_cut(old, pairs)
    bank_id = {bank: i for i, bank in enumerate(banks)}
    originals, caps, left, right = [], [], [], []
    for j in range(len(pairs)):
        a = 4*j
        if j % 2:
            caps.extend([(a, a+1), (a+2, a+3)])
        else:
            i, f = banks[a]
            t = old.tetrahedron(i)
            b = bank_id[(t.adjacentTetrahedron(f).index(), t.adjacentGluing(f)[f])]
            originals.append((a, b))
            left.append(a+1)
            right.append(next(x for x in (a+2,a+3) if x != b))
    records = set()
    for tail in permutations(range(1, chunks)):
        circle = (0,) + tail
        changed = [(left[a], right[b]) for a, b in zip(circle, circle[1:] + (0,), strict=True)]
        tri = Triangulation3(cut)
        for a, b in originals + caps + changed:
            i, f = banks[a]
            j, g = banks[b]
            if (a,b) in originals:
                p = old.tetrahedron(i).adjacentGluing(f)
            else:
                sign = -old.tetrahedron(i).orientation()*old.tetrahedron(j).orientation()
                p = next(p for q in permutations(IDENTITY) if (p := Perm4(*q))[f] == g and p.sign() == sign)
            tri.tetrahedron(i).join(f, tri.tetrahedron(j), p)
        folds = {t.index() for t in tri.tetrahedra() if any(t.adjacentTetrahedron(f)==t for f in IDENTITY)}
        assert folds == {banks[a][0] for a, _ in caps}
        assert tri.size() == old.size() and tri.isSphere()
        long_faces = [tri.tetrahedron(banks[a][0]).triangle(banks[a][1]) for a, _ in originals + changed]
        (rim,) = set.intersection(*[{f.edge(i).index() for i in range(3)} for f in long_faces])
        assert tri.edge(rim).degree() <= 60*len(pairs)
        # After opening those faces every visited tip has two marked banks.
        # Starting with one original bank fixes the retained/crossed parity.
        both = {(i,f) for face in long_faces for emb in face
                for i,f in [(emb.simplex().index(), emb.face())]}
        start, side = banks[originals[0][0]], 0
        data = [set(), set()]
        bank = start
        while True:
            i, f = bank
            t = tri.tetrahedron(i)
            other = (t.adjacentTetrahedron(f).index(), t.adjacentGluing(f)[f])
            data[side].add(frozenset((bank, other)))
            (bank,) = [(j,g) for j,g in both if j == other[0] and g != other[1]]
            side = 1-side
            if bank == start:
                break
        stored = [{frozenset((banks[a],banks[b])) for a,b in rows} for rows in (originals,changed)]
        assert data == stored
        records.add(tuple(sorted((a,b) for a,b in changed)))
    print(f"{len(records)} labelled cyclic registrations on {chunks} chunks retained their original alternate wires in spheres of unchanged size.")


def prepared_types():
    seed = Triangulation3.fromIsoSig("dLQbcccaacr")
    rng = Random(192)
    cases = 0
    for twist in ORDERS:
        host, (seam,), _ = make_host(
            [(seed, 1), (seed, 1)], [(0, 0, 1, 0)], rng, [twist], False
        )
        for order in ORDERS:
            tri = Triangulation3(host)
            pair = [
                plant_arch(tri, bank, edge)
                for bank, edge in arch_sites(tri, seam, order)
            ]
            for which in (0, 1):
                result = double_repair(tri, pair, which, keep=True)
                if result:
                    out, tips = result
                    _, cut = banks_and_cut(out, [tips])
                    assert all(part.isBall() for part in cut.triangulateComponents())
                    cases += 1
    assert cases == 32
    print(f"{cases} native port registrations gave two singly ported balls.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--all", action="store_true", help="check every oriented map for two old joins"
    )
    args = parser.parse_args()
    prepared_types()
    sacrifice_and_cross(4)
    for degree in (1, 2):
        counts = compare(degree, args.all)
        for (circles, closed, rank), number in sorted(counts.items()):
            print(
                f"{degree} old joins, circuit lengths {circles}, closed {closed}, free rank {rank}: {number}"
            )


if __name__ == "__main__":
    main()
