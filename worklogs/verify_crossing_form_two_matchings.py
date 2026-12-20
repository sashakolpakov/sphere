"""Check the two-matching crossing form by cycle tracing and field elimination."""

from random import Random

from verify_commuting_matching_expansion import reduce_word
from verify_five_directed_returns import parts
from verify_half_turn_two_matchings import nc
from verify_order_on_run_ends import first
from verify_uniform_eight_cycle import cycles, inv, mul, perm


def solve(m, d, prime):
    """Return rank of m, and m^-1 d if nonsingular, over the specified field."""
    a = [r[:] + rhs[:] for r, rhs in zip(m, d, strict=True)]
    n = len(a)
    rank = 0
    for j in range(n):
        i = next((i for i in range(rank, n) if a[i][j] % prime), None)
        if i is None:
            continue
        a[i], a[rank] = a[rank], a[i]
        scale = pow(a[rank][j], -1, prime)
        pivot = a[rank] = [scale * t % prime for t in a[rank]]
        for i in range(n):
            if i != rank and (q := a[i][j] % prime):
                a[i] = [(x - q * y) % prime for x, y in zip(a[i], pivot, strict=True)]
        rank += 1
    return rank, [r[n:] for r in a] if rank == n else None


def rank(m, prime):
    return solve(m, [[] for _ in m], prime)[0]


def prefix(x, pair):
    a, b = pair
    values = [0] * len(x)
    for cycle in parts(x):
        total = 0
        for i in cycle:
            values[i] = total
            total += (i == a) - (i == b)
        assert total == 0
    return values


def check(quartets):
    k = len(quartets)
    n = 4 * k
    p = perm(n, list(range(n)))
    u = [(a, b) for a, b, _, _ in quartets]
    v = [(c, d) for _, _, c, d in quartets]
    links = [(a, c) for a, _, c, _ in quartets]
    z = perm(n, *links, *((b, d) for _, b, _, d in quartets))
    w = perm(n, *v)
    q = mul(z, w)
    assert q == perm(n, *((a, c, b, d) for a, b, c, d in quartets))
    actual = cycles(mul(p, q))

    def interval(start, stop):
        return [(start + i) % n for i in range((stop - start) % n)]

    def signed(start, stop, pair):
        seq = interval(start, stop)
        return (pair[0] in seq) - (pair[1] in seq)

    m = [
        [signed(b, a, t) - (i == j) for j, t in enumerate(v)]
        for i, (a, b) in enumerate(u)
    ]
    d = [
        [signed(b, a, t) + (i == j) for j, t in enumerate(links)]
        for i, (a, b) in enumerate(u)
    ]
    e = [[signed(t, c, r) for r in links] for c, t in v]
    f = [
        [signed(c, a, r) if i != j else 0 for j, r in enumerate(links)]
        for i, (a, c) in enumerate(links)
    ]

    labels = [0] * n
    for i, (a, b) in enumerate(v, 1):
        labels[a], labels[b] = i, -i
    for (a, b), row in zip(u, m, strict=True):
        rhs = [labels[i] for i in interval(b, a) if labels[i]]
        relator = reduce_word(rhs + [-labels[z[a]]])
        assert row == [relator.count(i) - relator.count(-i) for i in range(1, k + 1)]

    omega = [[0] * k + m[i] + d[i] for i in range(k)]
    omega += [[-r[i] for r in m] + [0] * k + e[i] for i in range(k)]
    omega += [[-r[i] for r in d + e] + f[i] for i in range(k)]
    basis = u + v + links
    for j, pair in enumerate(basis):
        left = prefix(p, pair)
        right = prefix(inv(q), pair)
        jump = [s - t for s, t in zip(left, right, strict=True)]
        assert [r[j] for r in omega] == [jump[s] - jump[t] for s, t in basis]
    j0 = mul(p, q)
    idx = range(0, k, 2)
    active = {x for i in idx for x in quartets[i]}
    ji = first(j0, active)
    fw = list(idx)
    source = dict(zip(fw, fw[1:] + fw[:1], strict=True))
    q1 = perm(
        n,
        *[
            (a, quartets[source[i]][3], b, quartets[source[i]][2])
            if i in source
            else (a, c, b, t)
            for i, (a, b, c, t) in enumerate(quartets)
        ],
    )
    r = mul(inv(q), q1)
    assert mul(ji, r) == first(mul(p, q1), active)
    assert cycles(mul(p, q1)) - actual == cycles(mul(ji, r)) - cycles(ji)
    faces = parts(j0)
    z0 = [
        [int(c in f0) + int(t in f0) - int(a in f0) - int(b in f0) for f0 in faces[1:]]
        for a, b, c, t in quartets
    ]
    seen = set()
    for prime in (2, 3, 101):
        assert actual == 1 + 3 * k - rank(omega, prime)
        _, solution = solve(m, d, prime)
        if solution is None:
            seen.add("singular")
            continue
        if actual == k + 1:
            assert rank(z0, prime) == k
            assert cycles(ji) - (n - len(active)) >= len(idx) + 1
        j = [
            [sum(e[h][r] * solution[h][s] for h in range(k)) for s in range(k)]
            for r in range(k)
        ]
        reduced = [[f[r][s] + j[r][s] - j[s][r] for s in range(k)] for r in range(k)]
        assert actual == k + 1 - rank(reduced, prime)
        seen.add("equal" if actual == k + 1 else "strict")
    return seen


def main():
    rng = Random(2578)
    seen = set()
    for k in (1, 2, 3, 5, 8, 12):
        for _ in range(30):
            order = rng.sample(range(4 * k), 4 * k)
            left = nc(sorted(order[: 2 * k]), rng)
            right = nc(sorted(order[2 * k :]), rng)
            rng.shuffle(right)
            data = [
                i[:: rng.choice((-1, 1))] + j[:: rng.choice((-1, 1))]
                for i, j in zip(left, right, strict=True)
            ]
            result = check(data)
            seen.update(result)
            assert check([(b, a, d, c) for a, b, c, d in data]) == result
    assert seen == {"singular", "equal", "strict"}
    print(
        "Quartet prefixes, signed exponents and both crossing rank formulas verified."
    )


if __name__ == "__main__":
    main()
