"""Check deletion of fixed sheets against the original six-return boundary matrix."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_block_quotients_of_three_layer_tables import first_betti
from verify_six_sheet_three_page_returns import cycles, inverse, path

WORDS = ('x', 'y', 'z', 'xY', 'xZ', 'yZ')


def orbits(rows):
    unseen = set(range(len(rows[0])))
    parts = []
    while unseen:
        reached = [unseen.pop()]
        for i in reached:
            for row in rows:
                j = row[i]
                if j in unseen:
                    unseen.remove(j)
                    reached.append(j)
        parts.append(sorted(reached))
    return parts


def restrict(row, active):
    ids = {v: j for j, v in enumerate(active)}
    out = []
    for v in active:
        v = row[v]
        while v not in ids:
            v = row[v]
        out.append(ids[v])
    return tuple(out)


def literal_betti(rows):
    return first_betti(dict(zip('xyz', rows)), WORDS)


def twice_genus(a, b):
    cells = sum(len(list(cycles(p))) for p in (a, b, path(a, inverse(b))))
    return len(a) + 2*len(orbits((a, b))) - cells


def link_genera(rows):
    u, x, v = rows
    back = inverse(v)
    return (twice_genus(u, x), twice_genus(u, v), twice_genus(x, v),
            twice_genus(path(u, back), path(x, back)))


def check(rows, counts, singular):
    u, x, v = rows
    n = len(v)
    if len(orbits(rows)) != 1:
        return
    old = len(orbits((u, x)))
    genera = link_genera(rows)
    active = [i for i in range(n) if v[i] != i]
    if not active:
        assert literal_betti(rows) == genera[0]
        return
    reduced = tuple(restrict(g, active) for g in rows)
    parts = orbits(reduced)
    excess = 1 + len(orbits(reduced[:2])) - old - len(parts)
    assert excess >= 0
    rank = sum(literal_betti(tuple(restrict(g, part) for g in reduced)) for part in parts)
    old_rank = literal_betti(rows)
    after = link_genera(reduced)
    assert all(small <= large for small, large in zip(after, genera))
    assert sum(genera) <= 2*old_rank
    assert rank + excess <= old_rank + after[0]
    if genera[0]:
        singular[len(active) < n] += 1
        return
    assert old_rank == rank + excess
    if len(active) == 2:
        i, j = active
        together = old == 1
        share_cycle = any(i in c and j in c for g in (u, x) for c in cycles(g))
        assert rank + excess == int(together and not share_cycle)
    counts[len(active) < n, excess > 0, len(parts) > 1] += 1


if __name__ == '__main__':
    counts = Counter()
    singular = Counter()
    for n in (2, 3, 4):
        stock = list(permutations(range(n)))
        for rows in product(stock, repeat=3):
            check(rows, counts, singular)
    rng = Random(55132)
    for n in (5, 6, 8, 12):
        for _ in range(800):
            rows = []
            for _ in range(3):
                g = list(range(n))
                for _ in range(rng.randrange(1, n+1)):
                    i, j = rng.sample(range(n), 2)
                    g[i], g[j] = g[j], g[i]
                rows.append(tuple(g))
            check(rows, counts, singular)
    print('nonplanar bases and proper reductions:', sum(singular.values()), singular[True])
    print('connected planar-base nonempty supports:', sum(counts.values()))
    for criterion, name in enumerate(('proper support', 'positive free rank', 'disconnected reduction')):
        print(name, sum(n for flags, n in counts.items() if flags[criterion]))
