"""Check odd layer returns, ordered words, torus matrices and central lifts."""

from collections import Counter
from fractions import Fraction
from itertools import permutations


def identity(n):
    return tuple(range(n))


def mul(*ps):
    z = ps[-1]
    for p in reversed(ps[:-1]):
        z = tuple(p[i] for i in z)
    return z


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def power(p, j):
    if j < 0:
        return power(inverse(p), -j)
    z = identity(len(p))
    for _ in range(j):
        z = mul(p, z)
    return z


def cycles(p):
    out = []
    seen = set()
    for i in range(len(p)):
        if i in seen:
            continue
        row = []
        while i not in seen:
            seen.add(i)
            row.append(i)
            i = p[i]
        out.append(tuple(row))
    return out


def words(p, offset=0):
    z = [None] * len(p)
    for row in cycles(p):
        for i in row:
            z[i] = (offset + 1 + row[0],)
    return z


def rev(w):
    return tuple(-i for i in reversed(w))


def reduce_word(w):
    out = []
    for i in w:
        if out and i == -out[-1]:
            out.pop()
        else:
            out.append(i)
    return tuple(out)


def matrix(p):
    return tuple(tuple(int(i == v) for v in p) for i in range(len(p)))


def add(*ms):
    return tuple(
        tuple(map(sum, zip(*rows, strict=True))) for rows in zip(*ms, strict=True)
    )


def sub(a, b):
    return add(a, tuple(tuple(-x for x in r) for r in b))


def product(a, b):
    return tuple(
        tuple(
            sum(x * y for x, y in zip(r, c, strict=True)) for c in zip(*b, strict=True)
        )
        for r in a
    )


def series(q, n):
    return add(*(matrix(power(q, j)) for j in range(n)))


def rank(a):
    pivots = {}
    for r in a:
        row = list(map(Fraction, r))
        for j, x in enumerate(row):
            if x == 0:
                continue
            if j not in pivots:
                pivots[j] = [v / x for v in row]
                break
            for k, y in enumerate(pivots[j]):
                row[k] -= x * y
    return len(pivots)


def induced(v, parts):
    owner = {i: j for j, row in enumerate(parts) for i in row}
    out = tuple(owner[v[row[0]]] for row in parts)
    assert all(out[j] == owner[v[i]] for j, row in enumerate(parts) for i in row)
    return out


