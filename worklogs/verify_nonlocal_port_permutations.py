"""Verify the exact Catalan count and both mixed-surface genera natively."""

from collections import Counter
from itertools import permutations
from math import comb, isqrt

from regina import engine as regina
from verify_extensive_surface_genus import compose, cycle_lengths, insert_melon, join, reverse, unit


def registered_chain(pi):
    length = len(pi)
    rows = unit(0, 0)
    for j in range(1, length):
        rows = join(rows, unit(j, 0), 6 * (j - 1) + 2, 6 * j)
    for j, dest in enumerate(pi):
        x, w = 6 * j, 6 * dest
        rows[3][x + 1], rows[3][x + 2] = w + 1, w + 5
        rows[1][x + 1], rows[1][x + 2] = w + 5, w + 1
    return rows


def cycle_count(word):
    return len(cycle_lengths(word))


def verify(rows, pi):
    length = len(pi)
    q = 5 * length + 1
    perm = dict(enumerate(pi))
    sigma = {j: pi[(j - 1) % length] for j in range(length)}
    g2 = length + 1 - cycle_count(perm) - cycle_count(sigma)
    assert g2 >= 0 and g2 % 2 == 0
    mixed = {(i, j): cycle_count(compose(rows[j], reverse(rows[i])))
             for i in (0, 2) for j in (1, 3)}
    assert q + 1 - mixed[2, 3] - mixed[0, 1] == 2 * length + 2 * g2
    assert q + 1 - mixed[2, 1] - mixed[0, 3] == (
        2 * length + 1 + g2 - cycle_count(compose(perm, sigma)))

    tri = regina.Triangulation3()
    tets = tri.newTetrahedra(2 * q)
    black = {x: j for j, x in enumerate(sorted(rows[0]))}
    white = {x: j + q for j, x in enumerate(sorted(rows[0].values()))}
    identity = regina.Perm4()
    for i, row in enumerate(rows):
        for x, y in row.items():
            tets[black[x]].join(i, tets[white[y]], identity)
    # The 023 residue is the coloured link of vertex 1.
    links = {tet.vertex(1).index(): tet.vertex(1) for tet in tets}
    assert len(links) == 1
    assert next(iter(links.values())).buildLink().eulerChar() == 2 - 2 * g2
    assert tri.isSphere() == (g2 == 0)
    return g2 == 0


def padded_shores(rows, pi):
    length = len(pi)
    p = next(t for t in range(5 * length + 11, 10 * length + 20)
             if all(t % i for i in range(2, isqrt(t) + 1)))
    counts = (3, 2, 0, p - 5 * length - 6)
    new = 6 * length
    for i, repeats in enumerate(counts):
        for _ in range(repeats):
            insert_melon(rows, i, 4 if i == 0 else 0, new)
            new += 1
    observed = Counter()
    for x in rows[0]:
        ends = [row[x] for row in rows]
        for i in range(4):
            if len({ends[j] for j in range(4) if j != i}) == 1:
                observed[i] += 1
    assert tuple(observed[i] for i in range(4)) == counts
    for j, dest in enumerate(pi):
        assert {rows[3][6*j + t] for t in (1, 2)} == {6*dest + 1, 6*dest + 5}
    f0, f1, f2, f3 = rows
    pairs = [(compose(reverse(f2), f0), compose(reverse(f3), f1)),
             (compose(f0, reverse(f2)), compose(f1, reverse(f3)))]
    for r, v in pairs:
        sizes = cycle_lengths(r)
        assert sizes.count(5) == 1 and set(sizes) <= {1, 2, 3, 5}
        assert (p - len(sizes)) % 2 == 1
        assert len(sizes) + cycle_count(v) == p + 1
        assert cycle_lengths(compose(r, reverse(v))) == [p]
    return pairs


def verify_two_banks(pi, tau):
    rows = registered_chain(pi)
    for j, dest in enumerate(tau):
        x, w = 6 * j, 6 * dest
        rows[3][x + 3], rows[3][x + 4] = w + 4, w + 3
        rows[1][x + 3], rows[1][x + 4] = w + 3, w + 4
    size = len(pi)
    perm, other = (dict(enumerate(x)) for x in (pi, tau))
    rho = {j: (j - 1) % size for j in range(size)}
    def twice_genus(a):
        return size + 1 - cycle_count(a) - cycle_count(compose(a, rho))
    twice_expected = (twice_genus(perm) + twice_genus(compose(perm, other))
                      + size - cycle_count(compose(other, other)))
    euler = sum(cycle_count(compose(rows[b], reverse(rows[a])))
                for a, b in ((0, 2), (2, 3), (0, 3))) - len(rows[0])
    assert 2 - euler == twice_expected


if __name__ == '__main__':
    for size in range(1, 8):
        successes = 0
        reference = None
        for pi in permutations(range(size)):
            rows = registered_chain(pi)
            successes += verify(rows, pi)
            if size in (2, 4):
                pairs = padded_shores(rows, pi)
                if reference is None:
                    reference = pairs
                else:
                    assert pairs == reference
        if size <= 4:
            for pi in permutations(range(size)):
                for tau in permutations(range(size)):
                    verify_two_banks(pi, tau)
        assert successes == comb(2 * size, size) // (size + 1)
        print(f'{size} pieces: {successes} spheres', flush=True)
