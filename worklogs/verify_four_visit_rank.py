"""Check the pivot choices and the two support-rank estimates on binary bases."""

from collections import Counter, defaultdict
from random import Random


def mask(xs):
    z = 0
    for i in xs:
        z ^= 1 << i
    return z


def bits(z):
    while z:
        yield (z & -z).bit_length() - 1
        z &= z - 1


def basis(rows):
    b = {}
    for i, r in rows.items():
        z = mask(r)
        tag = 1 << i
        while z:
            u = z.bit_length() - 1
            if u not in b:
                b[u] = (z, tag)
                break
            col, t = b[u]
            z ^= col
            tag ^= t
    return b


def unit(b, v):
    z = 1 << v
    tag = 0
    while z:
        col, t = b[z.bit_length() - 1]
        z ^= col
        tag ^= t
    return set(bits(tag))


def split(rows):
    n = len(rows)
    assert len(basis(dict(enumerate(rows)))) == n
    deg = Counter(i for r in rows for i in r)
    assert max(deg.values()) <= 4 and min(map(len, rows)) >= 2
    name = list(range(n))
    triples = []
    h = n
    for r in rows:
        if len(r) == 2:
            u, v = [name[i] for i in r]
            assert u != v
            name = [u if a == v else a for a in name]
            continue
        z = list(r)
        while len(z) > 3:
            triples.append((z[0], z[1], h))
            z = [h] + z[2:]
            h += 1
        triples.append(tuple(z))
    name += list(range(n, h))
    table = {i: tuple(name[x] for x in r) for i, r in enumerate(triples)}
    d1 = Counter(x for r in table.values() for x in r)
    deficit = 4 * n - sum(map(len, rows))
    trees = Counter(name[:n])
    for x, m in trees.items():
        loss = sum(4 - deg[i] for i in range(n) if name[i] == x)
        assert d1[x] == 2 * m + 2 - loss
    original = {x for x, m in trees.items() if m == 1 and d1[x] == 4}
    helpers = set(range(n, h))
    assert all(d1[x] == 2 for x in helpers)
    assert len(basis(table)) == len(table) == 2 * n - deficit
    return table, original, helpers, deficit, n - len(trees)


def mixed_step(active, inc, drop, stats, w, r, remote):
    drop({w}, remote)
    comp = set(active()[r])
    surrounding = inc[w]
    while True:
        u = comp | {
            x for i in surrounding if set(active()[i]) & comp for x in active()[i]
        }
        if u == comp:
            break
        comp = u
    assert 2 <= len(comp) <= 5
    rest = {
        i: len(set(row) & comp)
        for i, row in active().items()
        if i not in surrounding and set(row) & comp
    }
    assert all(len(active()[i]) == 3 for i in rest)
    assert sum(rest.values()) >= 6
    repeat = next((i for i in rest if rest[i] >= 2), None)
    if repeat is None:
        drop(comp)
        stats["second payment"] += 1
        return 2
    inside = active()[repeat]
    x = next((j for j in inside if j not in comp), inside[0])
    assert unit(basis(active()), x) <= surrounding | {repeat}
    drop({x})
    stats["repeated tree"] += 1
    return 1


def check_support(active, expansions, labels, allowed, mult, stats, name):
    seen = Counter()
    vecs = {}
    for w in labels:
        z = 0
        for j in expansions[w] & allowed:
            z ^= mask(active[j])
        assert z
        seen.update(bits(z))
        vecs[w] = list(bits(z))
    assert max(seen.values(), default=0) <= mult
    assert len(labels) <= mult * len(basis(vecs)) <= mult * len(allowed)
    stats[name] += len(labels)


