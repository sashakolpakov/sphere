"""Run uv run --offline --with regina python -B worklogs/verify_minimum_crossing_rank.py."""

from collections import Counter
from random import Random

from verify_five_directed_returns import orbits, parts, plane
from verify_interval_crossing_components import crossings, rank
from verify_modular_interval_words import free, inverse
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul, perm, transitive
from verify_universal_order_three_pin import connect, flag_matchings, regina, successor


def restrict(order, n):
    return perm(n, *[[i for i in row if i < n] for row in parts(order)])


def check_input(a, d, x):
    m = len(x) // 2
    for u, v in ((a, d), (a, x), (d, x)):
        assert transitive(u, v) and plane(u, v)
    u, v = orbits(a), orbits(d)
    rows = []
    for i, j in parts(x):
        left = (1 << u[i]) ^ (1 << u[j])
        right = ((1 << v[i]) ^ (1 << v[j])) << (2 * m)
        rows.append(left | right)
    assert rank(rows) == cycles(a) + cycles(d) - 2
    return rows


def balance(a, d, x, rng):
    n = len(x)
    old = (a, d, x)
    check_input(a, d, x)
    while len(x) // 2 + 2 > cycles(a) + cycles(d):
        rows = parts(mul(a, x), mul(d, x))
        assert len(rows) == len(x) // 2 + 3 - cycles(a) - cycles(d)
        i = rng.choice([i for row in rows for i in row if x[i] not in row])
        assert i < n
        h = len(x)

        def replace(p, pattern, fresh, i=i):
            expanded = [
                [k for j in row for k in (pattern if j == i else [j])]
                for row in parts(p)
            ]
            return perm(len(p) + 2, *expanded, fresh)

        a = replace(a, [i, h + 1], [h])
        d = replace(d, [h + 1], [h, i])
        x += (h + 1, h)
        check_input(a, d, x)
    rename = list(range(len(x)))
    for j in range(n, len(x), 2):
        i = d[j]
        assert a[j] == j and x[j] == j + 1 and i < n and d[i] == j and rename[i] == i
        rename[i], rename[j + 1] = j + 1, i
    assert tuple(restrict(w, n) for w in (a, mul(rename, d, rename), x)) == old
    return a, d, x


def trees(a, d, x, rng):
    rows = check_input(a, d, x)
    m = len(rows)
    assert cycles(a) + cycles(d) == m + 2
    # Each row is the sum of its two incidence rows. Retain a summand
    # preserving the rank at every step by linearity of the determinant.
    mask = (1 << (2 * m)) - 1
    ts = [[], []]
    edges = parts(x)
    for k in rng.sample(range(m), m):
        row = rows[k]
        t = rng.randrange(2)
        rows[k] &= -1 - mask if t else mask
        if rank(rows) < m:
            rows[k] ^= row
            t = 1 - t
        assert rank(rows) == m
        ts[t].append(edges[k])
    for p, tree in zip((a, d), ts):
        assert len(tree) == cycles(p) - 1 and transitive(p, perm(2 * m, *tree))
    return {i for pair in ts[0] for i in pair}


