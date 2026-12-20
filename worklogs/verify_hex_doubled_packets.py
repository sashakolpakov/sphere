"""Free-word substitution and binary checks for doubled signed packets."""

from random import Random

from verify_hex_signed_paths import images, inv, mul, rank, rows, signed_path


def cycles(p):
    seen = set()
    for i in range(len(p)):
        if i not in seen:
            w = []
            while i not in seen:
                seen.add(i)
                w.append(i)
                i = p[i]
            yield tuple(w)


def matching(n, rng):
    d = rng.sample(range(n), n)
    p = list(range(n))
    for i, j in zip(d[::2], d[1::2], strict=True):
        p[i] = j
        p[j] = i
    return tuple(p)


def normalize(word):
    w = []
    for t in word:
        if w and w[-1] == -t:
            w.pop()
        else:
            w.append(t)
    while w and w[0] == -w[-1]:
        w = w[1:-1]
    if not w:
        return ()
    return min(
        tuple(v[i:] + v[:i])
        for v in (w, [-j for j in reversed(w)])
        for i in range(len(w))
    )


def doubled(mu, nu):
    n = len(mu)
    return [
        (min(4 * i + h, 4 * g[i] + 2 + h), max(4 * i + h, 4 * g[i] + 2 + h), 1)
        for h, g in enumerate((mu, nu))
        for i in range(n)
    ]


