"""Noncrossing charts and the six-row lift over arbitrary finite groups."""

from itertools import permutations, product
from random import Random

from verify_cubic_involution_tree import defect
from verify_involution_tree_erasure import plane
from verify_residue_complements import clock, cycles, from_cycles, inv, mul
from verify_three_letter_square_root import c


def nc(seq, pairs):
    dual = {x: y for p in pairs for x, y in (p, p[::-1])}
    assert set(dual) == set(seq) and len(dual) == 2 * len(pairs)
    stack = []
    for x in seq:
        if stack and stack[-1] == dual[x]:
            stack.pop()
        else:
            stack.append(x)
    return not stack


def charts(q, l, e):
    I = range(len(q))
    first = nc(
        [(j, i) for i in I for j in (5, 6, 7, 8, 11, 3)],
        [
            p
            for i in I
            for p in (((5, i), (8, q[i])), ((6, i), (7, q[i])), ((3, i), (11, l[i])))
        ],
    )
    second = nc(
        [
            j
            for i in I
            for j in ((10, i), (8, i), (3, i), (11, e[i]), (5, e[i]), (2, e[i]))
        ],
        [
            p
            for i in I
            for p in (((2, i), (10, i)), ((3, i), (11, e[i])), ((5, i), (8, inv(e)[i])))
        ],
    )
    return first, second


