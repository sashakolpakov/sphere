#!/usr/bin/env python3
"""Native checks of double-colour disk splices and their black-pair inverse."""
from itertools import combinations
import json
import sys
sys.path.insert(0, '/tmp/tetra-regina-runtime')
import regina.engine as regina


def cross_polytope():
    black = [v for v in range(16) if v.bit_count() % 2 == 0]
    names = {v: i for i, v in enumerate(black)}
    return [[names[v ^ 1 ^ (1 << c)] for v in black] for c in range(4)]


def disjoint(a, b):
    n = len(a[0])
    return [a[c] + [n+v for v in b[c]] for c in range(4)]


def splice(rows, u, v, colours):
    out = [p[:] for p in rows]
    for c in colours:
        out[c][u], out[c][v] = out[c][v], out[c][u]
    return out


def components(rows, removed_black=(), removed_edges=()):
    n = len(rows[0])
    excluded = set(removed_black)
    omitted = set(removed_edges)
    adj = [[] for _ in range(2*n)]
    for c, p in enumerate(rows):
        for u, v in enumerate(p):
            if u in excluded or (c, u) in omitted:
                continue
            adj[u].append(n+v)
            adj[n+v].append(u)
    unseen = set(range(2*n)) - excluded
    ans = []
    while unseen:
        start = min(unseen)
        seen, todo = {start}, [start]
        unseen.remove(start)
        while todo:
            for v in adj[todo.pop()]:
                if v in unseen:
                    unseen.remove(v)
                    seen.add(v)
                    todo.append(v)
        ans.append(seen)
    return ans


def split_pairs(rows):
    return {pair for pair in combinations(range(len(rows[0])), 2)
            if len(components(rows, removed_black=pair)) > 1}


def four_edge_connected(rows):
    # Any two-edge cut in a proper four-coloured bipartite graph is
    # monochromatic; all cuts have even size and there are no bridges.
    return all(len(components(rows, removed_edges=((c, u), (c, v)))) == 1
               for c in range(4)
               for u, v in combinations(range(len(rows[0])), 2))


def triangulation(rows):
    n = len(rows[0])
    t = regina.Triangulation3()
    for _ in range(2*n):
        t.newTetrahedron()
    for c, p in enumerate(rows):
        for u, v in enumerate(p):
            t.tetrahedron(2*u).join(c, t.tetrahedron(2*v+1), regina.Perm4())
    return t


def main():
    seed = cross_polytope()
    assert four_edge_connected(seed)
    assert split_pairs(seed) == set()
    t = triangulation(seed)
    assert t.isValid() and t.isOrientable() and t.isSphere()
    rows = seed
    records = []
    expected = set()
    for k, (hub, colours) in enumerate(((0, (2, 3)), (1, (1, 3)), (9, (1, 2))), 1):
        child = len(rows[0])
        rows = splice(disjoint(rows, seed), hub, child, colours)
        expected.add(tuple(sorted((hub, child))))
        assert split_pairs(rows) == expected
        assert four_edge_connected(rows)
        t = triangulation(rows)
        assert t.isValid() and t.isOrientable() and t.isSphere()
        records.append(dict(atoms=k+1, tetrahedra=2*len(rows[0]),
                            black_split_pairs=sorted(map(list, expected))))
    # Undo from the intrinsic pairs: the component containing a hub's
    # I-neighbour determines its own side, and therefore the two crossed
    # colours. Disjoint source transpositions commute.
    restored = [p[:] for p in rows]
    for u, v in split_pairs(rows):
        cc = components(rows, removed_black=(u, v))
        assert len(cc) == 2
        n = len(rows[0])
        own = next(s for s in cc if n+rows[0][u] in s)
        crossed = tuple(c for c in range(1, 4) if n+rows[c][u] not in own)
        assert len(crossed) == 2
        restored = splice(restored, u, v, crossed)
    want = seed
    for _ in range(3):
        want = disjoint(want, seed)
    assert restored == want
    # Reusing a hub leaves the theorem's hypotheses and creates an
    # overlapping family: three hubs in a cycle give all three cut pairs.
    repeated = splice(disjoint(seed, seed), 0, 8, (2, 3))
    repeated = splice(disjoint(repeated, seed), 0, 16, (2, 3))
    assert split_pairs(repeated) == {(0, 8), (0, 16), (8, 16)}
    adaptive = splice(disjoint(seed, seed), 0, 8, (2, 3))
    adaptive = splice(disjoint(adaptive, seed), 0, 16, (1, 2))
    assert split_pairs(adaptive) == {(0, 16)}
    assert four_edge_connected(adaptive)
    at = triangulation(adaptive)
    assert at.isValid() and at.isOrientable() and at.isSphere()
    print(json.dumps(dict(seed_tetrahedra=16, joins=records,
                         inverse_exact=True,
                         reused_hub_split_pairs=sorted(map(list, split_pairs(repeated))),
                         adaptive_reuse_split_pairs=sorted(map(list, split_pairs(adaptive)))), indent=2))


if __name__ == '__main__':
    main()