def check(mu, nu):
    n = len(mu)
    r = tuple((i + 1) % n for i in range(n))
    chords = doubled(mu, nu)
    (p, f, w), (q, g, v) = signed_path(chords, 2 * n)
    z = [0] * len(p)
    old = [
        list(rows(mul(p, f), g, w, z)),
        list(rows(mul(q, g), f, v, z)),
        list(rows(p, q, w, v)),
    ]
    slots = {}
    for t, (a, b, _) in enumerate(chords, 1):
        slots[t] = (-(a // 4 + 1), b // 4 + 1)
        slots[-t] = (-(b // 4 + 1), a // 4 + 1)
    for i, h in enumerate((mu, nu, mul(nu, mu))):
        actual = {normalize(y for t in word for y in slots[t]) for word in old[i]}
        expect = {
            normalize(y for t in cycle for y in (-(t + 1), h[t] + 1))
            for cycle in cycles(mul(r, h))
            if 0 not in cycle
        }
        assert actual - {()} == expect - {()}
    for i, h in enumerate((mu, nu)):
        before = {normalize(word) for word in old[i]}
        for a, b in enumerate(h):
            if a < b:
                assert normalize([i * n + a + 1, -i * n - b - 1]) in before
    M, D = images(chords, 2 * n)
    c = [s >> n for s in M[:n]]
    for j in range(n):

        def prefix(t, j=j):
            return (j < t) ^ (nu[j] < t)

        assert all(
            (row >> j) & 1 == prefix(i) ^ prefix(mu[i]) ^ (mu[i] == j)
            for i, row in enumerate(c)
        )
    x = cycle_space(mu, r)
    y = [sum(((u >> mu[i]) & 1) << i for i in range(n)) for u in cycle_space(nu, r)]
    z = cycle_space(mul(nu, mu), r)
    assert rank(M) + rank(D) - rank(M + D) == len(x + y + z) - rank(x + y + z)
    return M, D, c


def quartet(order):
    n = len(order)
    k = n // 4
    where = inv(order)
    mu, nu, third = [tuple(where[i ^ j] for i in order) for j in (1, 2, 3)]
    M, D, c = check(mu, nu)
    K = [0] * k
    prev = 0
    for i in order:
        K[i // 4] ^= prev
        prev ^= 1 << (i // 4)
    assert rank(c) == n - k + rank([x ^ (1 << i) for i, x in enumerate(K)])
    total = 0
    for g in (mu, nu, third):
        h = [(i, j) for i, j in enumerate(g) if i < j]
        N = [
            sum(1 << i for i, (a, b) in enumerate(h) if x < a < y < b or a < x < b < y)
            for x, y in h
        ]
        total += rank(N)
        agg = [0] * k
        for (i, _), val in zip(h, N, strict=True):
            for t, (u, _) in enumerate(h):
                if (val >> t) & 1:
                    agg[order[i] // 4] ^= 1 << (order[u] // 4)
        assert agg == K
    assert (total == 2 * k + rank(K)) == (rank(M) + rank(D) == rank(M + D))

    return total == 2 * k + rank(K)


def cycle_space(g, r):
    pivots = {}
    basis = []
    for row in list(cycles(g)) + list(cycles(mul(r, g))):
        x = sum(1 << i for i in row)
        while x and (v := x.bit_length()) in pivots:
            x ^= pivots[v]
        if x:
            pivots[x.bit_length()] = x
    n = len(r)
    for j in range(n):
        if j + 1 not in pivots:
            x = 1 << j
            for v, y in sorted(pivots.items()):
                if (y & x).bit_count() % 2:
                    x |= 1 << (v - 1)
            basis.append(x)
    assert len(basis) == n + 1 - len(list(cycles(g))) - len(list(cycles(mul(r, g))))
    return basis


def count_components(*perms):
    unseen = set(range(len(perms[0])))
    c = 0
    while unseen:
        c += 1
        todo = [unseen.pop()]
        while todo:
            i = todo.pop()
            for p in perms:
                if p[i] in unseen:
                    unseen.remove(p[i])
                    todo.append(p[i])
    return c


def adjacent_order(k, rng):
    triples = []
    doubles = []
    for j in range(k):
        a, b, p, q = rng.sample(range(4 * j, 4 * j + 4), 4)
        doubles.append((a, b, p, q))
        triples.extend([(a, b), (p,), (q,)])
    rng.shuffle(triples)
    order = [t for group in triples for t in group]
    cut = rng.randrange(len(order))
    return order[cut:] + order[:cut], doubles


def adjacent_check(order, doubles):
    n = len(order)
    k = n // 4
    r = tuple((i + 1) % n for i in range(n))
    where = inv(order)
    drop = {b for a, b, p, q in doubles}
    reduced = [i for i in order if i not in drop]
    idx = {i: j for j, i in enumerate(reduced)}
    size = len(reduced)
    P = tuple((i + 1) % size for i in range(size))
    base = list(range(size))
    for a, b, p, q in doubles:
        assert order[r[where[a]]] == b
        base[idx[p]], base[idx[q]] = idx[q], idx[p]
    A = mul(P, base)
    ca = len(list(cycles(A)))
    K = [0] * k
    prev = 0
    for i in order:
        K[i // 4] ^= prev
        prev ^= 1 << (i // 4)
    assert rank(K) == k + 1 - ca
    Ts = []
    orbit_sum = def_sum = 0
    for color in (1, 2, 3):
        g = tuple(where[i ^ color] for i in order)
        T = list(range(size))
        local = 0
        for a, b, p, q in doubles:
            if a ^ color == b:
                local += 1
            else:
                u = idx[q if a ^ color == p else p]
                T[idx[a]], T[u] = u, idx[a]
        Ts.append(T)
        AT = mul(A, T)
        rg = mul(r, g)
        for i in reduced:
            j = rg[where[i]]
            while order[j] in drop:
                j = rg[j]
            assert AT[idx[i]] == idx[order[j]]
        ct = len(list(cycles(AT)))
        assert ct + local == len(list(cycles(rg)))
        orbit = count_components(A, T)
        defect = k - local + 2 * orbit - ca - ct
        assert defect >= 0 and defect % 2 == 0
        orbit_sum += orbit
        def_sum += defect // 2
    assert count_components(A, *Ts) == 1
    assert orbit_sum <= 2 * ca + 1
    assert (orbit_sum == 2 * ca + 1 and def_sum == 0) == quartet(order)

    # Recover using only A and the partial matchings.
    arms = [[i for i in range(3) if Ts[i][j] != j] for j in range(size)]
    recovered_pairs = set()
    origin = list(range(size))
    for j, active in enumerate(arms):
        if len(active) == 2:
            u, v = (Ts[t][j] for t in active)
            assert len(arms[u]) == len(arms[v]) == 1
            origin[u], origin[v] = v, u
            a = reduced[j]
            b = order[r[where[a]]]
            assert b == a ^ (6 - sum(i + 1 for i in active))
            assert a ^ (active[0] + 1) == reduced[v]
            assert a ^ (active[1] + 1) == reduced[u]
            recovered_pairs.add((a, b))
        else:
            assert len(active) == 1
    assert mul(A, origin) == P
    assert recovered_pairs == {(a, b) for a, b, p, q in doubles}


def main():
    rng = Random(1157)
    for n in range(4, 41, 4):
        for _ in range(20):
            check(matching(n, rng), matching(n, rng))
            quartet(rng.sample(range(n), n))
            adjacent_check(*adjacent_order(n // 4, rng))
    print(
        "Packet words, cycle spaces, quartet ranks, cross kernels and adjacent pairs verified."
    )


if __name__ == "__main__":
    main()
