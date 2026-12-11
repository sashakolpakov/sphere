"""Recognize both capped shores of every small dual cut with a repeated edge."""

import argparse
from collections import Counter, defaultdict
from itertools import combinations, permutations

from regina import engine as R


def bank(embedding):
    return embedding.simplex().index(), tuple(embedding.vertices()[i] for i in range(4))


def edge_word(table, index, corners):
    tet = table.tetrahedron(index)
    word = []
    for j in range(3):
        start, end = corners[j], corners[(j + 1) % 3]
        local = R.Edge3.edgeNumber[start][end]
        sign = 1 if tet.edgeMapping(local)[0] == start else -1
        word.append((tet.edge(local).index(), sign))
    return word


def cap(kind):
    table = R.Triangulation3()
    first = table.newTetrahedron()
    if kind == "folded":
        first.join(2, first, R.Perm4(2, 3))
    else:
        second = table.newTetrahedron()
        for facet in range(1, 4):
            first.join(facet, second, R.Perm4())
    return table


def templates(kind):
    table = cap(kind)
    assert table.isBall()
    boundary = [bank(face.front()) for face in table.triangles() if face.isBoundary()]
    result = []
    for left in permutations(range(3)):
        for right in permutations(range(3)):
            frames = [
                (index, tuple(corners[i] for i in order) + (corners[3],))
                for (index, corners), order in zip(boundary, (left, right), strict=True)
            ]
            pairs = defaultdict(list)
            for face, frame in enumerate(frames):
                for j, (edge, sign) in enumerate(edge_word(table, *frame)):
                    pairs[edge].append((3 * face + j, sign))
            result.append((frames, list(pairs.values())))
    return result


def matches_sectors(pairs, old, shores):
    for (a, s), (b, t) in pairs:
        if old[a][0] != old[b][0] or old[a][1] * s != old[b][1] * t:
            return False
    for edge in {e for e, _ in old}:
        local = [(a, b) for (a, _), (b, _) in pairs if old[a][0] == edge]
        if not any(all(ids[a] == ids[b] for a, b in local) for ids in shores):
            return False
    return True


def check_cut(original, first, second, choices):
    banks = [
        [bank(e) for e in original.triangle(f).embeddings()] for f in (first, second)
    ]
    old = [item for face in banks for item in edge_word(original, *face[0])]
    opened = R.Triangulation3(original)
    for face in banks:
        index, corners = face[0]
        opened.tetrahedron(index).unjoin(corners[3])
    if opened.countComponents() != 2:
        return None
    sides = [
        [next(b for b in face if opened.tetrahedron(b[0]).component().index() == side)
         for face in banks]
        for side in range(2)
    ]
    shore_edges = [
        [e for frame in side for e, _ in edge_word(opened, *frame)] for side in sides
    ]
    for kind, layouts in choices.items():
        for frames, pairs in layouts:
            if not matches_sectors(pairs, old, shore_edges):
                continue
            result = R.Triangulation3(opened)
            for side in sides:
                offset = result.size()
                result.insertTriangulation(cap(kind))
                for (i, p), (j, q) in zip(side, frames, strict=True):
                    gluing = R.Perm4(*q) * R.Perm4(*p).inverse()
                    result.tetrahedron(i).join(p[3], result.tetrahedron(offset + j), gluing)
            assert result.isClosed() and result.isValid()
            assert all(piece.isSphere() for piece in result.triangulateComponents())
            return kind
    raise AssertionError((original.isoSig(), first, second))


def census(maximum):
    choices = {kind: templates(kind) for kind in ("folded", "cone")}
    counts = Counter()

    def gluing(perms):
        tri = perms.triangulate()
        if not tri.isSphere():
            return
        counts["spheres"] += 1
        candidates = defaultdict(list)
        for face in tri.triangles():
            ids = [e for e, _ in edge_word(tri, *bank(face.front()))]
            if len(set(ids)) < 3:
                odd_edge = next(e for e in ids if ids.count(e) % 2)
                candidates[odd_edge].append(face.index())
        for group in candidates.values():
            for first, second in combinations(group, 2):
                kind = check_cut(tri, first, second, choices)
                if kind is not None:
                    counts[kind] += 1

    def pairing(faces, autos):
        R.GluingPermSearcher3.findAllPerms(
            faces, autos, True, True, R.Flags_CensusPurge(), gluing
        )

    for n in range(1, maximum + 1):
        R.FacetPairing3.findAllPairings(n, R.BoolSet(False), 0, pairing)
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=5)
    args = parser.parse_args()
    totals = census(args.through)
    if args.through == 5:
        assert totals == dict(spheres=2141, folded=6054, cone=271)
    print(dict(totals))
