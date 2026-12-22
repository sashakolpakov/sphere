"""Run with PYTHONPATH=worklogs python3 -B worklogs/verify_modular_paths.py."""

from collections import Counter, defaultdict
from random import Random

from verify_registration_blocks import rank
from verify_two_hub_rotations import cyc, inv, mul, orbs


def bits(seq):
    value = 0
    for i in seq:
        value ^= 1 << i
    return value


class Parts:
    def __init__(self, n):
        self.parent = list(range(n))

    def root(self, i):
        while self.parent[i] != i:
            self.parent[i] = self.parent[self.parent[i]]
            i = self.parent[i]
        return i

    def join(self, i, j):
        self.parent[self.root(i)] = self.root(j)


def check(x, z, stats, rng):
    n = len(x)
    own = [i for i in range(n) if i < x[i]]
    k = len(own)
    f = n - 2 * k
    q = mul(x, z)
    y = mul(q, x, inv(q))
    labels = {a: j for j, i in enumerate(own) for a in (i, x[i])}
    # Keep separate nodes for the three visits at each ordinary end.
    val = [labels.get(a, -1) for i in range(n) for a in (i, z[i], z[x[i]])]
    end = {i: tuple(3 * i + j for j in range(3) if val[3 * i + j] >= 0) for i in labels}
    for i in labels:
        assert sorted(val[a] for a in end[i]) == sorted(val[a] for a in end[x[i]])
    long = sum(len(w) for w in orbs(z) if len(w) > 3)
    good = [
        w
        for w in orbs(z)
        if len(w) <= 3 and all(i in labels and z[x[i]] in labels for i in w)
    ]
    marked = {i for w in good for i in w}
    assert n - len(marked) <= long + 6 * f
    rows = [end[i] for i in own] + [tuple(3 * i + 2 for i in w) for w in good]
    vectors = [bits(val[a] for a in w) for w in rows]
    for j, w in enumerate(good, k):
        v = 0
        for i in w:
            v ^= vectors[labels[i]]
            assert y[x[z[i]]] == x[z[x[i]]]
            # A virtual turn from Z X (Z i) to Y X (Z i).
            assert z[y[x[z[x[i]]]]] == z[x[z[i]]]
        assert v == vectors[j]
    # The ordinary square equations have the same binary nullity.
    square = [bits((i, q[i], z[i])) for i in range(n)]
    assert n - rank(square) == k - rank(vectors[:k])
    if rank(vectors[:k]) != k:
        return
    stats["full"] += 1
    zi = inv(z)

    def paths(live, sizes, cut):
        nodes = [a for w in end.values() for a in w if val[a] in live]
        parts = Parts(3 * n)
        deg = Counter()
        joins = defaultdict(list)

        def link(a, b):
            deg[a] += 1
            deg[b] += 1
            parts.join(a, b)

        for i, uid in labels.items():
            if uid in live and zi[i] in labels and (not cut or i in marked):
                link(3 * i, 3 * zi[i] + 1)
            if sizes is not None and sizes[uid] == 2:
                a, b = (a for a in end[i] if val[a] in live)
                link(a, b)
                joins[uid].append(a)
            elif i < x[i]:
                for j, t in enumerate((0, 2, 1)):
                    a = 3 * i + j
                    b = 3 * x[i] + t
                    assert val[a] == val[b]
                    if val[a] in live:
                        link(a, b)
        if sizes is not None:
            for j, w in enumerate(rows[k:], k):
                if sizes[j] == 2:
                    a, b = (a for a in w if val[a] in live)
                    link(a, b)
                    joins[j].append(a)
        assert set(deg) <= set(nodes)
        free = Counter()
        for a in nodes:
            assert deg[a] <= 2
            free[parts.root(a)] += 2 - deg[a]
        assert set(free.values()) <= {0, 2}
        loops = {r for r in free if free[r] == 0}
        return parts, free, loops, joins

    default, free, loops, _ = paths(set(range(k)), None, False)
    assert not loops and len(free) == k
    assert len({(default.root(a), val[a]) for w in end.values() for a in w}) == k
    for initial in (0, 1, 2, rng.randrange(1, 1 + k // 3)):
        gone = set(rng.sample(range(k), initial))
        classes = Parts(k)

        def drop(u, gone=gone, classes=classes):
            gone.update(i for i in range(k) if classes.root(i) == classes.root(u))

        while True:
            before = len(gone), len({classes.root(i) for i in range(k)})
            for w in rows:
                active = [val[j] for j in w if val[j] not in gone]
                if len(active) == 1:
                    drop(active[0])
                elif len(active) == 2:
                    classes.join(*active)
                elif len(active) == 3 and len({classes.root(i) for i in active}) < 3:
                    drop(active[0])
            for w in good:
                if len(w) == 3:
                    six = [val[3 * i + j] for i in w for j in (0, 2)]
                    if gone.isdisjoint(six) and len({classes.root(i) for i in six}) < 6:
                        drop(six[0])
            if before == (len(gone), len({classes.root(i) for i in range(k)})):
                break
        if len(gone) == k:
            continue
        live = set(range(k)) - gone
        e = len(gone)
        d = len({classes.root(i) for i in live})
        sizes = [sum(val[a] in live for a in w) for w in rows]
        assert 1 not in sizes
        u = sizes[:k].count(2)
        v = sizes[k:].count(2)
        disclosed = sizes[:k].count(0)
        b = sum(
            sizes[j] == 0 and any(labels[i] in live for i in w)
            for j, w in enumerate(good, k)
        )
        assert u <= 3 * (e - disclosed) + 2 * f
        binary = Parts(k)
        for w, t in zip(rows, sizes, strict=True):
            if t == 2:
                binary.join(*(val[a] for a in w if val[a] in live))
        d0 = len({binary.root(i) for i in live})
        assert d <= d0
        jf = rank(r for r, t in zip(vectors, sizes, strict=True) if not t)
        assert jf <= disclosed + b
        # Upper bound for any history of binary identifications.
        jm = k - e - d0 + jf
        K = k - d - jm
        assert K >= 0

        uncut, free, loops, joins = paths(live, sizes, False)
        assert len(free) - len(loops) == k - e - v
        projected = [
            bits(j for j, l in joins.items() for a in l if uncut.root(a) == r)
            for r in loops
        ]
        assert rank(projected) == len(loops) <= u + v - (k - e) + d0
        used0 = {uncut.root(a) for j, w in enumerate(rows) if sizes[j] == 3 for a in w}
        assert len(used0) <= u + d0 - b
        modified, free, loops, joins = paths(live, sizes, True)
        used = {
            modified.root(a) for j, w in enumerate(rows) if sizes[j] == 3 for a in w
        }
        virtual = {modified.root(a) for j, l in joins.items() if j >= k for a in l}
        assert (loops & used) <= virtual
        h = len(used)
        assert h <= k - e + long + 6 * f
        assert (
            h
            <= u + d0 - b + long + 6 * f
            <= k - jm + 2 * (e - disclosed) + long + 8 * f
        )
        stats["active loops"] += len(loops & used)
        stats["cut"] += h > len(used0)
        stats["binary"] += bool(u + v)
        stats["fixed"] += bool(f)
        stats.update(Counter(len(w) for w in good))
        stats["checks"] += 1
        if not f and 3 * len(good) == n and all(len(w) == 3 for w in good):
            stats["modular"] += 1
            stats["modular loops"] += len(loops & used)

        supports = {
            j: tuple(sorted(classes.root(val[a]) for a in w))
            for j, w in enumerate(rows)
            if sizes[j] == 3
        }
        types = sorted(set(supports.values()))
        T = len(types)
        assert rank(bits(w) for w in types) == d
        relations = []
        for j, w in enumerate(good, k):
            active = [
                types.index(supports[t])
                for t in [*(labels[i] for i in w), j]
                if sizes[t] == 3
            ]
            assert len(active) in (0, 2, 4)
            if len(active) == 2:
                assert active[0] == active[1]
            if len(active) == 4:
                assert len(set(active)) == 4
                relations.append(active)
        rng.shuffle(relations)
        basis = []
        merged = Parts(3 * T)
        for rel in relations:
            vec = bits(rel)
            if rank([*basis, vec]) == len(basis):
                continue
            basis.append(vec)
            common = defaultdict(list)
            for a in rel:
                for j, g in enumerate(types[a]):
                    common[g].append(3 * a + j)
            for s in common.values():
                merged.join(*s)
        loc = defaultdict(set)
        for a, w in supports.items():
            for j in rows[a]:
                loc[modified.root(j)].add(
                    merged.root(3 * types.index(w) + w.index(classes.root(val[j])))
                )
        assert all(len(r) == 1 for r in loc.values())
        assert (
            h
            >= len({merged.root(j) for j in range(3 * T)})
            >= 3 * T - 6 * len(basis)
            >= 6 * d - 3 * T
        )
        if max(Counter(j for w in types for j in w).values()) <= 4:
            assert 5 * d <= 2 * k + K + 3 * long + 20 * f
            stats["threshold"] += 1


def main():
    rng = Random(931)
    stats = Counter()
    for size in (18, 36, 54, 72, 108, 180):
        for f in (0, 1, 2):
            for variant in (0, 1, 2):
                n = size + f
                for _ in range(180 if not f and not variant else 40):
                    cyclelist = []
                    j = 0
                    while j < n:
                        t = min(
                            n - j,
                            (3, rng.choice([1, 2, 3, 3, 3]), rng.choice([2, 3, 4, 5]))[
                                variant
                            ],
                        )
                        cyclelist.append(tuple(range(j, j + t)))
                        j += t
                    z = cyc(n, *cyclelist)
                    sites = rng.sample(range(n), n)
                    x = cyc(n, *[sites[i : i + 2] for i in range(0, size, 2)])
                    check(x, z, stats, rng)
    for K in range(30):
        for s in range(K + 1):
            for W in range(5):
                for d in range(8 * K + 1):
                    k = d + K + 5 * s + W
                    extra = max(0, 5 * d - 2 * k - K)
                    assert 155 * (65 * s + 13 * d + 5 * (K - s)) <= 65 * (
                        28 * k + extra
                    )
    assert all(
        stats[a]
        for a in [
            1,
            2,
            3,
            "checks",
            "active loops",
            "modular",
            "modular loops",
            "cut",
            "binary",
            "fixed",
            "threshold",
        ]
    )
    print(stats)


if __name__ == "__main__":
    main()