def local(rows, stats):
    a, original, helpers, delta, _ = split(rows)
    active = dict(a)
    removed = set()
    paid = 0

    def drop(xs, omit=None):
        nonlocal active
        assert not (removed & xs)
        removed.update(xs)
        if omit is not None:
            del active[omit]
        active = {i: tuple(x for x in r if x not in xs) for i, r in active.items()}
        b = basis(active)
        assert len(b) == len(a) - len(removed)
        keep = set()
        for _, t in b.values():
            keep.update(bits(t))
        active = {i: r for i, r in active.items() if i in keep}
        assert len(active) == len(b)

    def incidence():
        inc = defaultdict(set)
        for i, r in active.items():
            if len(r) == 3:
                for x in r:
                    inc[x].add(i)
        return inc

    while True:
        column = next((x for x, rs in incidence().items() if len(rs) >= 6), None)
        if column is None:
            break
        stats["greedy"] += 1
        paid += 1
        drop({column})
    targets = {
        mask(r).bit_length() - 1
        for r in active.values()
        if len(r) == 3 and len(set(r)) < 3
    }
    stats["unit rows"] += len(targets)
    drop(targets)

    while True:
        inc = incidence()
        triples = {i for i, r in active.items() if len(r) == 3}
        assert all(len(set(active[i])) == 3 for i in triples)
        low = {x for x in helpers if len(inc[x]) == 2}
        high = {x for x in original if len(inc[x]) == 4}
        clean = low | high
        clean_rows = {i for i in triples if set(active[i]) <= clean}
        full = {i for i in clean_rows if set(active[i]) <= high}
        eligible = {w for w in high if inc[w] & full and inc[w] <= clean_rows}
        b = basis(active)
        expand = {w: unit(b, w) for w in high}
        hood = {w: {j for i in inc[w] for x in active[i] for j in inc[x]} for w in high}
        for w in sorted(high):
            if expand[w] <= hood[w]:
                stats["local unit"] += 1
                drop({w})
                p = 0
                break
            if w in eligible and (expand[w] & triples) - hood[w]:
                r = min(inc[w] & full)
                other = min((expand[w] & triples) - hood[w])
                p = mixed_step(lambda: active, inc, drop, stats, w, r, other)
                break
            move = next(
                (
                    (i, x)
                    for i in expand[w] & triples
                    for x in active[i]
                    if x in low and not (inc[x] & inc[w])
                ),
                None,
            )
            if move:
                i, x = move
                drop({w}, i)
                assert len(incidence()[x]) == 1
                drop({x})
                p = 1
                stats["helper"] += 1
                break
        else:
            break
        paid += p
        assert sum(len(r) == 3 for r in active.values()) + 5 * p + 1 <= len(triples)
    tau = len(a) - len(triples)
    e = delta + 3 * tau
    assert 11 * (tau - 5 * paid) >= tau
    touched = sum(len(v) for x, v in inc.items() if x not in clean)
    assert touched <= 5 * e and len(rows) <= len(high) + 2 * e
    short = set(active) - triples
    check_support(active, expand, eligible, short, 80, stats, "eligible supports")
    y = set(active) - (clean_rows - full)
    assert len(y) <= 3 * touched + 108 * tau
    check_support(active, expand, high, y, 13, stats, "high supports")
    assert len(rows) <= 197 * delta + 1995 * tau
    assert 22000 * (delta + tau - 5 * paid) >= len(rows)
    stats["bases"] += 1


def band(n, period, rng):
    a = []
    for i in range(n - 3):
        width = period[i % len(period)]
        row = list(range(i, min(n, i + width)))
        if i <= n - 3 < i + width and i + width == n - 2:
            row.remove(n - 3)
        rng.shuffle(row)
        a.append(row)
    a.extend([[n - 3, n - 2, n - 1], [n - 2, n - 1], [n - 3, n - 1]])
    for j in range(n - 3, n):
        while sum(j in r for r in a) > 4:
            r = next(r for r in a[:-3] if j in r and len(r) > 2)
            r.remove(j)
    return a


def main():
    rng = Random(752)
    stats = Counter()
    for period in ((4,), (5, 3), (3, 5), (6, 2)):
        for _ in range(15):
            local(band(110, period, rng), stats)
    custom = band(110, (4,), rng)
    x = 45
    custom[x - 2].append(x + 2)
    custom[x - 1].extend((x + 3, x + 5))
    custom[x : x + 3] = [
        [x, x + 1, x + 2],
        [x + 1, x + 3, x + 4],
        [x + 2, x + 3, x + 4],
    ]
    swap = {0: x, x: 0}
    local([[swap.get(y, y) for y in row] for row in custom], stats)
    # The initial tree on 19,20,21 leaves short rows in the
    # expansion of a high variable with clean neighbours.
    local(
        [
            [0, 1, 2],
            [0, 2, 3],
            [0, 3, 4],
            [0, 4, 5],
            [4, 5, 16],
            [1, 3, 11],
            [5, 4, 7],
            [5, 2, 8],
            [1, 17, 15],
            [2, 10, 6],
            [1, 9, 13],
            [3, 14, 12],
            [14, 10, 19],
            [13, 12, 19],
            [15, 8, 19],
            [17, 7, 20],
            [14, 11, 20],
            [9, 6, 21],
            [18, 16, 21],
            [6, 7, 21],
            [19, 20],
            [20, 21],
        ],
        stats,
    )
    for n in range(3, 18):
        for _ in range(90):
            slots = list(range(n)) * 4
            rng.shuffle(slots)
            rows = [slots[i : i + 4] for i in range(0, len(slots), 4)]
            for r in rows:
                del r[rng.randrange(2, 5) :]
            if len(basis(dict(enumerate(rows)))) == n:
                local(rows, stats)
    assert all(
        stats[k]
        for k in (
            "eligible supports",
            "high supports",
            "greedy",
            "unit rows",
            "local unit",
            "helper",
            "repeated tree",
            "second payment",
        )
    )
    print(stats)


if __name__ == "__main__":
    main()
