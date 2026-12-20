"""Check the signed cubic turns, wreath equation and integral isometry."""

from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random

from verify_neutral_letter_orders import build
from verify_plane_pair_cycle import cyc, inv, mul, plane
from verify_three_occurrence_transfer import canonical, noncrossing


def compose(*ps):
    ans = ps[-1]
    for p in reversed(ps[:-1]):
        ans = mul(p, ans)
    return ans


def flip(p):
    return tuple(len(p) + j for j in p) + inv(p)


def joined(a, b):
    return a + tuple(len(a) + j for j in b)


def order(n):
    return tuple((i + 1) % n for i in range(n))


# Slots on the two pages, followed by the donor page and end to move.
FRONT, BACK = 0, -1
LAYOUT = [
    ("S", 1, [0, 1, 2], [], []),
    ("V", 1, [0, 1, 2], [], []),
    ("R", 0, [1], [2, 0], [(0, FRONT), (1, BACK), (0, FRONT)]),
    ("U", 0, [0, 2], [1], [(0, FRONT), (0, BACK)]),
    ("U", 1, [1], [2, 0], [(0, BACK)]),
    ("R", 1, [0, 2], [1], [(0, BACK), (0, BACK)]),
    ("V", 0, [0], [2, 1], [(1, FRONT), (1, FRONT)]),
    ("S", 0, [2, 0, 1], [], []),
]


def template(q0, q1):
    m = len(q0)
    p, q, s = flip(order(m)), joined(q0, q1), flip(tuple(range(m)))
    link = {}

    def edge(x, y):
        assert x != y and x not in link and y not in link
        link[x], link[y] = y, x

    for t in range(2 * m):
        edge(("S", t, 0), ("S", p[t], 1))
        edge(("S", t, 2), ("V", t, 0))
        edge(("U", t, 0), ("R", t, 1))
        edge(("R", t, 0), ("R", q[t], 2))
        edge(("U", t, 1), ("V", t, 1))
        edge(("U", t, 2), ("V", s[t], 2))
    vertices = []
    pages = {}
    moves = {}
    for i in range(m):
        for v, b, a, c, seq in LAYOUT:
            x = v, m * b + i
            vertices.append(x)
            pages[x] = [[(*x, h) for h in row] for row in [a, c]]
            moves[x] = seq
    for r in range(2):
        noncrossing([y for x in vertices for y in pages[x][r]], link)

    old = link.copy()
    before = [[] for _ in vertices]
    after = [[] for _ in vertices]
    for k, x in enumerate(vertices):
        for step, (r, pos) in enumerate(moves[x]):
            z = pages[x][r].pop(pos)
            y = link[z]
            del link[z], link[y]
            neutral = ("gap", k, step)
            edge((*neutral, r), y)
            edge((*neutral, 1 - r), z)
            if pos == FRONT:
                pages[x][1 - r].insert(0, z)
                before[k].append(neutral)
            else:
                pages[x][1 - r].append(z)
                after[k].insert(0, neutral)
    gaps = [after[k - 1] + u for k, u in enumerate(before)]
    assert list(map(len, gaps)) == [0, 0, 2, 2, 1, 1, 4, 0] * m
    start = 2
    gaps = gaps[start:] + gaps[:start]
    vertices = vertices[start:] + vertices[:start]
    for r in range(2):
        noncrossing(
            [
                h
                for x, g in zip(vertices, gaps)
                for h in [(*u, r) for u in g] + pages[x][r]
            ],
            link,
        )
    return vertices, gaps, pages, link, old