def integrate(order, x):
    # Formal word potentials on vertices of the expanded tree.
    n = len(x)
    m = n // 2
    adj = orbits(order)
    root = adj[0]
    vals = {root: []}
    active = [root]
    for v in active:
        for i in range(2 * m):
            if adj[i] != v:
                continue
            t = (i // 2 + 1) * (-1 if i % 2 else 1)
            dst = adj[x[i]]
            w = free(vals[v] + [t])
            if dst not in vals:
                vals[dst] = w
                active.append(dst)
            assert vals[dst] == w
    assert len(vals) == cycles(order) == m + 1
    return [vals[adj[i]] for i in range(len(order))]


def interval(order, i, j, n):
    z = order[i]
    word = []
    while z != j:
        assert z != i
        if z < n:
            word.append((z // 2 + 1) * (-1 if z % 2 else 1))
        z = order[z]
    return free(word)


def check(a, d, x, rng):
    # Name the red pairs consecutively, independently orienting each.
    m = len(x) // 2
    n = 2 * m
    names = tuple(i for row in parts(x) for i in rng.sample(row, 2))
    a, d, x = (mul(inv(names), w, names) for w in (a, d, x))
    assert x == tuple(i ^ 1 for i in range(n))
    ta = trees(a, d, x, rng)
    mark = perm(2 * n, *[(i, i + 1) for i in range(0, n, 2)])
    blue = perm(2 * n, *[(i, i + 1) for i in range(n, 2 * n, 2)])
    c = mul(mark, blue)

    def expand(u, atype):
        rows = parts(u)
        extra = []
        for i in range(0, n, 2):
            alpha, beta = n + i, n + i + 1
            row = next(row for row in rows if i in row)
            k = row.index(i)
            if (i in ta) == atype:
                row[k : k + 1] = [alpha, i]
                extra.append([beta])
            else:
                row[k : k + 1] = [alpha, i, beta]
        return perm(2 * n, *rows, *extra)

    aa, dd = expand(a, True), expand(d, False)
    p, q = mul(aa, c), mul(dd, c)
    assert cycles(p) == cycles(q) == 1
    assert all(cycles(mul(w, s)) == m + 1 for w in (p, q) for s in (mark, blue))
    assert plane(aa, dd) and transitive(aa, dd)
    assert cycles(mul(inv(p), q)) == 2 * m
    assert (restrict(mul(p, c), n), restrict(mul(q, c), n), restrict(c, n)) == (a, d, x)
    rel = mul(inv(aa), dd)
    assert restrict(rel, n) == mul(inv(a), d)
    pp, qq = integrate(mul(aa, blue), x), integrate(mul(dd, blue), x)
    equations = []
    for i in range(0, n, 2):
        j, alpha, beta = i + 1, n + i, n + i + 1
        active, other = (q, p) if i in ta else (p, q)
        assert active[j] == other[alpha] == beta and active[beta] == other[beta] == i
        assert rel[alpha] == alpha
        assert rel[i] == beta if i in ta else rel[beta] == i
        left = interval(p, alpha, beta, n)
        right = interval(q, alpha, beta, n)
        assert left == free(inverse(pp[alpha]) + pp[beta])
        assert right == free(inverse(qq[alpha]) + qq[beta])
        w = free(left + inverse(right))
        assert sum(abs(t) == i // 2 + 1 for t in w) == 1
        assert all(
            abs(t) == i // 2 + 1 or ((2 * abs(t) - 2 in ta) != (i in ta)) for t in w
        )
        equations.append(w)
    mp, mq = crossings(p), crossings(q)
    assert rank(mp) == 2 * (cycles(d) - 1)
    assert rank(mq) == 2 * (cycles(a) - 1)
    assert rank([v ^ w for v, w in zip(mp, mq)]) == 2 * m
    eliminate(equations, m)
    return m


def main():
    rng = Random(70913)
    records = Counter()
    for m in range(1, 10):
        p = tuple(range(2 * m))
        x = perm(2 * m, *zip(p[::2], p[1::2]))
        for s in sorted({0, m // 2, m}):
            a = perm(2 * m, p[2 * s :] + p[: 2 * s : 2])
            d = successor(list(p))
            h = check(*balance(a, d, x, rng), rng)
            records["synthetic"] += 1
            records["added"] += h - m
    for tri in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        n, v = tri.size(), tri.countVertices()
        original = connect(*flag_matchings(tri))
        for _ in range(3):
            a, d, x = balance(*original, rng)
            assert (cycles(a), cycles(d)) == (n + v + 1, 5 * n)
            assert check(a, d, x, rng) == 6 * n + v - 1
            records["flags"] += 1
    print("Minimum crossing rank, triples and signed equations", dict(records))


if __name__ == "__main__":
    main()
