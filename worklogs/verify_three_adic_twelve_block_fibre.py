"""Check the three-adic matrix calculation and all 29 possible block quotients."""

from itertools import combinations

from verify_involutive_twelve_block_quotient import long_word
from verify_modular_edge_phases import count_components, rank
from verify_residue_complements import inv, mul


def matrix(f):
    return tuple(tuple(f(i, j) for j in range(3)) for i in range(3))


ONE = matrix(lambda i, j: int(i == j))
ZERO = matrix(lambda i, j: 0)


def mm(n, *xs):
    v = ONE
    for x in xs:
        y = v
        v = matrix(lambda i, j, x=x, y=y: sum(y[i][k] * x[k][j] for k in range(3)) % n)
    return v


def diff(n, x, y):
    return matrix(lambda i, j: (x[i][j] - y[i][j]) % n)


def leading(x, j):
    v = 3**j
    assert mm(v, x) == ONE
    return matrix(lambda i, k: ((x[i][k] - ONE[i][k]) // v) % 3)


def polynomial(t):
    return 16 * t**4 - 24 * t**3 + 8 * t**2 + 4 * t - 3


def check_lifts(word, depth=12):
    t = 0
    for j in range(1, depth):
        n = 3 ** (j + 1)
        (t,) = tuple(
            z for z in (t, t + n // 3, t + 2 * n // 3) if polynomial(z) % n == 0
        )
        assert t % 9 == 3
        b = matrix(lambda i, k, t=t: 1 if i == k else t)
        a = [
            matrix(
                lambda i, k, n=n, b=b, h=h: (2 * int(i == h) * b[h][k] - ONE[i][k]) % n
            )
            for h in range(3)
        ]
        for g in a:
            assert mm(n, g, g) == ONE
            assert mm(n, matrix(lambda i, k, g=g: g[k][i]), b, g) == b
        assert mm(n, *(a[i] for i in word)) == ONE
        directions = []
        for i, k in combinations(range(3), 2):
            d = mm(n, a[i], a[k], a[i], a[k])
            skew = matrix(
                lambda r, s, i=i, k=k: (
                    (int((r, s) == (k, i)) - int((r, s) == (i, k))) % 3
                )
            )
            assert leading(d, 1) == skew
            for l in range(2, j + 1):
                d = mm(n, d, d, d)
                assert leading(d, l) == skew
            directions.append(skew)
            for h in range(3):
                assert mm(3, a[h], skew, a[h]) == (
                    skew if h not in (i, k) else diff(3, ZERO, skew)
                )
        for x, y in combinations(directions, 2):
            z = diff(3, mm(3, x, y), mm(3, y, x))
            assert z != ZERO
            assert z in directions or diff(3, ZERO, z) in directions


def rows(word, x, paid):
    n = len(x[0])
    unmarked = []
    for i, g in enumerate(x):
        zero = []
        for p, q in enumerate(g):
            zero.append(p if (i, min(p, q), max(p, q)) in paid else q)
        unmarked.append(tuple(zero))
    assert count_components(*unmarked) == 1
    result = []
    for p in range(n):
        q = p
        row = []
        for i in reversed(word):
            r = x[i][q]
            key = i, min(q, r), max(q, r)
            if key in paid:
                row.append(paid[key] * (1 if r > q else -1))
            q = r
        assert q == p
        result.append(row)
    for i, p, q in paid:
        assert x[i][p] == q and p < q
    return result


def matrices(depth):
    t = 0
    for j in range(1, depth):
        n = 3 ** (j + 1)
        (t,) = tuple(
            z for z in (t, t + n // 3, t + 2 * n // 3) if polynomial(z) % n == 0
        )
    b = matrix(lambda i, k: 1 if i == k else t)
    a = [
        matrix(lambda i, k, h=h: (2 * int(i == h) * b[h][k] - ONE[i][k]) % n)
        for h in range(3)
    ]
    v = matrix(lambda i, j: (4 * t * t - 2 * t, 1, -2 * t)[(i - j) % 3] % n)
    vi = mm(n, matrix(lambda i, j: v[j][i]), b)
    assert mm(n, vi, v) == ONE
    return n, [mm(n, vi, g, v) for g in a]


def axis(n, i, j):
    z = 3**j
    s = pow(1 + z * z * pow(4, -1, n), -1, n)
    c = (2 * s - 1) % n
    u = z * s % n
    l, r = (i + 1) % 3, (i + 2) % 3

    def entry(a, b):
        if a == b:
            return 1 if a == i else c
        return (u if (a, b) == (l, r) else -u if (a, b) == (r, l) else 0) % n

    return matrix(entry)


def sign_matrix(i, n):
    return matrix(lambda a, b: (1 if a == i else n - 1) if a == b else 0)


def cosets(levels, sign=None, diagonal=False):
    depth = max(levels)
    n, a = matrices(depth)
    basis = [axis(n, i, j) for i, j in enumerate(levels) if j < depth]
    if diagonal:
        assert levels[0] == 1 and sign == 2
        a0, a1 = axis(n, 0, 1), axis(n, 1, 1)
        basis[0] = mm(n, a0, a1, a1, a0)
    basis.extend(sign_matrix(i, n) for i in (range(2) if sign is None else [sign]))
    subgroup = [ONE]
    seen = set(subgroup)
    for m in subgroup:
        for b in basis:
            z = mm(n, b, m)
            if z not in seen:
                seen.add(z)
                subgroup.append(z)
    assert len(subgroup) == (4 if sign is None else 2) * 3 ** (3 * depth - sum(levels))
    reps = [ONE]
    index = dict.fromkeys(subgroup, 0)
    x = [[], [], []]
    for g in reps:
        for i, h in enumerate(a):
            z = mm(n, h, g)
            if z not in index:
                index.update((mm(n, z, m), len(reps)) for m in subgroup)
                reps.append(z)
            x[i].append(index[z])
    assert len(index) == 4 * 3 ** (3 * (depth - 1))
    assert len(reps) == 3 ** (sum(levels) - 3) * (1 if sign is None else 2)
    assert all(mul(g, g) == tuple(range(len(reps))) for g in x)
    return x


def presentation(x):
    parent = list(range(len(x[0])))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    paid = {}
    for i, g in enumerate(x):
        for p, q in enumerate(g):
            if p >= q:
                continue
            if root(p) != root(q):
                parent[root(p)] = root(q)
            else:
                paid[i, p, q] = len(paid) + 1
    return len(paid), rows(long_word(), x, paid)


def reduce_cyclic(w):
    out = []
    for t in w:
        if out and out[-1] == -t:
            out.pop()
        else:
            out.append(t)
    while out and out[0] == -out[-1]:
        out = out[1:-1]
    return out


def eliminate(n, rr, left=0):
    unused = set(range(1, n + 1))
    while len(unused) > left:
        rr = [w for row in rr if (w := reduce_cyclic(row))]
        _, j, k = min(
            (len(row), j, k)
            for j, row in enumerate(rr)
            for k, x in enumerate(row)
            if row.count(x) + row.count(-x) == 1
        )
        w = rr.pop(j)
        x = w[k]
        unused.remove(abs(x))
        v = w[k + 1 :] + w[:k]
        vi = [-y for y in reversed(v)]
        rr = [
            [z for y in row for z in (vi if y == x else v if y == -x else [y])]
            for row in rr
        ]
    out = [w for row in rr if (w := reduce_cyclic(row))]
    if left == 0:
        assert not out
    return unused, out


# One-based lexicographic indices, in the same 660-element group on twelve sites.
CODES = {
    (1, 3, 4): """6 386 186 26 1 441 502 1 1 649 657 617 534 1 228 79 458 294 1 336
      441 228 26 228 311 78 474 617 593 204 643 534 617 499 561 369 36 137 303
      481 137 1 647 204 348 377 336 291 78 394 352 441 577 31 256 369 523 275 473
      369 534 581 78 36 196 178 178 473 137 26 168 513 19 561 458 150 66 257 1
      101 453 452 513 228 502 339 554 66 422 452 510 343 452 505 41 1 212 90 206
      508 28 371 313 90""",
    (1, 4, 3): """132 369 457 609 265 62 465 138 3 145 241 186 618 283 606 330 1
      609 192 223 145 367 490 597 186 347 659 496 301 67 171 1 506 257 4 431 132
      627 22 369 85 11 81 626 456 129 101 554 68 61 503 222 223 420 126 620 645
      28 15 177 563 240 116 116 222 27 455 126 395 96 563 115 355 368 563 340
      555 187 162 442 174 18 37 542 489 566 640 141 249 310 255 147 143 252 52 410
      601 487 212 204 330 597 239 207""",
}


def generated(gens):
    orbit = [tuple(range(12))]
    seen = set(orbit)
    for p in orbit:
        for g in gens:
            q = mul(g, p)
            if q not in seen:
                seen.add(q)
                orbit.append(q)
    return sorted(orbit)


def large_obstructions():
    group = generated(
        [(0, 2, 3, 10, 6, 8, 11, 1, 7, 5, 4, 9), (7, 0, 2, 1, 6, 3, 11, 5, 8, 4, 9, 10)]
    )
    assert len(group) == 660
    for levels, codes in CODES.items():
        n, rr = presentation(cosets(levels))
        p = [group[int(t) - 1] for t in codes.split()]
        assert len(p) == n == 104
        assert generated(p[:2]) == group
        for row in rr:
            val = tuple(range(12))
            for t in row:
                g = p[abs(t) - 1]
                val = mul(g if t > 0 else inv(g), val)
            assert val == tuple(range(12))

        pts = list(combinations(range(12), 2))
        ix = {pt: i for i, pt in enumerate(pts)}
        pair_action = {
            j: tuple(ix[tuple(sorted((g[a], g[b])))] for a, b in pts)
            for j, g in enumerate(p, 1)
        }
        assert (n - 1) * 66 + 1 - rank(lifted_rows(rr, pair_action)) == 9


def quaternionic(levels, sign=None):
    n, rs = presentation(cosets(levels, sign, sign is not None))
    letters, rr = eliminate(n, rs, 2)
    assert len(letters) == 2
    y, x = sorted(letters)
    assert [x, y, x, -y] in rr
    assert [-y, x, x, -y] in rr or [y, x, x, y] in rr
    # Q8 on +/-1,+/-i,+/-j,+/-k.
    a = (2, 3, 1, 0, 6, 7, 5, 4)
    b = (4, 5, 7, 6, 1, 0, 2, 3)
    assert mul(a, a) == mul(b, b) == tuple(i ^ 1 for i in range(8))
    assert mul(a, b) == mul(b, inv(a))
    assert count_components(a, b) == 1
    g = {x: a, y: b, -x: inv(a), -y: inv(b)}
    for row in rr:
        assert mul(*(g[t] for t in reversed(row))) == tuple(range(8))


def lifted_rows(rr, arrows):
    n = len(next(iter(arrows.values())))
    assert count_components(*arrows.values()) == 1
    edges = {a: j * n + 1 for j, a in enumerate(sorted(arrows))}
    inverse = {a: inv(g) for a, g in arrows.items()}
    for i in range(n):
        for row in rr:
            pos = i
            out = []
            for x in row:
                if x > 0:
                    out.append(edges[x] + pos)
                    pos = arrows[x][pos]
                else:
                    pos = inverse[-x][pos]
                    out.append(-(edges[-x] + pos))
            assert pos == i
            yield out


def rank_mod(rr, q):
    basis = {}
    for row in rr:
        a = {}
        for t in row:
            a[abs(t)] = (a.get(abs(t), 0) + (1 if t > 0 else -1)) % q
        a = {k: x for k, x in a.items() if x}
        while a:
            j = min(a)
            if j not in basis:
                basis[j] = a
                break
            s = a[j] * pow(basis[j][j], -1, q) % q
            for i, t in basis[j].items():
                a[i] = (a.get(i, 0) - s * t) % q
                if not a[i]:
                    del a[i]
    return len(basis)


def other_obstructions():
    letters, rr = eliminate(*presentation(cosets((2, 2, 3))), 2)
    assert letters == {25, 34}
    arrows = {a: tuple((i + 1) % 17 for i in range(17)) for a in letters}
    assert rank_mod(lifted_rows(rr, arrows), 101) == 16
    n, rr = presentation(cosets((1, 3, 4), 2, True))
    assert n == 217 and rank(rr) == 213


if __name__ == "__main__":
    word = long_word()
    check_lifts(word)
    quaternionic((2, 2, 2))
    quaternionic((1, 2, 3), 2)
    other_obstructions()
    for levels in [(1, 1, 2), (1, 2, 2), (1, 2, 3), (1, 3, 2), (1, 3, 3)]:
        eliminate(*presentation(cosets(levels)))
        if levels[2] != levels[1]:
            eliminate(*presentation(cosets(levels, levels.index(max(levels)))))
    large_obstructions()
    print(
        "lifts through 3^12, 25 passes, 4 quaternionic quotients, all four infinite obstructions"
    )