def signed_words(f, A, B):
    """Construct both noncrossing matchings and read the actual signed turns."""
    m = len(f)
    l = order(m)
    g = mul(inv(f), l)
    assert plane(l, A) and plane(l, B)
    assert compose(f, f, f, f, g, inv(A), g, g) == B
    q0, q1 = mul(l, inv(A)), mul(B, inv(l))
    vertices, gaps, pages, link, old = template(q0, q1)
    p, q = flip(l), joined(q0, q1)
    beta = flip(f)
    alpha = compose(flip(tuple(range(m))), beta, q, beta)
    assert mul(beta, alpha) == mul(alpha, p)
    z = 5 * m
    extra = []
    num = {}
    a, b = [], []
    labels = []
    for gap in gaps:
        if gap:
            extra.append(len(gap))
            a.append([])
            b.append([])
        for key in gap:
            for r in range(2):
                num[(*key, r)] = len(labels)
            labels.append(0)
    src = [x for x in vertices if x[0] in "SV"]
    tgt = [x for x in vertices if x[0] in "UR"]
    partner = {("S", i): ("U", alpha[i]) for i in range(2 * m)}
    partner.update({("V", beta[i]): ("R", i) for i in range(2 * m)})
    names = {}
    for i, x in enumerate(src):
        y = partner[x]
        names[x] = names[y] = z + i
        extra.append(3)
        value = 1 + x[1] if x[0] == "S" else 1 + 2 * m + y[1]
        assert len(pages[x][0]) == len(pages[y][1]) == 3
        for h, k in zip(pages[x][0], pages[y][1]):
            assert h[2] == k[2]
            num[h] = num[k] = len(labels)
            labels.append(value)
    i = -1
    for x, gap in zip(vertices, gaps):
        i += bool(gap)
        (a if x in partner else b)[i].append(names[x])
    assert list(map(len, a)) == [0, 0, 0, 0, 4] * m
    assert list(map(len, b)) == [1, 1, 1, 1, 0] * m
    pairs = []
    both = []
    for r in range(2):
        listed = [
            h
            for x, gap in zip(vertices, gaps)
            for h in [(*w, r) for w in gap] + pages[x][r]
        ]
        perm = {num[t]: num[link[t]] for t in listed}
        assert sorted(perm) == list(range(22 * m))
        assert all(perm[t] != t and perm[perm[t]] == t for t in perm)
        pairs.append([(i, j) for i, j in perm.items() if i < j])
        both.append(perm)
    t, _, _, _, _, _ = build(a, b, extra, *pairs)
    assert len(t) == 56 * m

    # Forget the matched ends, then recover all three input permutations.
    src_name = {x: k for x, k in zip(src, [i for row in a for i in row])}
    tgt_name = {x: k for x, k in zip(tgt, [i for row in b for i in row])}
    inv_src = {j: x for x, j in src_name.items()}
    assert tuple(inv_src[tgt_name["R", i]][1] - m for i in range(m)) == f
    at = [{}, {}]
    for r, tab in enumerate([src_name, tgt_name]):
        for x, k in tab.items():
            for off, h in enumerate(pages[x][r]):
                at[r][10 * m + 3 * (k - z) + off] = h
    restored = {}
    for r, ends in enumerate(at):
        for k, h in ends.items():
            y = both[r][k]
            side = r
            while y < 10 * m:
                side = 1 - side
                y = both[side][y]
            restored[h] = at[side][y]
    assert restored == old
    qq = tuple(restored["R", i, 0][1] for i in range(2 * m))
    assert mul(inv(qq[:m]), l) == A and mul(tuple(i - m for i in qq[m:]), l) == B

    unseen = set(range(22 * m))
    words = []
    while unseen:
        k = next(iter(unseen))
        w = []
        while k in unseen:
            for r in (1, 0):
                unseen.remove(k)
                if labels[k]:
                    w.append(labels[k] if r else -labels[k])
                k = both[r][k]
        if w:
            words.append(canonical(w))
    rows_a = [(1 + p[i], 1 + 2 * m + alpha[i], -1 - i) for i in range(2 * m)]
    rows_b = [(1 + beta[i], 1 + 2 * m + q[i], -1 - 2 * m - i) for i in range(2 * m)]
    assert Counter(words) == Counter(canonical(w) for w in rows_a + rows_b)
    return rows_a, rows_b


def reverse(w):
    return tuple(-x for x in w[::-1])


def reduced(w):
    stack = []
    for x in w:
        if stack and stack[-1] == -x:
            stack.pop()
        else:
            stack.append(x)
    return tuple(stack)


def check_substitution(f, A, B):
    """Compare the noncommuting rows of (2) before doing any abelian tests."""
    m = len(f)
    rows_a, rows_b = signed_words(f, A, B)
    g = mul(inv(f), order(m))
    h = inv(f)
    k = mul(B, inv(g))
    q0 = mul(order(m), inv(A))
    values = {}
    for i in range(m):
        values[1 + 2 * m + i] = (i + 1,)
        values[1 + 3 * m + f[i]] = (-1 - i,)
        values[1 + m + f[i]] = (1 + i, -1 - q0[i])
        values[1 + i] = (-1 - i, 1 + h[k[i]])

    def image(row):
        return tuple(
            v for x in row for v in (values[x] if x > 0 else reverse(values[-x]))
        )

    assert all(not reduced(image(row)) for row in rows_b)
    words = []
    for i, j in enumerate(k):
        w = (i + 1, g[i] + 1, -1 - h[h[h[j]]], -1 - h[h[j]], -1 - h[j])
        assert canonical(image(rows_a[i])) == canonical(w)
        assert canonical(image(rows_a[m + order(m)[i]])) == canonical(w)
        words.append(w)
    return words


def solve(matrix, targets):
    a = [list(map(Fraction, left + right)) for left, right in zip(matrix, targets)]
    n = len(a)
    for i in range(n):
        k = next((k for k in range(i, n) if a[k][i]), None)
        if k is None:
            return None
        a[k], a[i] = a[i], a[k]
        a[i] = [v / a[i][i] for v in a[i]]
        for j in range(n):
            if j != i and a[j][i]:
                a[j] = [x - a[j][i] * y for x, y in zip(a[j], a[i])]
    return [r[n:] for r in a]


