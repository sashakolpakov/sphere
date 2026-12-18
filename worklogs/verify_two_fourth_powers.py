"""Check both fourth powers and recover the original flag generators as explicit words.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_two_fourth_powers.py
"""

from itertools import permutations

from verify_flag_origami_realization import flag_matchings, regina
from verify_quartic_sextic_mother import layered_pair, transfer
from verify_ribbon_obstruction_for_one_short_return import native_betti, orbits


def mapped_mask(mask, relabel):
    return sum(1 << relabel[i] for i in range(4) if mask & (1 << i))


def cube_flag_rows(tri):
    flags = [
        (t, v, mask, order)
        for t in range(tri.size())
        for v in range(4)
        for mask in range(16) if not mask & (1 << v)
        for order in permutations(x for x in range(4) if x != v)
    ]
    index = {flag: i for i, flag in enumerate(flags)}
    rows = [[] for _ in range(4)]
    for t, v, mask, (x, y, z) in flags:
        rows[0].append(index[t, v, mask ^ (1 << x), (x, y, z)])
        rows[1].append(index[t, v, mask, (y, x, z)])
        rows[2].append(index[t, v, mask, (x, z, y)])
        if mask & (1 << z):
            label = list(range(4))
            label[v], label[z] = z, v
            other, corner = t, z
        else:
            tet = tri.tetrahedron(t)
            label = tet.adjacentGluing(z)
            other, corner = tet.adjacentTetrahedron(z).index(), label[v]
        rows[3].append(index[other, corner, mapped_mask(mask, label), tuple(label[i] for i in (x, y, z))])
    for row in rows:
        assert all(row[row[i]] == i and row[i] != i for i in range(len(flags)))
    return flags, rows


def verify(tri):
    flags, ranks = cube_flag_rows(tri)
    n = tri.size()
    recovered = []
    for i, (t, v, mask, axes) in enumerate(flags):
        for rank in (0, 1, 2, 3):
            j = i
            for step in ((0, 1, 2, 3, 2, 1, 0) if rank == 0 else (rank,)):
                j = ranks[step][j]
            if rank == 0:
                recovered.append(j)
            if mask == 0:
                stored_t, first, target_mask, target_axes = flags[j]
                order = [v, *axes]
                if rank < 3:
                    order[rank], order[rank + 1] = order[rank + 1], order[rank]
                    expected_t = t
                else:
                    tet = tri.tetrahedron(t)
                    label = tet.adjacentGluing(order[-1])
                    expected_t = tet.adjacentTetrahedron(order[-1]).index()
                    order = [label[x] for x in order]
                assert (stored_t, [first, *target_axes], target_mask) == (expected_t, order, 0)
    assert sorted(map(len, orbits(range(len(flags)), recovered, *ranks[1:]))) == [
        24 * n, 24 * n, 72 * n, 72 * n
    ]
    shore = {0: 0}
    queue = [0]
    for i in queue:
        for rank in ranks:
            j = rank[i]
            if j not in shore:
                shore[j] = 1 - shore[i]
                queue.append(j)
            assert shore[j] == 1 - shore[i]
    assert len(queue) == len(flags)
    black = [i for i in range(len(flags)) if not shore[i]]
    name = {i: j for j, i in enumerate(black)}
    rows = tuple(tuple(name[ranks[0][ranks[r][i]]] for i in black) for r in (1, 2, 3))
    assert [{len(c) for c in orbits(range(96*n), row)} for row in rows] == [{4}, {2}, {2}]
    p, q = layered_pair(rows, (0, 1, 2, 2))
    a, t = transfer(q, p)
    assert len(a) == 1152 * n
    actual = native_betti(a, t)
    # Compare to the independent three-generator tetrahedral model on 36N sheets.
    from verify_quartic_sextic_mother import origami_betti
    expected = origami_betti(*layered_pair(flag_matchings(tri), (0, 1, 2)))
    assert actual == expected
    return actual


if __name__ == "__main__":
    for sample in (
        regina.Example3.threeSphere(), regina.Example3.lens(5, 2),
        regina.Example3.sphereBundle(), regina.Example3.threeTorus(),
    ):
        betti = verify(sample)
        print(f"{sample.isoSig()}: {1152*sample.size()} sheets, native mod-two first Betti number {betti}")