def encode(q, l, e, t):
    m = len(t)
    I = range(m)
    assert mul(q, inv(t), inv(t), inv(t), l, t, t, t, e) == t
    u = mul(t, t)
    v = mul(t, t, t, inv(q))
    w = mul(inv(t), inv(l))
    assert w == mul(u, inv(mul(v, t, inv(e))))

    def rooted(big, small):
        return from_cycles(
            [[12 * i + j for i in I for j in big]]
            + [[12 * i + j for j in r] for r in small for i in I]
        )

    a = rooted((0, 1, 2, 3), [(4, 5, 6), (7, 8, 9), (10, 11)])
    b = rooted((0, 6), [(1, 7, 11, 5), (2, 9), (3, 4, 10, 8)])
    pairs = [(0, 4, u), (1, 9, v), (2, 10, w), (3, 11, mul(w, l)), (5, 8, t), (6, 7, t)]
    k = from_cycles([(12 * i + j, 12 * g[i] + h) for j, h, g in pairs for i in I])
    assert tuple(k[12 * i + 6] // 12 for i in I) == t
    plane(a, b)
    assert c(a) + c(b) == 6 * m + 2
    flags = charts(q, l, e)
    assert flags == (c(mul(a, k)) == 3 * m + 1, c(mul(b, k)) == 3 * m + 1)
    if not all(flags):
        return None
    plane(a, k)
    plane(b, k)
    return a, b, k


def check(a, b, k, q, l, t, rng, connected=False):
    m = len(t)
    I = range(m)
    la, lb = [{x: j for j, row in enumerate(cycles(g)) for x in row} for g in (a, b)]
    coords = [(la[i], lb[i]) for i in range(len(a))]
    assert coords.count((0, 0)) == m
    assert len(set(coords)) == 11 * m + 1
    old = []
    graph = {j: set() for j in range(1, 6 * m + 1)}
    for i, j in cycles(k):
        assert la[i] != la[j] and lb[i] != lb[j]
        row = [x for x in (la[i], la[j]) if x] + [
            3 * m + x for x in (lb[i], lb[j]) if x
        ]
        old.append([x - 1 for x in row])
        for x in row:
            graph[x].update(row)
    it = inv(t)
    it2 = mul(it, it)
    il = inv(l)
    iv = mul(q, it, it, it)
    iw = mul(it, il)
    rows = [[j, it[j], it2[j], iv[j], il[j], it[il[j]], it2[il[j]]] for j in I]
    assert defect(6 * m, old) == defect(m, rows)
    if connected:
        queue = [1]
        for i in queue:
            queue.extend(graph[i].difference(queue))
        assert len(queue) == 6 * m and defect(m, rows) == 0

    unit = (0, 1, 2)
    group = list(permutations(unit))
    # Also check arbitrary noncommuting inputs of the remaining letters.
    vectors = (
        product(group, repeat=m)
        if m <= 2
        else [[rng.choice(group) for _ in I] for _ in range(3)]
    )
    u = mul(t, t)
    for z in vectors:
        cs = [mul(z[i], z[it[i]]) for i in I]
        ds = [mul(cs[i], z[it2[i]]) for i in I]
        xs = [inv(x) for x in cs]
        ys = [inv(x) for x in ds]
        ws = [mul(cs[il[j]], inv(z[iw[j]])) for j in mul(l, t)]
        bs = [ds[il[j]] for j in I]
        assert all(mul(xs[u[i]], cs[u[i]]) == unit for i in I)

        def letters(i, z=z, cs=cs, bs=bs, xs=xs, ys=ys, ws=ws):
            p, j = divmod(i, 12)
            return (
                unit,
                unit,
                unit,
                unit,
                xs[p],
                xs[p],
                xs[p],
                ys[p],
                ys[p],
                ys[p],
                ws[p],
                ws[p],
            )[j], (
                unit,
                z[p],
                bs[p],
                cs[p],
                cs[p],
                z[p],
                unit,
                z[p],
                cs[p],
                bs[p],
                cs[p],
                z[p],
            )[j]

        for i, j in cycles(k):
            if i % 12 > j % 12:
                i, j = j, i
            truth = mul(*letters(i)) == mul(*letters(j))
            if i % 12 == 1:
                index = j // 12
                assert truth == (mul(ds[index], z[iv[index]]) == ds[il[index]])
            else:
                assert truth


def order_seven(t, e, l):
    m = len(t)
    I = tuple(range(m))
    p = mul(t, inv(e))
    x = mul(t, t, t, t)
    r = mul(p, x)
    assert mul(x, t, t, t) == I and mul(p, p) == I
    assert mul(r, l) == x and mul(r, r) == mul(e, l)

    def add(*args):
        return [sum(z) for z in zip(*args, strict=True)]

    def sub(a, b):
        return [x - y for x, y in zip(a, b, strict=True)]

    def apply(a, v):
        return [v[i] for i in a]

    def op(v):
        h = add(*(apply(g, v) for g in (t, mul(t, t), mul(t, t, t))))
        return add(v, sub(h, apply(p, h)))

    for j in I:
        v = [int(i == j) for i in I]
        w = v
        total = v
        for _ in range(6):
            w = apply(x, w)
            total = add(total, w)
        assert op(add(v, apply(x, v))) == add(
            v, apply(p, apply(x, v)), sub(total, apply(p, total))
        )
    even = sum(len(y) % 2 == 0 for y in cycles(r))
    assert c(r) + c(l) + c(x) == m + 1 - even + c(x)
    if even <= c(x):
        plane(r, inv(l))


def main():
    rng = Random(2474)
    for m in range(1, 41):
        t = clock(m)
        q = tuple(range(m))
        check(*encode(q, t, q, t), q, t, t, rng, True)
    print("Verified connected cyclic lifts through 40 copies")
    valid = 0
    for _ in range(360):
        m = rng.randrange(2, 6)
        t, q, e = (tuple(rng.sample(range(m), m)) for _ in range(3))
        l = mul(t, t, t, inv(q), t, inv(e), inv(t), inv(t), inv(t))
        data = encode(q, l, e, t)
        if data is not None:
            check(*data, q, l, t, rng)
            valid += 1
    assert valid > 0
    print(
        "Tested 360 arbitrary transports including", valid, "jointly noncrossing lifts"
    )
    m = 7
    e = clock(m)
    I = tuple(range(m))
    valid = 0
    for t in permutations(I):
        p = mul(t, inv(e))
        l = mul(t, t, t, p, inv(t), inv(t), inv(t))
        if mul(p, p) != I or c(t) != 1 or not all(charts(I, l, e)):
            continue
        order_seven(t, e, l)
        valid += 1
    assert valid
    print("Checked the order-seven operator on", valid, "seven-cycle inputs")


if __name__ == "__main__":
    main()
