"""Check the paired cap facets on maximal constant-remote predecessor chains."""
from collections import defaultdict
from itertools import groupby
from random import Random

from verify_sparse_join_pruning import check


def verify(g, values, priority):
    t = len(values)
    tri, cells, _, keep = check(g, t, [[v] for v in values], priority, return_state=True)
    rank = {v: j for j, v in enumerate(priority)}
    caps = defaultdict(list)
    for s, row in enumerate(cells):
        if sum(v >= g for v in row) == 1:
            a, r, b, u = row
            assert u >= g
            caps[u-g, a, r, b].append(s)

    def neighbour(s, opposite):
        return tri.tetrahedron(s).adjacentTetrahedron(cells[s].index(opposite)).index()

    fans = sectors = 0
    longest = 0
    for k in range(t):
        for side, has, lacks in ((1, keep[k], keep[k-1]), (-1, keep[k-1], keep[k])):
            for d in has-lacks:
                gap = []
                r = (d+1) % g
                while r not in has | lacks:
                    gap.append(r)
                    r = (r+1) % g
                records = []
                largest = rank[d]
                for r in gap:
                    if rank[r] > largest:
                        largest = rank[r]
                        records.append(r)
                expected_d_run = 0
                col = k if side == 1 else (k-1) % t
                while d in keep[col]:
                    expected_d_run += 1
                    col = (col+side) % t
                assert expected_d_run <= 5
                chain = []
                for r, b in zip(records, records[1:]):
                    distance = (b-d) % g
                    interior = {(d+j) % g for j in range(1, distance)}
                    j = k if side == 1 else (k-1) % t
                    run = 0
                    while d in keep[j] and not (keep[j] & interior):
                        run += 1
                        j = (j+side) % t
                    remote = (k+side*run) % t
                    assert run
                    local, = caps[k,d,r,b]
                    other = neighbour(local, g+k)
                    assert cells[other] == [d,r,b,g+remote]
                    chain.append((run, local, other, r, b))
                assert [c[0] for c in chain] == sorted((c[0] for c in chain), reverse=True)
                for _, part in groupby(chain, key=lambda c:c[0]):
                    block = list(part)
                    fans += 1
                    sectors += len(block)
                    longest = max(longest, len(block))
                    for first, second in zip(block, block[1:]):
                        assert first[4] == second[3]
                        assert neighbour(first[1], first[3]) == second[1]
                        assert neighbour(first[2], first[3]) == second[2]
    assert longest >= 3
    return dict(rows=g,columns=t,final=tri.size(),phases=fans,sectors=sectors,longest=longest)


if __name__ == '__main__':
    g, t = 39, 22
    rng = Random(701)
    values = rng.sample(range(3,g), t)
    print(verify(g, values, rng.sample(range(g), g)))
