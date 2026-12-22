"""Check the general six-row word, using free letters on its lifted arrows."""

from dataclasses import dataclass
from itertools import permutations, product
from random import Random

from verify_cubic_involution_tree import defect
from verify_residue_complements import clock, cycles, from_cycles, inv, length, mul
from verify_six_equation_lift import encode
from verify_three_letter_square_root import c, orbits


def red(w):
    out = []
    for x in w:
        if out and x == -out[-1]:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def iw(w):
    return tuple(-x for x in reversed(w))


def canonical(w):
    w = red(w)
    while w and w[0] == -w[-1]:
        w = w[1:-1]
    return min((v[j:] + v[:j] for v in (w, iw(w)) for j in range(len(w))), default=())


@dataclass(frozen=True)
class Lift:
    p: tuple
    labels: tuple

    def __mul__(self, other):
        return Lift(
            mul(self.p, other.p),
            tuple(
                red(w + self.labels[j])
                for j, w in zip(other.p, other.labels, strict=True)
            ),
        )

    def __invert__(self):
        v = inv(self.p)
        return Lift(v, tuple(iw(self.labels[i]) for i in v))

    def arriving(self):
        return tuple(self.labels[i] for i in inv(self.p))


def bare(p):
    return Lift(p, ((),) * len(p))


def gauges(u, v, w, x, y, t):
    return ~v * y * u, ~v * t * u, ~w * x, ~t * x * u, ~u * y * t, ~u * w * v * t


def parameters(q1, q, ell, e, f, h):
    return ~q * q1, f * e, ~e * q, f * ell * ~f, h * ~f


def compressed(r, coeff):
    Q, G, D, L, N = parameters(*coeff)
    right = G * D * Q * ~r * Q * ~r * ~r * L * r * r * ~Q * ~G * r * N * r * Q
    left = r * r
    assert left.p == right.p
    return [red(x + iw(y)) for x, y in zip(left.labels, right.labels, strict=True)]


def check_minimal(entries):
    fixed = [a.p for a in entries]
    m = len(fixed[0])
    assert mul(*fixed) == tuple(range(m))
    parts = orbits(*fixed)
    assert sum(map(length, fixed)) == 2 * (m - len(parts))
    return len(parts)


def charts(a, b, k, coeff):
    q1, q, ell, e, f, h = coeff
    m = len(q.p)
    t = bare(clock(m))
    A = (q, ~q1 * q, ell, t * ~ell * q1)
    B = (e, f * e, ~f * h, t * ~h)
    x, y = [sum(length(s.p) for s in row) for row in (A, B)]
    assert c(mul(a, k)) == 4 * m - x
    assert c(mul(b, k)) == 4 * m - y
    assert len(orbits(a, k)) == len(orbits(b, k)) == 1
    if x != m - 1 or y != m - 1:
        return None
    Q, G, D, L, N = parameters(*coeff)
    z = ~L * G * D * Q * N
    u, v = f * ~h * t * ~f, f * ~t * ~q1 * ell * ~f
    assert u * v == ~z
    assert check_minimal((~L, G, ~e, q, Q, N, u, v)) == 1
    check_minimal((~L, G, ~e, q, Q, N, ~z))
    n = check_minimal((~L, G, D, Q, N, ~z))
    recover((Q.p, G.p, D.p, L.p, N.p))
    return n


def check(data):
    m = len(data[0])
    one = tuple(range(m))
    a, b, _ = encode(one, one, one, one)
    rowtypes = [(0, 4), (1, 9), (2, 10), (3, 11), (5, 8), (6, 7)]
    pairs = [
        (12 * i + j, 12 * p[i] + h)
        for (j, h), p in zip(rowtypes, data, strict=True)
        for i in one
    ]
    k = from_cycles(pairs)
    coeff = gauges(*map(bare, data))
    parts = charts(a, b, k, coeff)
    q1, q, ell, e, f, h = coeff
    Q = ~q * q1
    r = Lift(mul(f.p, inv(data[-1]), data[0]), tuple((i + 1,) for i in one))
    residual = compressed(r, coeff)
    u = ~f * r * r * ~Q
    t = u * ~r * f
    v, x, y = t * u * ~q, t * e * ~u, u * f * ~t
    w = x * ~ell
    assert tuple(s.p for s in (u, v, w, x, y, t)) == tuple(data)
    assert v * q * ~u == t and w * ell == x and v * q1 * ~u == y
    assert f * ~t * u == r
    lhs, rhs = w * v * t, u * h
    assert lhs.p == rhs.p
    assert (lhs == rhs) == (not any(residual))

    # Read the original six families on the recovered symbolic letters.
    xs, ys, ws = [s.arriving() for s in (u, v, w)]
    zs, bs, cs = [tuple(iw(x) for x in s.arriving()) for s in (t, v * t, u)]
    vals = []
    for i in one:
        left = [()] * 4 + [xs[i]] * 3 + [ys[i]] * 3 + [ws[i]] * 2
        z, bb, cc = zs[i], bs[i], cs[i]
        right = [(), z, bb, cc, cc, z, (), z, cc, bb, cc, z]
        vals.extend(red(l + r0) for l, r0 in zip(left, right, strict=True))
    direct = []
    for i, j in pairs:
        w = red(vals[i] + iw(vals[j]))
        if i % 12 == 2:
            direct.append(w)
        else:
            assert not w
    assert sorted(map(canonical, direct)) == sorted(map(canonical, residual))

    def ids(p):
        return {i: j for j, row in enumerate(cycles(p)) for i in row}

    la, lb = ids(a), ids(b)
    old = []
    for i, j in pairs:
        old.append(
            [la[t] - 1 for t in (i, j) if la[t]]
            + [3 * m + lb[t] - 1 for t in (i, j) if lb[t]]
        )
    d = defect(m, [[abs(x) - 1 for x in w] for w in residual])
    assert d == defect(6 * m, old)
    if parts and not d:
        pp = [u.p for u in parameters(*coeff)]
        assert len(orbits(*pp, r.p)) == parts
    return parts


