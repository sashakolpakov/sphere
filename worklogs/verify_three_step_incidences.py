"""Check the order-three formula on mixed signed components, with exact integers."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from random import Random

from verify_five_site_signed_wires import components
from verify_residue_complements import cycles, inv, mul


def det(a):
    rows = [list(row) for row in a]
    d = sign = 1
    for i in range(len(a)):
        j = next((j for j in range(i, len(a)) if rows[j][i]), None)
        if j is None:
            return 0
        if j != i:
            rows[j], rows[i] = rows[i], rows[j]
            sign = -sign
        b = rows[i][i]
        for row in rows[i + 1 :]:
            for k in range(i + 1, len(a)):
                x = row[k] * b - row[i] * rows[i][k]
                assert x % d == 0
                row[k] = x // d
        d = b
    return sign * d


def matches(pattern):
    b, y = [], []
    for n in pattern:
        t = len(b)
        b.extend(t + (i ^ 1 if (i ^ 1) < n else i) for i in range(n))
        for i in range(n):
            mate = (i + 1 if i % 2 else i - 1) % n
            y.append(t if n % 2 and i == 0 else t + mate)
    return tuple(b), tuple(y)


def mates(b):
    return [i for i, j in enumerate(b) if i < j]


def coefficients(b, y, rng, trials):
    f = [i for i, j in enumerate(b) if i == j]
    p = mates(b)
    for _ in range(trials):
        c = [-1] * len(b)
        for i, j in zip(f, rng.sample(f, len(f)), strict=True):
            c[i] = j
        for i, j in zip(p, rng.sample(p, len(p)), strict=True):
            if rng.randrange(2):
                j = b[j]
            c[i], c[b[i]] = j, b[j]
        c = tuple(c)
        z = mul(y, c)
        if sum(len(cycles(t)) for t in (y, c, z)) != len(b) + 2:
            continue
        if components(y, c) == 1:
            yield c, z


def matrix(b, y, c, z):
    p = mates(b)
    n = len(p)
    ci = inv(c)
    s = mul(y, b)
    assert mul(s, s, s) == tuple(range(len(b)))
    assert mul(z, b, inv(z)) == mul(b, y, b)
    sign = [[int(i == j) - int(i == b[j]) for j in p] for i in range(len(b))]
    raw = [[sign[i][k] - sign[z[i]][k] + sign[z[b[i]]][k] for k in range(n)] for i in p]
    E = []
    L = []
    for row in cycles(s):
        if b[row[0]] in row or min(row) > min(map(b.__getitem__, row)):
            continue
        E.append([sum(sign[i][k] for i in row) for k in range(n)])
        L.append(3 // len(row))
    h = len(E)
    U = []
    neg = 0
    for row in cycles(c):
        if row[0] == b[row[0]]:
            continue
        if b[row[0]] in row:
            neg += 1
        elif min(row) < min(map(b.__getitem__, row)):
            U.append([sum(sign[i][k] for i in row) for k in range(n)])
    r = len(U)
    N = [[sum(x * y for x, y in zip(e, u, strict=True)) for u in U] for e in E]
    M = [
        [
            sign[i][k]
            - sign[ci[i]][k]
            - sum(e[j] * w * e[k] for e, w in zip(E, L, strict=True))
            for k in range(n)
        ]
        for j, i in enumerate(p)
    ]
    assert abs(det(raw)) == abs(det(M))
    gram = [
        [sum(w * a[j] * a[k] for w, a in zip(L, N, strict=True)) for k in range(r)]
        for j in range(r)
    ]
    assert abs(det(M)) == Fraction(2) ** (r + neg - h) * det(gram)
    rows = Counter(
        tuple(v if next(x for x in v if x) > 0 else [-x for x in v])
        for v in N
        if any(v)
    )
    test = (
        len(rows) == r
        and sum(rows.values()) == h - neg
        and all(w == 1 or not any(row) for w, row in zip(L, N, strict=True))
        and all(m <= 2 for m in rows.values())
        and abs(det(list(rows))) == 1
    )
    assert test == (abs(det(M)) == 1)
    return abs(det(M)), bool(neg), bool(3 in L), max(rows.values(), default=0)


def word_check(b, y, c, z):
    p = mates(b)
    s = mul(y, b)
    S3 = list(permutations(range(3)))
    one = S3[0]
    old = set()
    for val in product(S3, repeat=len(p)):
        a = [one] * len(b)
        for i, x in zip(p, val, strict=True):
            a[i], a[b[i]] = x, inv(x)
        if all(mul(a[i], a[z[b[i]]]) == a[z[i]] for i in range(len(b))):
            old.add(tuple(a))
    new = []
    for val in product(S3, repeat=len(cycles(c)) - 1):
        u = [one] * len(b)
        for row, x in zip(cycles(c)[1:], val, strict=True):
            for i in row:
                u[i] = x
        a = [one] * len(b)
        for i in range(len(b)):
            a[s[i]] = mul(inv(u[i]), u[y[i]])
        v = [mul(t, inv(x)) for t, x in zip(a, u, strict=True)]
        if all(v[j] == v[i] for i, j in enumerate(z)):
            new.append(tuple(a))
    assert len(new) == len(old) and set(new) == old
    return any(mul(x, y) != mul(y, x) for a in old for x in a for y in a)


if __name__ == "__main__":
    rng = Random(37397)
    cases = Counter()
    count = noncommuting = 0
    for pattern in [
        (1,),
        (2,),
        (3,),
        (6,),
        (6, 3),
        (6, 2),
        (6, 1),
        (6, 3, 2),
        (6, 6),
        (6, 6, 3),
        (6, 6, 6),
    ]:
        b, y = matches(pattern)
        tested = 0
        for c, z in dict.fromkeys(coefficients(b, y, rng, 2000)):
            key = matrix(b, y, c, z)
            cases[key] += 1
            if max(len(mates(b)), len(cycles(c)) - 1) <= 4 and tested < 4:
                noncommuting += word_check(b, y, c, z)
                count += 1
                tested += 1
    assert {0, 1, 3} <= {k[0] for k in cases}
    assert any(k[3] == 2 and k[0] == 1 for k in cases)
    assert all(any(k[j] for k in cases) for j in (1, 2))
    print(
        sum(cases.values()),
        "matrices and",
        count,
        "S3 tests,",
        noncommuting,
        "with noncommuting images",
    )
