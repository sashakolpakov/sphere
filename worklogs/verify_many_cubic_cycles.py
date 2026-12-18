"""Trace both seven-residue returns and the surviving cubic labels."""

from verify_imprimitive_quartic_factors import clock, cycles, lift, planar
from verify_opposite_quartic_conjugations import chain
from verify_quartic_rail_equation import inv
from verify_schreier_fibre_forests import ct

B = [1, 2, 3, 5, 4, 0, 6]
F = [1, 0, 6, 4, 3, 5, 2]
D = [6, 1, 2, 3, 5, 4, 0]
H = [2, 1, 0, 3, 4, 6, 5]
Q = [1, 6, 5, 2, 4, 3, 0]
P = [0, 5, 4, 1, 6, 3, 2]
WORD = "qBfbhqBfbFbQBFbqBfBFbQpqBfbhqdPHBFbQp"


def reduce_cubes(w):
    stack = []
    for c in w:
        if stack and stack[-1] == c.swapcase():
            stack.pop()
        elif stack and c in "pqPQ" and stack[-1] == c:
            stack[-1] = c.swapcase()
        else:
            stack.append(c)
    return "".join(stack)


def cyclic(w):
    w = reduce_cubes(w)
    while len(w) > 1 and w[-1].lower() == w[0].lower():
        w = reduce_cubes(w[1:] + w[0])
    return w


def multiply(*actions):
    p = list(range(7))
    w = [""] * 7
    for g, x in actions:
        w = [reduce_cubes(w[i] + x[p[i]]) for i in range(7)]
        p = chain(p, g)
    return p, w


def undo(action):
    p, x = action
    v = inv(p)
    return v, [x[i][::-1].swapcase() for i in v]


def symbolic():
    # First table. X=q u, W=b X, M=b X b^-1.
    aa = "qBfbFbqBfBFbQ"
    x = "qBfb"
    w = "b" + x
    z = (w + x)[::-1].swapcase()
    v = (aa + x)[::-1].swapcase()
    pt = [0, 2, 4, 6, 1, 3, 5], ["p", aa, x, z, v, w, "b" + x + "B"]
    kt = [2, 1, 5, 3, 4, 0, 6], ["", "", "B", "", "", "bd", ""]
    ht = [0, 1, 3, 6, 4, 5, 2], ["", "", "", "F", "", "", "fh"]
    tt = clock(7), [""] * 6 + ["fBFbQp"]
    u = multiply(undo(tt), ht)
    v = multiply(undo(tt), kt)
    d = multiply(undo(pt), u, pt)
    r, words = multiply(u, d, v, undo(d))
    assert ct(r) == 1
    result = cyclic("".join(words[i] for i in next(cycles(r))))
    assert len(result) == len(WORD) and WORD in result + result

    seed = {
        "b": (B, [""] * 7),
        "f": (F, [""] * 7),
        "q": (Q, ["q"] * 7),
        "p": (P, ["p"] + ["q"] * 6),
        "d": (D, [""] * 6 + ["j"]),
        "h": (H, ["", "", "i", "", "", "", ""]),
    }
    seed.update({a.upper(): undo(v) for a, v in seed.items()})
    r, words = multiply(*(seed[c] for c in WORD))
    assert list(cycles(r)) == [[0, 4, 2, 1, 6, 5, 3]]
    assert words == ["qiQ", "", "", "qjPIQp", "", "", "qpqi"]


def make_chain(r):
    m = 4 * r + 3
    q = list(range(m))
    a = q.copy()
    j = q.copy()
    order = []
    other = [0]
    for v in range(0, m, 4):
        q[v : v + 3] = [v + 2, v, v + 1]
        j[v : v + 2] = [v + 1, v]
        order.extend([v, v + 1])
        other.extend([v + 1, v + 2])
        if v < 4 * r:
            a[v + 2 : v + 5] = [v + 3, v + 4, v + 2]
            j[v + 2 : v + 4] = [v + 3, v + 2]
            order.append(v + 3)
            other.append(v + 3)
    order.extend(range(4 * r + 2, -1, -4))
    other.extend(range(4 * r, 0, -4))
    ell = chain(inv(q), a)
    assert list(cycles(ell)) == [order]
    h = chain(inv(q), j, q)
    u = chain(inv(ell), h)
    v = chain(inv(ell), j)
    d = chain(inv(a), u, a)
    assert list(cycles(chain(u, d, v, inv(d)))) == [other]
    q, a, j, h = [chain(order, p, inv(order)) for p in (q, a, j, h)]
    assert planar(inv(j)) and planar(inv(h))
    return q, a, j, h


def rows(p, q, d):
    return [
        (([p[i]] if i else []) + [p[p[i]]], [r, q[r]])
        for i, r in enumerate(chain(inv(d), q))
    ]


def check(r):
    q, a, j, h = make_chain(r)
    m = len(q)
    idle = list(range(m))
    b = lift(B, [idle] * 7)
    f = lift(F, [idle] * 7)
    d = lift(D, [idle] * 6 + [j])
    k = lift(H, [idle, idle, h] + [idle] * 4)
    y = lift(Q, [q] * 7)
    z = lift(P, [a] + [q] * 6)

    ell = clock(7 * m)
    u = chain(inv(b), f, b)
    t = chain(u, inv(f), ell)
    assert sorted(map(len, cycles(t))) == [1] * m + [3] * m + [3 * m]
    for x, v in [(b, d), (f, k)]:
        assert ct(x) + ct(v) + ct(chain(inv(v), inv(x), ell)) == 14 * m + 1
    assert z == chain(y, t) and z[0] == 0
    assert chain(z, z, z) == chain(y, y, y) == list(range(7 * m))
    assert chain(inv(y), inv(d), y) == chain(u, k, inv(u))
    data = dict(zip("bfqphd", [b, f, y, z, k, d]))
    assert (
        ct(chain(*(data[c] if c.islower() else inv(data[c.lower()]) for c in WORD)))
        == 1
    )

    big = rows(z, y, d)
    small = rows(a, q, j)
    indices = [
        (5, 3, 6, 0),
        (4, 6, 5, 3),
        (1, 5, 2, 5),
        (6, 2, 3, 2),
        (3, 1, 4, 4),
        (2, 4, 1, 6),
    ]
    for i, (left, right) in enumerate(big):
        x, s = divmod(i, 7)
        if not s:
            assert ([v // 7 for v in left], [v // 7 for v in right]) == small[x]
        else:
            assert tuple(v % 7 for v in left + right) == indices[s - 1]
            assert [v // 7 for v in left + right] == [q[x], q[q[x]]] * 2


if __name__ == "__main__":
    symbolic()
    for r in [0, 1, 2, 3, 7, 18, 101]:
        check(r)
    print("Both symbolic returns verified, with direct checks through 407 copies.")