def central(period, shift, q, b, lifts, counts):
    m = len(shift)
    t = period // 2
    assert power(b, 2) == power(q, period)
    assert mul(power(q, -t), b) == shift
    x = mul(power(shift, period), power(q, -t))
    assert mul(shift, inverse(x), shift, x) == q
    counts["torus"] += 1
    eye = matrix(identity(m))
    n = sub(series(q, t + 1), product(series(q, t), matrix(shift)))
    assert product(sub(eye, matrix(q)), n) == product(
        sub(eye, matrix(shift)), add(eye, matrix(b))
    )
    assert product(matrix(power(q, t)), n) == sub(
        series(q, period), product(series(q, t), add(eye, matrix(b)))
    )
    if rank(n) < m:
        counts["singular"] += 1
        return
    z = power(b, 2)
    keys = []
    for orbit in cycles(shift):
        assert all(q[i] in orbit for i in orbit)
        parts = [row for row in cycles(z) if row[0] in orbit]
        h = len(parts[0])
        assert all(len(part) == h for part in parts)
        if h > 1:
            counts["long fibres"] += 1
        u = induced(q, parts)
        v = induced(b, parts)
        assert len(cycles(u)) + len(cycles(v)) == len(parts) + 1
        assert mul(power(u, -t), v) == induced(shift, parts)
        for p, r, length in ((q, u, period), (b, v, 2)):
            jumps = [parts[r[i]].index(p[row[0]]) for i, row in enumerate(parts)]
            for row in cycles(r):
                assert length % len(row) == 0
                assert ((length // len(row)) * sum(jumps[i] for i in row) - 1) % h == 0
        keys.append(u)
    key = period, shift, z, tuple(keys)
    assert lifts.setdefault(key, q) == q


def layer_check(period, shift, a, lifts, counts):
    m = len(shift)
    t = period // 2
    slots = [(-1 + (j + 1) * (t + 1)) % period for j in range(period)]
    row_maps = [a]
    for _ in range(1, period):
        row_maps.append(mul(inverse(shift), inverse(row_maps[-1]), shift))
    size = m * period
    c = tuple((j + 1) % size for j in range(size))
    sigma = tuple(shift[j // period] * period + j % period for j in range(size))
    r = [None] * size
    for j, slot in enumerate(slots):
        for i in range(m):
            r[i * period + slot] = row_maps[j][i] * period + slots[(j + 1) % period]
    f = mul(inverse(c), sigma, r, inverse(sigma))
    delta = mul(f, r)
    tau = mul(f, sigma)
    row_order = tuple((i + 1) % m for i in range(m))
    w = mul(inverse(row_order), shift, a, inverse(shift), row_maps[-1])
    assert all(delta[i] == i for i in range(size) if i % period != period - 1)
    assert all(
        delta[i * period + period - 1] == w[i] * period + period - 1 for i in range(m)
    )
    ell = mul(*reversed(row_maps[:-1]), row_maps[-1])
    assert len(cycles(f)) == len(cycles(mul(w, inverse(ell))))
    assert (
        len(cycles(delta)) + len(cycles(r))
        == len(cycles(w)) + len(cycles(ell)) + (period - 1) * m
    )

    x = mul(shift, a)
    y = mul(shift, inverse(a))
    q = mul(y, x)
    h = [mul(x, power(q, j // 2)) if j % 2 else power(q, j // 2) for j in range(period)]
    ret = mul(power(shift, -period), x, power(q, t))
    e = words(w, m)
    common = words(ret)
    coords = [power(shift, -j) for j in range(period)]
    labels = {}
    for u in range(m):
        i = u * period + slots[0]
        for j, slot in enumerate(slots):
            assert i == coords[j][h[j][u]] * period + slot
            labels[i] = common[u]
            i = r[i]
        assert i == ret[u] * period + slots[0]

    # Use raw tau on signed words, allowing a formal discrepancy on
    # the final layer. Compare against the coordinate recurrence.
    raw = {i * period + period - 1: e[i] for i in range(m)}
    ds = []
    for j, slot in enumerate(slots):
        nxt = {}
        row = []
        for v in range(m):
            i = coords[j][v] * period + slot
            nxt[i] = reduce_word(labels[i] + rev(raw[tau[i]]))
            if j == 0:
                old = e[inverse(row_order)[shift[a[v]]]]
            else:
                old = ds[-1][(inverse(a) if j % 2 else a)[v]]
            row.append(reduce_word(common[inverse(h[j])[v]] + rev(old)))
            assert row[-1] == nxt[i]
        raw = nxt
        ds.append(row)
    b = mul(power(q, t), shift)
    assert (ret == identity(m)) == (x == mul(power(shift, period), power(q, -t)))
    counts["layer systems"] += 1
    if ret != identity(m):
        counts["long returns"] += 1
        return
    assert mul(b, b) == power(q, period)
    # Specialize e to zero and compute the signed exponent table
    # from raw lifted words before comparing the closed formula.
    tab = tuple(
        tuple(Counter(row)[i] - Counter(row)[-i] for row in ds[-1])
        for i in range(1, m + 1)
    )
    n = sub(series(q, t + 1), product(series(q, t), matrix(shift)))
    assert product(matrix(power(q, t)), tab) == n
    central(period, shift, q, b, lifts, counts)


def main():
    counts = Counter()
    lifts = {}
    for p in (3, 5, 7, 9):
        for m in range(1, 6):
            for k in range(m):
                shift = tuple((i + k) % m for i in range(m))
                for a in permutations(range(m)):
                    layer_check(p, shift, a, lifts, counts)
        # Prescribed P need not be full for the matrix theorem.
        for m in range(1, 5):
            for q in permutations(range(m)):
                for b in permutations(range(m)):
                    if power(q, p) == mul(b, b):
                        shift = mul(power(q, -(p // 2)), b)
                        central(p, shift, q, b, lifts, counts)
        # A central lift with nontrivial q, b and Z. The quotient
        # tree has a p-cycle on one side and a further leaf.
        h = 11
        size = (p + 1) * h
        q, b = [], []
        for i in range(p + 1):
            for j in range(h):
                qi = (i + 1) % p if i < p else p
                bi = i if i < p - 1 else 2 * p - 1 - i
                qj = int(i == p - 1) if i < p else pow(p, -1, h)
                bj = pow(2, -1, h) if i < p - 1 else int(i == p)
                q.append(h * qi + (j + qj) % h)
                b.append(h * bi + (j + bj) % h)
        assert len(q) == size
        shift = mul(power(q, -(p // 2)), b)
        assert len(cycles(shift)) == 1
        central(p, shift, tuple(q), tuple(b), lifts, counts)
    assert counts["singular"] and counts["long fibres"] and counts["long returns"]
    print(dict(counts))


if __name__ == "__main__":
    main()
