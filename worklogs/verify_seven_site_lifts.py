"""Check right-action lifts with prescribed pins on seven-site runs."""

from itertools import permutations, product
from random import Random

from verify_all_commuting_registers import invariants
from verify_binary_runs import runq
from verify_one_conjugator_words import count
from verify_register_first_return import hom
from verify_residue_complements import cycles, inv, length, mul


def prod(*ps):
    return mul(*ps[::-1])


def chart(a, b, c, e):
    d = len(a)
    I = tuple(range(d))
    g = (I, I, I, a, b, c, e)
    x0 = (5, 4, 6, 0, 1, 3, 2)
    x = tuple(7 * inv(g[k])[g[i][j]] + k for j in I for i, k in enumerate(x0))
    p, h, o, raw, rows = runq([list(range(7 * j, 7 * j + 7)) for j in I], x)
    A = prod(inv(a), c, inv(b), a, inv(c), e, b)
    V = prod(inv(b), e)
    W = prod(inv(e), c)
    U = prod(a, inv(c), b)
    assert h == sum(len(cycles(q)) for q in (A, V, W, U)) and p == prod(inv(a), inv(e))
    return p, h, o, rows, raw


def make(t, v, l, u):
    w = prod(t, v, l, inv(v), inv(t))
    k = prod(v, w)
    y = prod(t, inv(u))
    b = prod(inv(y), k)
    e = prod(b, v)
    c = prod(e, w)
    a = prod(u, k)
    p = prod(inv(a), inv(e))
    return p, (a, b, c, e)


def reverse(a, b, c, e):
    v = prod(inv(b), e)
    w = prod(inv(e), c)
    u = prod(a, inv(c), b)
    y = prod(inv(b), c, inv(b))
    t = prod(y, u)
    A = prod(inv(a), c, inv(b), a, inv(c), e, b)
    B = prod(b, inv(A), inv(b))
    L = prod(inv(v), inv(t), w, t, v)
    h = prod(inv(v), inv(t), inv(v), t, t)
    assert prod(L, B, u) == h
    assert make(t, v, L, u)[1] == (a, b, c, e)
    return t, v, L, B, u


def summary(t, v, l, B, u):
    return [[i + 1, t[i] + 1, -v[i] - 1] for i in t] + [
        [i + 1, -q[i] - 1] for i in t for q in [l, B, u]
    ]


def lift(z, a, b, c, e):
    D = prod(a, inv(b))
    f = prod(inv(c), D)
    return [
        q
        for i in range(len(a))
        for q in (
            z[f[i]],
            inv(z[D[inv(b)[i]]]),
            inv(z[i]),
            z[i],
            z[D[i]],
            prod(inv(z[D[i]]), inv(z[b[i]])),
            z[e[i]],
        )
    ]


def valid(rows, values):
    for row in rows:
        q = (0, 1, 2)
        for j in row:
            a = values[abs(j) - 1]
            q = prod(q, a if j > 0 else inv(a))
        if q != (0, 1, 2):
            return False
    return True


def check(data, seen, words=True):
    t, v, l, B, u = reverse(*data)
    n = len(t)
    p, h, o, rows, raw = chart(*data)
    small = summary(t, v, l, B, u)
    stats = invariants(n, small)
    assert stats == invariants(h, rows)
    H = prod(l, B, u)
    if len(cycles(p)) == 1 and h == 3 * n + 1 and not stats[0]:
        assert o == 1
        q = count(t, v)
        assert len(cycles(H)) - count(l, B, u) == q - 1
        assert length(H) + 2 * (q - 1) == length(l) + length(B) + length(u)
        seen.add("multiple" if q > 1 else "connected")
    if n <= 4 and words:
        total = 0
        for z in product(permutations(range(3)), repeat=n):
            if valid(small, z):
                total += 1
                full = lift(z, *data)
                assert valid(raw, full) and tuple(full[3::7]) == z
        assert total == hom(h, rows, {})
        if total > 1:
            seen.add("nontrivial")
    return stats


def pins(t, v, select, seen):
    n = len(t)
    assert all(set(c) - set(select) for c in cycles(v))
    tail = tuple(range(n, n + len(select)))
    m = n + len(select)
    u = list(range(m))
    for i, f in zip(select, tail, strict=True):
        u[i] = f
        u[f] = i
    p, data = make(t + tail, v + tail, tuple(range(m)), tuple(u))
    j = list(range(n))
    for i in range(n):
        if v[i] in select:
            j[i] = v[i]
        else:
            k = i
            while k in select:
                k = inv(v)[k]
            j[i] = k
    R = prod(inv(v), inv(v), t, inv(v))
    assert len(cycles(p)) == len(cycles(prod(R, tuple(j))))
    e0 = prod(v + tail, p, inv(v + tail))
    E = prod(tuple(u), e0, tuple(u))
    for i in range(n):
        q = E[i]
        while q >= n:
            q = E[q]
        assert q == j[R[i]]
    H = prod(inv(v), inv(t), inv(v), t, t)
    l, B = reverse(*data)[2:4]
    assert length(B) + length(l) == length(H) + len(select)
    orig = (
        [[i + 1, t[i] + 1, -v[i] - 1] for i in t]
        + [[i + 1, -H[i] - 1] for i in t]
        + [[i + 1] for i in select]
    )
    assert check(data, seen, False) == invariants(n, orig)


def main():
    seen = set()
    rng = Random(752)
    for n in range(1, 10):
        for _ in range(20):
            data = tuple(tuple(rng.sample(range(n), n)) for _ in range(4))
            check(data, seen)
            t, v = data[:2]
            I = [i for c in cycles(v) for i in c[1:] if rng.randrange(2)]
            pins(t, v, I, seen)
    pins((1, 0, 3, 4, 2), (0, 2, 3, 1, 4), [3], seen)
    assert seen == {"nontrivial", "multiple", "connected"}
    print(
        "Verified the internal returns, noncommutative substitutions and pin operation."
    )


if __name__ == "__main__":
    main()