def test_nc(m, rng):
    """Independently split two shortest words for tau, without requiring a solution."""
    x = tuple(range(m))

    def split():
        p = list(x)
        entries = []
        for i in rng.sample(range(m - 1), m - 1):
            # Build arbitrary shortest factors; restore tau by one naming change.
            a, b = sorted((i, i + 1))
            p[a], p[b] = p[b], p[a]
            entries.append(tuple(p))
        names = inv(cycles(tuple(p))[0])
        cuts = [x] + [mul(names, t, inv(names)) for t in entries]
        assert cuts[-1] == clock(m)
        i, j, k = sorted(rng.choices(x, k=3))
        s = [x, cuts[i], cuts[j], cuts[k], cuts[-1]]
        return [bare(mul(inv(s[t]), s[t + 1])) for t in range(4)]

    iq, i2, ell, _ = split()
    q, q1 = ~i2, ~i2 * ~iq
    g, ie, fh, _ = split()
    e, f = ~ie, g * ie
    h = f * fh
    Q, G, D, L, N = parameters(q1, q, ell, e, f, h)
    z = ~L * G * D * Q * N
    n = check_minimal((~L, G, D, Q, N, ~z))
    recover((Q.p, G.p, D.p, L.p, N.p))
    return n


def conditions(data):
    Q, G, D, L, N = data
    F0 = mul(inv(Q), inv(D), inv(G), L, G)
    H0 = mul(N, G)
    return length(H0) == length(N) + length(G) and len(orbits(F0, H0, D)) == len(
        orbits(*data)
    )


def word(p):
    return [(r[0], j) for r in cycles(p) for j in reversed(r[1:])]


def join(p, d, parts, n):
    p = list(p)
    labels = {i: j for j, row in enumerate(parts) for i in row}
    for i, j in word(d):
        if n == 0:
            break
        a, b = labels[i], labels[j]
        if a == b:
            continue
        labels = {k: a if v == b else v for k, v in labels.items()}
        p[i], p[j] = p[j], p[i]
        n -= 1
    assert n == 0
    return tuple(p)


def recover(data):
    assert conditions(data)
    Q, G, D, L, N = data
    m = len(Q)
    F0 = mul(inv(Q), inv(D), inv(G), L, G)
    H0 = mul(N, G)
    n = length(Q) + length(D) + length(L) - length(F0)
    assert n >= 0 and n % 2 == 0
    x = join(tuple(range(m)), D, orbits(F0, H0), n // 2)
    y = mul(inv(x), D)
    assert length(x) + length(y) == length(D)
    f, h, q1 = mul(G, x), mul(H0, x), mul(y, Q)
    ell = mul(inv(f), L, f)
    F = mul(inv(q1), ell)
    assert F == mul(F0, x)
    parts = orbits(F, h)
    assert len(parts) == len(orbits(*data))
    t = join(F, mul(inv(F), h), cycles(F), c(F) - len(parts))
    for i, _ in enumerate(parts[1:], 1):
        s = list(t)
        a, b = parts[0][0], parts[i][0]
        s[a], s[b] = s[b], s[a]
        t = tuple(s)
    assert c(t) == 1
    assert length(y) + length(Q) + length(ell) + length(mul(t, inv(F))) == m - 1
    assert length(x) + length(G) + length(N) + length(mul(t, inv(h))) == m - 1
    assert (
        tuple(p.p for p in parameters(*map(bare, (q1, y, ell, inv(x), f, h)))) == data
    )


def small_cases():
    m = 3
    perms = list(permutations(range(m)))
    clocks = [s for s in perms if c(s) == 1]
    admissible, minimal = 0, 0
    for Q, G, D, L, N in product(perms, repeat=5):
        data = (Q, G, D, L, N)
        z = mul(inv(L), G, D, Q, N)
        if sum(length(p) for p in (*data, z)) != 2 * (m - len(orbits(*data))):
            continue
        minimal += 1
        ok = False
        for e in perms:
            q = mul(e, D)
            q1 = mul(q, Q)
            f = mul(G, inv(e))
            h = mul(N, f)
            ell = mul(inv(f), L, f)
            for t in clocks:
                a = length(q) + length(Q) + length(ell) + length(mul(t, inv(ell), q1))
                b = length(e) + length(G) + length(N) + length(mul(t, inv(h)))
                ok |= a == b == m - 1
        assert ok == conditions(data)
        if ok:
            admissible += 1
            recover(data)
    print(
        "All", minimal, "minimal tuples of degree 3 checked,", admissible, "admissible."
    )


def main():
    small_cases()
    rng = Random(943)
    degrees = set()
    for data in product(permutations(range(2)), repeat=6):
        degrees.add(check(data))
    for m in range(1, 18):
        for _ in range(7):
            check([tuple(rng.sample(range(m), m)) for _ in range(6)])
            degrees.add(test_nc(m, rng))
        a = tuple(range(m))
        t = clock(m)
        assert check((mul(t, t), mul(t, t, t), inv(mul(t, t)), inv(t), t, t)) == 1
        # Merging the two middle factors can split the coefficient orbits.
        p = inv(t)
        assert check((p, a, a, a, a, a)) == m
    print(
        "Free reductions, inverse matching, cycle counts and binary nullities passed."
    )
    print("Minimal identities checked at orbit counts", sorted(degrees - {None}))


if __name__ == "__main__":
    main()
