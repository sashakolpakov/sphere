"""Independent cycle, group and integral checks of the odd positive windows."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from random import Random

from verify_three_letter_square_root import c, inv, mul, orbits, rank2

GROUP = tuple(permutations(range(3)))
IDENTITY = GROUP[0]


def setup(D, J, stats):
    d = len(D)
    R = mul(J, J)
    S = mul(J, D)
    L = mul(inv(D), J)
    M = mul(D, J)
    H = mul(D, D)
    cycles = orbits(J)
    which = tuple(next(j for j, r in enumerate(cycles) if i in r) for i in range(d))
    k = tuple((len(cycles[j]) + 1) // 2 for j in which)
    assert all(len(cycles[j]) == 2 * k[i] - 1 >= 3 for i, j in enumerate(which))
    n = sum(2 * t + 1 for t in k)
    sites = {}
    words = []

    def site(tag, i, j=None):
        a = (tag, i, j)
        assert a not in sites
        sites[a] = len(sites)
        return sites[a]

    def run(i, r):
        a = []
        for _ in range(r):
            a.append(i)
            i = R[i]
        return tuple(a)

    A = [run(i, k[i]) for i in range(d)]
    B = [run(S[i], k[D[i]] - 1) for i in range(d)]
    for i in range(d):
        words.append([site("A", s, j) for j, s in enumerate(A[i])] + [site("U", i)])
        words.append([site("B", s, j) for j, s in enumerate(B[i])] + [site("V", i)])
    assert len(sites) == n

    q = list(range(n))
    p = q[:]

    def rotate(a, h):
        for u, v in zip(h, h[1:] + h[:1]):
            a[u] = v

    def at(tag, i):
        j = {"A": k[i] - 1, "B": k[i] - 2, "U": None, "V": None, "a": 0}[tag]
        return sites[tag.upper(), i, j]

    for w in words:
        rotate(q, w)
    for i in range(d):
        rotate(p, [at("U", i), at("V", i)])
        rotate(
            p,
            [
                sites[t, i, j]
                for j in range(k[i])
                for t in "AB"
                if t == "A" or j < k[i] - 1
            ],
        )
    assert c(p) == c(q) == 2 * d
    assert len(orbits(p, q)) == len(orbits(J, D))
    ret = mul(p, inv(q), inv(p), q)
    expected = list(range(n))
    for a, b, f in [
        ("A", "A", mul(inv(R), D, J)),
        ("V", "V", S),
        ("U", "B", inv(R)),
        ("B", "a", mul(inv(J), inv(D), R)),
        ("a", "U", L),
    ]:
        for i in range(d):
            expected[at(a, i)] = at(b, f[i])
    assert tuple(expected) == ret
    assert c(ret) == n - 5 * d + c(L) + c(M) + c(H)
    letters = {s: i for (tag, i, _j), s in sites.items() if tag in "AB"}
    for i in range(d):
        assert letters[q[at("U", i)]] == i
        assert letters[q[q[at("U", i)]]] == R[i]
        assert letters[q[at("V", i)]] == S[i]

    rows = [tuple(j + 1 for j in a) + tuple(-1 - j for j in b) for a, b in zip(A, B)]
    null = rank2(d, rows)
    assert len(orbits(L, M)) <= len(orbits(D, J)) + null
    if len(orbits(D, J)) == 1 and not null:
        assert len(orbits(L, M)) == 1
        if c(H) + c(L) + c(M) == d + 2:
            stats["plane and binary full"] += 1
    if not null:
        check_inverse(D, J, which, k, cycles, stats)
    stats["tables"] += 1
    return A, B, cycles


def check_inverse(D, J, which, k, cycles, stats):
    d = len(D)
    r = len(cycles)
    n = d + r
    a = [[0] * (n + r) for _ in range(n)]
    for i, t in enumerate(which):
        a[i][i] += 1
        a[D[i]][i] += 1
        a[i][d + t] = -1
        a[d + t][i] = -1
        a[d + t][d + t] = k[i]
        a[d + t][n + t] = 1
    a = [list(map(Fraction, row)) for row in a]
    det = Fraction(1)
    for j in range(n):
        i = next(i for i in range(j, n) if a[i][j])
        if i != j:
            a[i], a[j] = a[j], a[i]
            det = -det
        t = a[j][j]
        det *= t
        a[j] = [x / t for x in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                a[i] = [x - a[i][j] * y for x, y in zip(a[i], a[j])]
    assert det % 2
    if abs(det) != 1:
        return
    stats["unimodular"] += 1
    W = [[a[d + i][n + j] - int(i == j) for j in range(r)] for i in range(r)]
    assert all(sum(row) == 1 and set(row) <= {0, 1} for row in W)
    P = tuple(row.index(1) for row in W)
    assert sorted(P) == list(range(r))
    assert c(P) == c(D)

    def even(u):
        return sum(len(h) % 2 == 0 for h in orbits(u))

    assert even(P) == even(D)
    even_vectors = []
    all_vectors = []
    for block in orbits(D):
        v = [
            sum((-1) ** j for j, i in enumerate(block) if which[i] == t)
            for t in range(r)
        ]
        assert all((v[i] - v[P[i]]) % 2 == 0 for i in range(r))
        all_vectors.append([1 + which[i] for i in block])
        if len(block) % 2 == 0:
            assert all(v[i] == -v[P[i]] for i in range(r))
            even_vectors.append(v)
    assert rank2(r, all_vectors) == r - c(D)
    if even_vectors:
        stats["paired H cycles"] += 1


def check_groups(D, J, data, rng, stats, witness=None):
    d = len(D)
    A, B, cycles = data
    di = inv(D)

    def row(x, word):
        return mul(*(x[i] for i in word))

    def positive(x):
        return all(row(x, a) == row(x, b) for a, b in zip(A, B))

    def to_z(x):
        return tuple(row(x, a) for a in A)

    def to_x(z):
        return tuple(mul(inv(z[di[i]]), z[J[i]]) for i in range(d))

    def reduced(z):
        u = [mul(z[i], z[di[i]]) for i in range(d)]
        if any(mul(u[i], z[i]) != mul(z[i], u[J[i]]) for i in range(d)):
            return False
        return all(row(z, h) == mul(*([u[h[0]]] * ((len(h) + 1) // 2))) for h in cycles)

    if d == 3:
        labels = product(GROUP, repeat=d)
    else:
        labels = [(IDENTITY,) * d] + [tuple(rng.choices(GROUP, k=d)) for _ in range(20)]
    if witness:
        assert reduced(witness)
        labels.append(to_x(witness))
    for w in labels:
        stats["label tests"] += 1
        if positive(w):
            z = to_z(w)
            assert reduced(z) and to_x(z) == w
            if any(mul(i, j) != mul(j, i) for i, j in product(w, repeat=2)):
                stats["noncommuting"] += 1
        if reduced(w):
            x = to_x(w)
            assert positive(x) and to_z(x) == w


def make_J(parts):
    a = []
    for n in parts:
        j = len(a)
        a.extend(list(range(j + 1, j + n)) + [j])
    return tuple(a)


def main():
    rng = Random(39)
    stats = Counter()
    for parts in [(3,), (5,), (3, 3), (3, 5), (5, 5), (3, 7), (3, 3, 5)]:
        J = make_J(parts)
        d = len(J)
        seq = (
            permutations(range(d))
            if d <= 6
            else (tuple(rng.sample(range(d), d)) for _ in range(60))
        )
        for D in seq:
            data = setup(D, J, stats)
            check_groups(D, J, data, rng, stats)
    D = (3, 4, 5, 0, 1, 2)
    J = (1, 2, 0, 5, 3, 4)
    x, y = (1, 0, 2), (0, 2, 1)
    first = (x, y, inv(mul(x, y)))
    witness = first + tuple(inv(w) for w in first)
    check_groups(D, J, setup(D, J, stats), rng, stats, witness)
    assert (
        stats["noncommuting"]
        and stats["paired H cycles"]
        and stats["plane and binary full"]
    )
    print(dict(stats))


if __name__ == "__main__":
    main()
