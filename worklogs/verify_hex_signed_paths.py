"""Check signed hexagon path images without relying on a presentation package."""

from itertools import permutations
from random import Random


def mul(p, q):
    return tuple(p[i] for i in q)


def inv(p):
    return tuple(p.index(i) for i in range(len(p)))


def rank(rows):
    basis = {}
    for r in rows:
        while r and (v := r.bit_length()) in basis:
            r ^= basis[v]
        if r:
            basis[r.bit_length()] = r
    return len(basis)


def signed_path(chords, m):
    data = []
    for parity in (0, 1):
        n = 2 * m + 1
        p = list(range(n))
        f = list(range(n))
        w = [0] * n
        for t, (i, j, d) in enumerate(chords):
            if i % 2 != parity:
                continue
            for a, b, e in ((i, j, 1), (j, i, -1)):
                p[a] = b + 1 - d
                p[a + 1] = b + d
                f[a] = a + 1
                f[a + 1] = a
                w[a] = w[a + 1] = e * (t + 1)
        data.append((tuple(p), tuple(f), w))
    return data


def rows(p, q, w, v):
    seen = set()
    for x in range(len(p)):
        if x in seen:
            continue
        z = []
        while x not in seen:
            seen.add(x)
            z.extend((w[x], v[p[x]]))
            x = q[p[x]]
        yield [a for a in z if a]


def binary(x):
    w = 0
    for k in x:
        w ^= 1 << (abs(k) - 1)
    return w


def images(chords, m):
    M, D = [], []
    for i, (a, b, d) in enumerate(chords):
        v = sum(
            1 << j
            for j, (x, y, e) in enumerate(chords)
            if a < x < b < y or x < a < y < b
        )
        M.append(v + (d << i))
        D.append(
            (v & (((1 << (m // 2)) - 1) << (m // 2 * (i >= m // 2)))) + ((d ^ 1) << i)
        )
    return M, D


def check_image(chords, plist, mask, rng):
    perms = list(permutations(range(4)))
    e = tuple(range(4))
    g = {}
    for t, (a, b, d) in enumerate(chords):
        if a % 2 not in mask:
            continue
        g[a] = rng.choice(perms)
        g[b] = g[a] if d ^ (len(mask) == 1) else inv(g[a])
    x = {}
    p = [e]
    ix = {}
    for i in sorted(g):
        ix[i] = len(p) - 1
        p.append(mul(g[i], p[-1]))
    for t, (a, b, d) in enumerate(chords):
        if a in ix:
            z = mul(inv(p[ix[a]]), p[ix[b] + 1 - (d ^ (len(mask) == 1))])
            x[t + 1] = z
            x[-t - 1] = inv(z)
    for j in mask:
        for word in plist[j]:
            z = e
            for t in word:
                z = mul(z, x[t])
            assert z == e


def circles(chords, r, bits):
    partner = {}
    for (a, b, _), h in zip(chords, bits):
        i, j, u, v = a, a + 1, b, b + 1
        pairs = [((i, j), (u, v)), ((i, v), (j, u)), ((i, u), (j, v))][h + 1]
        for x, y in pairs:
            partner[x] = y
            partner[y] = x
    unseen = set(range(4 * r))
    count = 0
    while unseen:
        count += 1
        z = next(iter(unseen))
        while z in unseen:
            unseen.remove(z)
            z = partner[z]
            unseen.remove(z)
            z = (z + (1 if z % 2 else -1)) % (4 * r)
    return count


def check_defect(chords):
    r = len(chords) // 2
    if not r:
        return 0
    M, D = images(chords, 2 * r)
    b = rank(M) + rank(D) - rank(M + D)
    bits1, bits2 = [], []
    for (_, _, f), (_, _, g) in zip(chords[:r], chords[r:]):
        bits1.append(1 - f if f == g else -1)
        bits2.append(-1 if f == g == 0 else 1)
    e = r + 2 - circles(chords[:r], r, bits1) - circles(chords[:r], r, bits2)
    assert 0 <= e <= b
    return b


def check_restrictions(chords, ok):
    r = len(chords) // 2
    odd = {(a, b): f for a, b, f in chords[:r]}
    even = {(a - 1, b - 1): g for a, b, g in chords[r:]}
    common = sorted(odd.keys() & even.keys())
    new = {x: 2 * i for i, x in enumerate(sorted(x for edge in common for x in edge))}
    shared = [
        (new[a] + h, new[b] + h, table[a, b])
        for h, table in enumerate((odd, even))
        for a, b in common
    ]
    b = check_defect(shared)
    if ok:
        assert b <= 2 * (r - len(common))
    for h in range(2):
        duplicate = [
            (a - h + p, b - h + p, chords[p * r + i][2])
            for p in range(2)
            for i, (a, b, _) in enumerate(chords[h * r : (1 + h) * r])
        ]
        b = check_defect(duplicate)
        if ok:
            M, _ = images(chords, 2 * r)
            mask = (1 << r) - 1
            u = rank([(M[i] ^ (M[i + r] >> r)) & (mask ^ (1 << i)) for i in range(r)])
            v = rank([((M[i] >> r) ^ ((M[i] & mask) | (1 << i))) for i in range(r)])
            assert b <= (2 + 2 * h) * u + 2 * v


def test(chords, m, same, rng):
    (p, f, w), (q, g, v) = signed_path(chords, m)
    z = [0] * len(p)
    s = [mul(f, p), p, q, mul(q, g), f, mul(f, mul(g, f))]
    u = tuple(range(len(p)))
    for a in s:
        assert inv(a) == a
        u = mul(u, a)
    assert u == tuple(range(len(p)))
    mm = list(rows(p, q, w, v))
    aa = list(rows(mul(p, f), g, w, z))
    bb = list(rows(mul(q, g), f, v, z))
    check_image(chords, [mm, mm], {0, 1}, rng)
    check_image(chords, [aa, bb], {0}, rng)
    check_image(chords, [aa, bb], {1}, rng)
    M, D = images(chords, m)
    for A, B in [(mm, M), (aa + bb, D)]:
        W = list(map(binary, A))
        assert rank(W) + rank(B) == m
        assert all(not (a & b).bit_count() % 2 for a in W for b in B)
    S = [a ^ b for a, b in zip(M, D)]
    ok = rank(M) + rank(D) == rank(S)
    assert ok == (rank(map(binary, mm + aa + bb)) == m)
    check_restrictions(chords, ok)
    if same:
        N = [
            (M[i] ^ (d << i)) & ((1 << (m // 2)) - 1)
            for i, (a, b, d) in enumerate(chords[: m // 2])
        ]
        square = [
            sum(((x & y).bit_count() % 2) << j for j, y in enumerate(N)) for x in N
        ]
        assert ok == (N == square and all(d for a, b, d in chords))


if __name__ == "__main__":
    r = Random(713)
    count = 0
    for m in range(2, 26, 2):
        for i in range(160):
            same = i % 2 == 0
            chords = []
            for h in range(2):
                if not h or not same:
                    x = list(range(0, 2 * m, 2))
                    r.shuffle(x)
                for a, b in zip(x[::2], x[1::2]):
                    d = r.randrange(2) if i % 3 else 1
                    chords.append((min(a, b) + h, max(a, b) + h, d))
            test(chords, m, same, r)
            count += 1
    print(count, "signed path checks")
