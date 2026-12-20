"""Check the one-arrow update, recovery, exact costs and mother actions."""

from itertools import pairwise
from random import Random

from verify_live_factor_mother import build
from verify_one_walk_free_group import inverse, mul


def left(x, y):
    return mul(inverse(x), y)


def check(d, depths, rng, mixed, action=False):
    h = 2**d
    n = h - 1 + len(depths)
    basis = {i: [i] for i in range(1, n + 1)}
    if mixed and n >= 2:
        for _ in range(n):
            a, b = rng.sample(range(1, n + 1), 2)
            basis[a] = left(basis[b], basis[a])
    b = sum(map(len, basis.values()))
    at = list(range(h))
    goes = [0] * h
    factors = {i: basis[i] for i in range(1, h)}

    def state(v=1):
        if v >= h:
            return [], 0, [], []
        l, lc, x, y = state(2 * v)
        r, rc, u, t = state(2 * v + 1)
        w = basis[at[v]]
        if goes[v]:
            l.insert(lc, at[v])
            assert factors[at[v]] == mul(w, inverse(y))
            return l + r, len(l) + rc, mul(x, w, u), t
        r.insert(rc, at[v])
        assert factors[at[v]] == left(u, w)
        return l + r, lc, x, mul(y, w, t)

    def read(names):
        return mul(*(factors[i] for i in names))

    row, cursor, x, y = state()
    assert cursor == 0
    initial = row.copy()
    trace = [(k, i) for i, k in enumerate(initial)]
    live = initial.copy()
    crossing = 0
    for t, m in enumerate(depths, h):
        v = 1
        for _ in range(m):
            v = 2 * v + goes[v]
        assert (read(live[:cursor]), read(live[cursor:])) == (x, y)
        q = state(2 * v + goes[v])[3 - goes[v]]
        b += len(q)
        factors[t] = left(q, basis[t]) if goes[v] else mul(basis[t], inverse(q))
        trace.append((t, cursor))
        live.insert(cursor, t)
        j = live.index(at[v])
        p = mul(state(2 * v)[3], state(2 * v + 1)[2])
        lo, hi = sorted([j, cursor])
        assert read(live[lo + 1 : hi]) == p
        crossing += len(p)
        trace.append((-at[v], j))
        live.pop(j)
        at[v] = t
        goes[v] ^= 1
        row, cursor, x, y = state()
        assert row == live and j == cursor
    trace.extend((-i, 0) for i in live)
    ins = {}
    match = {}
    prefixes = []
    live = []
    for a, (i, g) in enumerate(trace):
        prefixes.append(read(live[:g]))
        if i > 0:
            ins[i] = a
            live.insert(g, i)
        else:
            match[a] = ins[-i]
            assert live.pop(g) == -i
    assert not live
    recovered = []
    named = dict(enumerate(initial))
    for a in range(h - 1, h - 1 + 2 * len(depths), 2):
        named[a] = named[match[a + 1]]
        recovered.append(named[a].bit_length() - 1)
    assert recovered == depths
    assert len(trace) == 2 * n
    price = sum(map(len, factors.values())) + sum(
        len(left(i, j)) for i, j in pairwise(prefixes)
    )
    assert price <= 4 * b
    other = sum(map(len, factors.values())) + crossing
    assert price <= 4 * other and other <= 3 * b
    if action:
        rename = {j: i + 1 for i, j in enumerate(ins)}
        build(
            [(rename[t] if t > 0 else -rename[-t], g) for t, g in trace],
            {rename[i]: w for i, w in factors.items()},
            actual=n < 5,
        )


def main():
    rng = Random(731)
    check(1, [0, 0], rng, True, True)
    check(2, [1], rng, False, True)
    check(3, [1, 0, 0, 2, 1, 0, 2], rng, True, True)
    for d in (1, 2, 3, 4, 5, 7):
        for s in (0, 3, 4 * d + 7):
            depths = rng.choices(range(d), k=s)
            check(d, depths, rng, False)
            check(d, depths, rng, True)
    print("All flip costs, inverses and action checks passed.")


if __name__ == "__main__":
    main()
