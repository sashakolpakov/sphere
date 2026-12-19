"""Test additive and nonabelian witnesses for the four rooted orders."""

from itertools import permutations, product
from math import prod

from verify_two_rooted_shuffles import compose, cyc, orbit


def rank(values):
    pivots = {}
    for x in values:
        while x and x.bit_length() in pivots:
            x ^= pivots[x.bit_length()]
        if x:
            pivots[x.bit_length()] = x
    return len(pivots)


def prefix_rows(order):
    rows = {}
    used = 0
    for i in order:
        rows[i] = used
        used |= 1 << i
    return rows


def differences(rows, a, b):
    return [rows[a][i] ^ rows[b][i] for i in sorted(rows[a])]


def native_rows(s, t, m, n, a, d):
    values = [1 << d]
    ordinary = {i: (1 << i) ^ (0 if s[i] == a else 1 << s[i]) for i in s}
    primed = {i: (1 << (a if i == d else i)) ^ (1 << t[i]) for i in s}
    values += [ordinary[i] ^ ordinary[m[i]] for i in s]
    values += [primed[i] ^ primed[n[i]] for i in s]
    return values


def components(m, n):
    unseen = set(m)
    count = 0
    while unseen:
        count += 1
        todo = [unseen.pop()]
        while todo:
            i = todo.pop()
            for j in (m[i], n[i]):
                if j in unseen:
                    unseen.remove(j)
                    todo.append(j)
    return count


def check_distances(left, right):
    b = len(left)
    p, q = cyc([-1] + left), cyc([-1] + right)
    r = compose(q, {v: k for k, v in p.items()})
    remaining = set(r)
    cycles = 0
    while remaining:
        remaining.difference_update(orbit(r, min(remaining)))
        cycles += 1
    x, y = prefix_rows(left), prefix_rows(right)
    assert rank(x[i] ^ y[i] for i in left) == b + 1 - cycles


def algebra_case(data):
    pairing, swap, a, d, bank = data
    size = len(pairing)
    s = cyc(list(range(size)))
    m = {}
    for i, j in zip(pairing[::2], pairing[1::2]):
        m[i], m[j] = j, i
    change = {i: {swap: s[swap], s[swap]: swap}.get(i, i) for i in s}
    t, n = [compose(change, compose(g, change)) for g in (s, m)]
    f, h = compose(s, m), compose(t, n)
    orders = [orbit(s, a), orbit(t, t[d]), orbit(f, a), orbit(h, h[d])]
    rows = [prefix_rows(q) for q in orders]
    first, second = differences(rows, 0, 1), differences(rows, 2, 3)
    both = first + second
    mask = sum(1 << i for i in bank)
    subranks = []
    for subset in (mask, ((1 << size) - 1) ^ mask):
        selected = [[i for i in ls if (1 << i) & subset] for ls in orders]
        assert selected[0] == selected[1] and selected[2] == selected[3]
        check_distances(selected[0], selected[2])
        subranks.append(rank(x & subset for x in both))
    assert sum(subranks) == rank(both)
    assert rank(x & mask for x in first) * 2 == rank(first)
    assert rank(x & mask for x in second) * 2 == rank(second)
    native = native_rows(s, t, m, n, a, d)
    assert size - rank(native) >= size - sum(subranks) - components(m, n) + 1
    records = []
    for w in range(1 << size):
        if any((w & row).bit_count() % 2 for row in both):
            continue
        p = sum(
            ((w & row).bit_count() % 2) << i
            for i, row in enumerate(differences(rows, 0, 2))
        )
        assert all((p & row).bit_count() % 2 == 0 for row in native)
        if not p:
            assert w.bit_count() % 2 == 0
        records.append((w, p))
    assert len(records) == 1 << (size - rank(both))
    return orders, (s, t, m, n), records


def nonabelian(orders, maps, extras):
    group = list(permutations(range(3)))
    unit = group.index(tuple(range(3)))
    times = [
        [group.index(tuple(p[q[i]] for i in range(3))) for q in group] for p in group
    ]
    inv = [row.index(unit) for row in times]
    s, t, m, n = maps
    checked = 0
    noncommuting = 0
    for free in product(range(6), repeat=len(extras)):
        weights = [unit] * len(s)
        for i, v in zip(extras, free):
            weights[i] = v
        prefixes = []
        for ls in orders:
            val = unit
            pref = {}
            for i in ls:
                pref[i] = val
                val = times[val][weights[i]]
            if val != unit:
                break
            prefixes.append(pref)
        if (
            len(prefixes) < 4
            or prefixes[0] != prefixes[1]
            or prefixes[2] != prefixes[3]
        ):
            continue
        p = [times[prefixes[0][i]][inv[prefixes[2][i]]] for i in s]
        assert p[orders[0][0]] == p[orders[1][-1]] == unit
        for adj, matching in ((s, m), (t, n)):
            changes = [times[inv[p[adj[i]]]][p[i]] for i in s]
            assert all(times[changes[i]][changes[matching[i]]] == unit for i in s)
        if components(m, n) == 1 and all(v == unit for v in p):
            assert all(v == unit for v in weights)
        checked += 1
        noncommuting += any(times[x][y] != times[y][x] for x in free for y in free)
    return checked, noncommuting


def main():
    cases = [
        ([2, 0, 3, 1], 0, 0, 1, {2, 3}),
        ([0, 3, 1, 5, 7, 2, 4, 6], 1, 1, 2, {1, 2}),
        ([11, 8, 5, 0, 7, 1, 9, 2, 6, 3, 10, 4], 2, 2, 3, {2, 3}),
    ]
    linear = []
    counts = []
    for i, data in enumerate(cases):
        orders, maps, records = algebra_case(data)
        linear.append(len(records))
        extras = [(0, 1, 2, 3), (0, 3, 4, 5, 6), (0, 1, 4, 5, 6)][i]
        counts.append(nonabelian(orders, maps, extras))
    assert prod(linear) > 1 and sum(n for _, n in counts) > 0
    print(
        f"{sum(linear)} binary weights, {sum(c for c, _ in counts)} S3 assignments, "
        f"including {sum(n for _, n in counts)} with noncommuting weights"
    )


if __name__ == "__main__":
    main()