def check_response(f, g, B, words):
    m = len(f)
    ec, fc = cyc(g), cyc(f)
    orbs = ec + fc
    k = len(orbs)
    h = [[0] * m for _ in range(m)]
    for i, j in enumerate(B):
        assert words[g[i]] == (
            g[i] + 1,
            g[g[i]] + 1,
            -1 - f[j],
            -1 - f[f[j]],
            -1 - f[f[f[j]]],
        )
        for x in words[g[i]]:
            h[i][abs(x) - 1] += 1 if x < 0 else -1
    rhs = [
        [int(i in c) for c in ec] + [-2 * int(B[i] in c) for c in fc] for i in range(m)
    ]
    y = solve(h, rhs)
    if y is None:
        return False
    psi = []
    for r, c in enumerate(orbs):
        t = 3 if r < len(ec) else 4
        psi.append(
            [
                (t - 1) * (r == j) + (t // len(c)) * sum(y[i][j] for i in c)
                for j in range(k)
            ]
        )
    weights = [2 * len(c) for c in ec] + [-3 * len(c) for c in fc]
    assert all(sum(row) == -1 for row in psi)
    for j, l in product(range(k), repeat=2):
        assert sum(weights[i] * psi[i][j] * psi[i][l] for i in range(k)) == weights[
            j
        ] * (j == l)
    for c in cyc(B):
        v = [Fraction(3 * len(set(t) & set(c)), len(t)) for t in ec]
        v.extend(Fraction(2 * len(set(t) & set(c)), len(t)) for t in fc)
        assert [sum(x * z for x, z in zip(row, v)) for row in psi] == v
    if len(cyc(B)) == k - 1:
        for i, j in product(range(k), repeat=2):
            assert psi[i][j] == (i == j) + Fraction(2 * weights[j], m)
    integral = all(x.denominator == 1 for row in psi for x in row)
    if integral:
        assert len(cyc(B)) <= k - 1 - (m > 12)
    return integral


def swap(n, pairs):
    p = list(range(n))
    for x, y in pairs:
        p[x], p[y] = p[y], p[x]
    return tuple(p)


def main():
    tests = []
    for n in [1, 2, 5, 9, 11, 20, 41]:
        L = order(n)
        for t in [0, 1, 3]:
            f = tuple((i + t) % n for i in range(n))
            q0 = tuple((-i) % n for i in range(n))
            q1 = tuple((5 * t - 1 - i) % n for i in range(n))
            tests.append((f, mul(inv(q0), L), mul(q1, L)))
        tests.append((inv(L), L, L))
        if n in (3, 7, 11):
            ident = tuple(range(n))
            f = compose(inv(L), inv(L))
            tests.extend([(f, ident, L), (f, L, ident)])
            tests.append((mul(f, inv(L)), ident, ident))
    ident = tuple(range(4))
    tests.append(((0, 1, 3, 2), ident, ident))
    rng = Random(731)
    # Make one full cycle by joining successive order-four factors
    # and order-three factors each at a single shared label.
    for blocks in [1, 2, 3, 4]:
        n = 5 * blocks + 1
        f = list(range(n))
        g = list(range(n))
        for i in range(0, n - 1, 5):
            f[i : i + 4] = [i + 1, i + 2, i + 3, i]
            g[i + 3 : i + 6] = [i + 4, i + 5, i + 3]
        L = mul(f, g)
        assert len(cyc(L)) == 1
        names = cyc(L)[0]
        f = tuple(names.index(f[i]) for i in names)
        g = mul(inv(f), order(n))
        pairs = [(), (tuple(rng.sample(range(n), 2)),)]
        for pair in pairs:
            b = swap(n, pair)
            tests.append((f, compose(inv(g), inv(b), g), b))
    f = (1, 2, 3, 0, 4, 5)
    g = mul(inv(f), order(6))
    for p in [((0, 5), (1, 4)), ((0, 5), (2, 4)), ((1, 5), (2, 4))]:
        b = swap(6, p)
        tests.append((f, compose(inv(g), inv(b), g), b))
    integral = responses = 0
    for f, a, b in tests:
        words = check_substitution(f, a, b)
        g = mul(inv(f), order(len(f)))
        if all(4 % len(c) == 0 for c in cyc(f)) and all(
            3 % len(c) == 0 for c in cyc(g)
        ):
            integral += check_response(f, g, b, words)
            responses += 1
    assert integral >= 3
    print(
        f"{len(tests)} turn, recovery and free-word checks. {responses} fourth/third tests, {integral} integral responses."
    )


if __name__ == "__main__":
    main()
