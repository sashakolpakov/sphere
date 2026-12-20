"""Compare the binary forms with both positive triple rotations."""

from itertools import permutations, product
from random import Random

from verify_residue_complements import clock, cycles, inv, mul
from verify_three_active_roles import ids, two
from verify_two_rotations_positive_square import expand, rotation


def parity(x):
    return x.bit_count() & 1


def basis(rows):
    piv = {}
    for r in rows:
        while r:
            i = r.bit_length() - 1
            if i not in piv:
                piv[i] = r
                break
            r ^= piv[i]
    return piv


def kernel(rows, n):
    piv = basis(rows)
    out = []
    for i in range(n):
        if i in piv:
            continue
        x = 1 << i
        for j in sorted(piv):
            x |= parity(piv[j] & x) << j
        out.append(x)
    return out


def inverse(rows):
    n = len(rows)
    aug = [(x << n) | (1 << i) for i, x in enumerate(rows)]
    for i in range(n):
        j = next((j for j in range(i, n) if aug[j] >> (i + n) & 1), None)
        if j is None:
            return None
        aug[i], aug[j] = aug[j], aug[i]
        for k in range(n):
            if i != k and aug[k] >> (n + i) & 1:
                aug[k] ^= aug[i]
    assert [x >> n for x in aug] == [1 << i for i in range(n)]
    return [x & ((1 << n) - 1) for x in aug]


def dot(a, x):
    return sum(parity(v & x) << i for i, v in enumerate(a))


def transpose(a):
    return [dot(a, 1 << i) for i in range(len(a))]


def space(perm):
    k = len(perm) // 2
    rows = []
    for c in cycles(perm):
        row = 0
        for i in c:
            row ^= 1 << (i % k)
        rows.append(row)
    return kernel(rows, k)


def form(perm, x):
    k = len(perm) // 2
    out = x
    for c in cycles(perm):
        t = 0
        for i in c:
            i %= k
            out ^= t << i
            t ^= x >> i & 1
        assert not t
    return out


def interlace(row):
    n = len(row) // 2
    chords = [sorted([row.index(i), row.index(i + n)]) for i in range(n)]
    return [
        sum(((a < c < b) ^ (a < d < b)) << j for j, (c, d) in enumerate(chords))
        for a, b in chords
    ]


def eliminate(matrix, n, prime=101):
    a = [list(row) for row in matrix]
    pivots = []
    for j in range(n):
        t = len(pivots)
        k = next((i for i in range(t, len(a)) if a[i][j] % prime), None)
        if k is None:
            continue
        a[t], a[k] = a[k], a[t]
        scale = pow(a[t][j], -1, prime)
        a[t] = [(x * scale) % prime for x in a[t]]
        for i in range(len(a)):
            if i != t and a[i][j]:
                b = a[i][j]
                a[i] = [(x - y * b) % prime for x, y in zip(a[i], a[t], strict=True)]
        pivots.append(j)
    return pivots, a


def signed(p, q, l, r, gap):
    n = len(p)
    eye = [[int(i == j) for j in range(n)] for i in range(n)]
    rows = [list(z) for z in eye]
    for i in range(n):
        rows[i][p[i]] += l[i]
        rows[i][q[i]] += r[i]
    piv, e = eliminate([a + b for a, b in zip(rows, eye, strict=True)], n)
    if len(piv) < n:
        return
    a = [row[n:] for row in e]
    dual = mul(two(p, q), tuple((i + n) % (2 * n) for i in range(2 * n)))
    signs = [1] * n + [-1] * n
    cuts = []
    for cycle in cycles(dual):
        v = [0] * n
        for h in cycle:
            v[h % n] += signs[h]
        cuts.append(v)
    piv, e = eliminate(cuts, n)
    star = []
    for j in range(n):
        if j in piv:
            continue
        v = list(eye[j])
        for idx, i in enumerate(piv):
            v[i] = -e[idx][j]
        star.append(v)

    def delta(x):
        coeff = [
            y + sum((a[i][j] - a[j][i]) * x[j] for j in range(n))
            for i, y in enumerate(x)
        ]
        for cycle in cycles(dual):
            t = 0
            for h in cycle:
                coeff[h % n] += signs[h] * t
                t += signs[h] * x[h % n]
            assert t % 101 == 0
        return [sum(b * c for b, c in zip(coeff, z, strict=True)) for z in star]

    piv, _ = eliminate([delta(x) for x in star], len(star))
    assert len(piv) == gap


def check(p, q, l, r, rng):
    n = len(p)
    assert len(set(ids(p, q))) == 1
    rho = two(p, q)
    dual = mul(rho, tuple((i + n) % (2 * n) for i in range(2 * n)))
    m = [(1 << i) ^ (l[i] << p[i]) ^ (r[i] << q[i]) for i in range(n)]
    d = two(rotation(p, l), rotation(q, r))
    e = mul(rotation(p, l), rotation(q, r))
    gap = n + 2 - len(cycles(mul(p, q))) - len(cycles(e))
    b, v = expand(p, q, l, r, rng)
    y, z = mul(v, b, inv(v)), mul(b, v)
    assert gap == n + 2 - len(cycles(z)) - len(cycles(mul(y, z)))
    # Check the doubled pairing even for singular M.
    w = space(rho)

    def draw():
        a = 0
        for i in w:
            if rng.randrange(2):
                a ^= i
        return a, rng.getrandbits(n)

    def lift(a, t):
        return sum((((a ^ t) >> i & 1) + 2 * (t >> i & 1)) << (2 * i) for i in range(n))

    u, t = draw()
    v, s = draw()
    expected = (
        parity(form(rho, u) & v) ^ parity(t & dot(m, v ^ s)) ^ parity(s & dot(m, u ^ t))
    )
    assert expected == parity(form(d, lift(u, t)) & lift(v, s))
    if n <= 10:
        signed(p, q, l, r, gap)
    mi = inverse(m)
    if mi is None:
        return None
    star = space(dual)
    tr = transpose(mi)
    delta = []
    for x in star:
        h = form(dual, x)
        assert all(parity((form(rho, h) ^ x) & z) == 0 for z in w)
        a = h ^ dot(mi, x) ^ dot(tr, x)
        delta.append(sum(parity(a & y) << j for j, y in enumerate(star)))
    assert len(basis(delta)) == gap
    if len(cycles(dual)) == 1:
        H = interlace(cycles(dual)[0])
        mt = transpose(m)
        defect = [dot(m, dot(H, row)) ^ row ^ mt[i] for i, row in enumerate(m)]
        assert len(basis(defect)) == gap
    return gap


def main():
    rng = Random(88561)
    outcomes = set()
    for k in range(1, 4):
        for p, q in product(permutations(range(k)), repeat=2):
            if len(set(ids(p, q))) > 1:
                continue
            for bits in product(range(2), repeat=2 * k):
                outcomes.add(check(p, q, bits[:k], bits[k:], rng))
    for k in range(4, 22):
        for _ in range(32):
            p, q = [tuple(rng.sample(range(k), k)) for _ in range(2)]
            if rng.randrange(2) or len(set(ids(p, q))) > 1:
                q = mul(inv(p), clock(k))
            l, r = [tuple(rng.randrange(2) for i in p) for _ in range(2)]
            outcomes.add(check(p, q, l, r, rng))
    assert {0, 2, None} <= outcomes
    print(
        "Verified the doubled form, inverse-matrix defect, and interlacement criterion."
    )


if __name__ == "__main__":
    main()
