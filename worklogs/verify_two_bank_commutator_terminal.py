"""Verify the two-bank terminals, their exposed matching and three-way suppression."""

from random import Random

from verify_masked_successor_inverse import count, inverse, mul, orbit_count


def terminal(l):
    m, b = 4 * l, 4 * l + 11
    n = m + b
    a = lambda i: i % m
    big = lambda i: m + i % b
    r = tuple(a(x + 1) for x in range(m)) + tuple(big(x + 1) for x in range(b))
    j = [a(-x) for x in range(m)] + [big(-x) for x in range(b)]
    j[0], j[m] = m, 0
    u = mul(r, j)
    q = mul(j, r, r, j, inverse(r), inverse(r))
    assert orbit_count(u, j) == orbit_count(u, q) == 1
    assert count(j) + count(u) == n and 2 * count(u) + count(q) == n + 2
    assert count(q) == 3
    long = [a(-4 * k) for k in range(l)] + [big(-4 * k) for k in range(2 * l + 6)]
    long += [a(-2 - 4 * k) for k in range(l)] + [
        big(-2 - 4 * k) for k in range(2 * l + 5)
    ]
    length = len(long)
    assert all(q[x] == long[(i + 1) % length] for i, x in enumerate(long))
    assert all(j[x] == long[(l - i) % length] for i, x in enumerate(long))
    exposed = tuple(a(1 - 4 * i) for i in range(l))
    partner = tuple(j[x] for x in exposed)
    assert all(q[x] == exposed[(i + 1) % l] for i, x in enumerate(exposed))
    assert all(q[x] == partner[(i - 1) % l] for i, x in enumerate(partner))

    weights = [int(x == 0) - int(x == m) for x in range(n)]
    prev = tuple(inverse(r))
    total = 0
    for x in exposed:
        pos = x
        for op in ("back", "back", "j", "r", "r", "j"):
            if op == "back":
                pos = prev[pos]
                total -= weights[pos]
            else:
                total += weights[pos]
                pos = j[pos] if op == "j" else r[pos]
        assert pos == q[x]
    assert total == -1

    v = list(range(n))
    for i, x in enumerate(long):
        v[x] = j[long[(i + 2 * l + 4) % length]]
        assert v[x] == long[(-l - 4 - i) % length]
    one = [0, big(m + 7), big(3)] + [big(m + 10 - 4 * k) for k in range(l + 3)]
    one += [big(m + 9), big(5), big(1)] + [big(m + 8 - 4 * k) for k in range(l + 3)]
    one += [big(7), a(3), a(m - 2), big(m + 5), a(1)]
    paths = [one]
    paths += [
        [
            a(2 * k),
            big(2 * k + 7),
            a(2 * k + 3),
            a(m - 2 * k - 2),
            big(m + 5 - 2 * k),
            a(m + 1 - 2 * k),
        ]
        for k in range(1, l)
    ]
    uv = mul(u, v)
    assert sorted(x for row in paths for x in row) == list(range(n))
    for row in paths:
        assert all(uv[x] == row[(i + 1) % len(row)] for i, x in enumerate(row))
        odd = [x for x in row if x < m and x % 2]
        assert len(odd) == 2 and (sum(odd) - 4) % m == 0
    assert orbit_count(u, v) == l and count(u) + count(v) == n + l
    return u, v, exposed, partner


def join(l, data, phases, rng):
    u, v, aa, bb = data
    k = len(u)
    u0 = tuple(rng.sample(range(2 * l), 2 * l))
    full_u = list(u0)
    full_v = list(range(2 * l))
    a = [tuple(range(l))]
    b = [tuple(range(l, 2 * l))]
    for g in range(2):
        start = 2 * l + g * k
        full_u.extend(start + x for x in u)
        full_v.extend(start + x for x in v)
        # Reversing the bank selection also reverses its Q-order in old coordinates.
        if rng.randrange(2):
            e, f = aa, bb
        else:
            e, f = tuple(bb[-i] for i in range(l)), tuple(aa[-i] for i in range(l))
        a.append(tuple(start + x for x in e))
        b.append(tuple(start + x for x in f))
    for g, phase in enumerate(phases):
        h = (g + 1) % 3
        for i, x in enumerate(a[g]):
            y = b[h][(i + phase) % l]
            full_v[x], full_v[y] = y, x
    short = list(range(2 * l))
    for i in range(l):
        x, y = a[0][i], b[0][(i - 1) % l]
        short[x], short[y] = y, x
    assert orbit_count(full_u, full_v) == orbit_count(u0, short)
    assert (
        count(full_u) + count(full_v) - len(full_u) == count(u0) + count(short) - 2 * l
    )


def main():
    rng = Random(918447)
    cases = 0
    for l in range(1, 81):
        data = terminal(l)
        phases = (
            [(i, j) for i in range(l) for j in range(l)]
            if l <= 7
            else [(rng.randrange(l), rng.randrange(l)) for _ in range(6)]
        )
        for i, j in phases:
            join(l, data, (i, j, 1 - i - j), rng)
            cases += 1
    print(f"Verified full terminal returns for 80 lengths and {cases} phased joins.")


if __name__ == "__main__":
    main()
