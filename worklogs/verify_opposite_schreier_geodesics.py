"""Check opposite-row geodesics against the original two Schreier generators."""

from itertools import permutations
from math import comb
from random import Random

from verify_two_stem_rotation_transfers import circuits, compose, inverse
from verify_shortened_schreier_cycles import return_dimension


def length(p):
    return len(p) - len(list(circuits(p)))


def dist(p, q):
    return length(compose(inverse(p), q))


def orbit_count(rows):
    unseen = set(range(len(rows[0])))
    count = 0
    while unseen:
        frontier = [unseen.pop()]
        count += 1
        while frontier:
            site = frontier.pop()
            for row in rows:
                nxt = row[site]
                if nxt in unseen:
                    unseen.remove(nxt)
                    frontier.append(nxt)
    return count


def check(rows):
    p, b, t, c = rows
    d = len(p)
    shift = tuple(4 * i + (j + 1) % 4 for i in range(d) for j in range(4))
    within = tuple(4 * rows[j][i] + j for i in range(d) for j in range(4))
    dimension = return_dimension(shift, within)
    k = orbit_count([p, t])
    bound = length(p) + length(t) + 2 * (k - 1)
    costs = [dist(p, v) + dist(v, t) for v in (b, c)]
    if dimension == 0:
        assert max(costs) <= bound
    if k == 1 and length(p) + length(t) == d - 1:
        assert (dimension == 0) == (costs == [d - 1, d - 1])
    return dimension == 0


if __name__ == "__main__":
    for d in range(1, 5):
        p, t = [list(range(d)) for _ in range(2)]
        for i in range(d - 1):
            row = (p, t)[i % 2]
            row[i], row[i + 1] = i + 1, i
        all_rows = list(permutations(range(d)))
        accepted = sum(check([p, b, t, c]) for b in all_rows for c in all_rows)
        assert accepted == (comb(2 * d, d) // (d + 1)) ** 2
        print(d, accepted)
    rng = Random(991)
    for _ in range(150):
        rows = [rng.sample(range(6), 6) for _ in range(4)]
        if orbit_count(rows) == 1:
            check(rows)
