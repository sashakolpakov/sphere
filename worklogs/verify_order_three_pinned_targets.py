"""Check the signed permutation on cycle and terminal coordinates."""

from collections import Counter
from random import Random

from verify_order_three_twisted_square import defect
from verify_two_hub_rotations import c, cyc, inv, invert, mul, o, orbs


def test(d, z, cut, stats):
    n = len(d)
    f = orbs(d)
    q = len(f)
    a = mul(z, d)
    y = mul(d, d, inv(z), inv(d))
    b = [[], []]
    intact = []
    paths = []
    for h in orbs(a):
        if cut.isdisjoint(h):
            intact.append(h)
            continue
        b[len(h) % 2].append(h)
        for i in h:
            if i in cut:
                path = [a[i]]
                while path[-1] not in cut:
                    path.append(a[path[-1]])
                paths.append(path)
    assert sum(map(len, intact + paths)) == n
    m = [
        [(a[i] == j and i not in cut) - (d[i] == j) - (d[d[i]] == j) for j in range(n)]
        for i in range(n)
    ]
    mi = invert(m)
    if mi is None:
        stats["not unimodular"] += 1
        return
    stats["accepted"] += 1
    out = f + [(u[0],) for u in paths]
    inp = f + [(u[-1],) for u in paths]
    wt = [3 // len(u) for u in f] + [1] * len(paths)
    pi = []
    for i, u in enumerate(out):
        row = [
            2 * (i == j and i < q) + wt[j] * sum(mi[k][l] for k in u for l in v)
            for j, v in enumerate(inp)
        ]
        assert sum(map(abs, row)) == 1
        pi.append(row.index(-1))
    assert sorted(pi) == list(range(len(pi)))
    assert [wt[j] for j in pi] == wt
    internal = [h for h in orbs(pi) if max(h) < q]

    def spectrum(v):
        return Counter(len(h) % 2 for h in v)

    assert spectrum(internal) == spectrum(intact)
    odd = 0
    for i, path in enumerate(paths, q):
        if len(path) % 2:
            odd += 1
            assert pi.index(i) < q
    stats["odd paths"] += odd
    stats["even paths"] += len(paths) - odd
    stats["cut odd cycles"] += len(b[1])
    stats["cut even cycles"] += len(b[0])
    rhs = 2 * len(b[0]) + len(b[1]) - odd
    bad = sum(all(len(path) % 2 == 0 for path in paths if path[0] in h) for h in b[0])
    assert c(mul(inv(y), z)) - q <= rhs <= 2 * bad
    if o(y, z) == 1 and defect(y, z) == 0:
        assert defect(z, d) <= 2 * bad
        stats["positive excess"] += int(defect(z, d) > 0)


def main():
    stats = Counter()
    rng = Random(259230)
    for n in (2, 3, 4, 5, 6, 7, 9, 12):
        for j in range(110):
            r = rng.randint(0, n // 3) if j % 4 == 0 else n // 3
            d = cyc(n, *(tuple(range(i, i + 3)) for i in range(0, 3 * r, 3)))
            z = tuple(rng.sample(range(n), n))
            cut = set(rng.sample(range(n), rng.randrange(1, n + 1)))
            test(d, z, cut, stats)
    print(dict(stats))
    assert stats["positive excess"]
    assert stats["odd paths"] and stats["cut odd cycles"] and stats["cut even cycles"]


if __name__ == "__main__":
    main()
