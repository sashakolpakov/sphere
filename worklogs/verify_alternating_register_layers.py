"""Check the four-slot layers, both seam orders and noncommuting products."""

from itertools import product


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def multiply(p, q):
    return tuple(p[i] for i in q)


def cycles(p):
    todo = set(range(len(p)))
    parts = []
    while todo:
        i = min(todo)
        row = []
        while i in todo:
            todo.remove(i)
            row.append(i)
            i = p[i]
        assert row[0] == i
        parts.append(row)
    return parts


def omissions(p, offset):
    which = {}
    for row in cycles(p):
        for i in row:
            which[i] = row[offset % len(row)]
    return tuple(which[i] for i in range(len(p)))


def next_hit(p, i, target):
    j = p[i]
    while j not in target:
        j = p[j]
    return j


def reduce_word(letters):
    stack = []
    for x in letters:
        if stack and stack[-1] == -x:
            stack.pop()
        else:
            stack.append(x)
    return stack


def check(bs, gs, offset):
    h = len(bs)
    m = len(bs[0])
    k = 4 * m
    n = 2 * h * k
    s_inv = tuple((i - 1) % m for i in range(m))
    actions = [multiply(s_inv, inverse(g)) for g in gs]
    ds = [multiply(inverse(b), s_inv) for b in bs]
    u = list(range(n))
    table = [0] * n
    bases = []
    for j, (a, b, g) in enumerate(zip(actions, bs, gs, strict=True)):
        left = multiply(inverse(bs[j - 1]), a)
        right = multiply(inverse(b), a)
        assert len(cycles(a)) == len(cycles(ds[j])) == 1
        assert len(cycles(left)) + len(cycles(g)) == m + 1
        assert len(cycles(right)) + len(cycles(b)) == m + 1
        w = 2 * j * k
        v = w + k
        bg = omissions(g, offset + j)
        bb = omissions(b, offset - j)
        prev = omissions(bs[j - 1], offset - (j - 1) % h)
        x = tuple(w + i for i in omissions(left, 0))
        y = tuple(v + i for i in omissions(right, 0))
        bases.append((x, y, bg, bb))
        for i in range(m):
            if i != bg[i]:
                p, q = w + 4 * i, w + 4 * a[i] + 3
                u[p], u[q] = q, p
            if i != bb[i]:
                p, q = v + 4 * i + 1, v + 4 * b[i] + 2
                u[p], u[q] = q, p
            table[w + 4 * i : w + 4 * i + 4] = [
                x[i],
                x[i],
                x[prev[i]],
                x[bg[inverse(a)[i]]],
            ]
            table[v + 4 * i : v + 4 * i + 4] = [
                y[bg[i]],
                y[bb[i]],
                y[inverse(b)[i]],
                y[inverse(b)[i]],
            ]

    c_inv = tuple((i - 1) % n for i in range(n))
    cut = tuple(i - 1 if i % k else i + k - 1 for i in range(n))
    rho = tuple((i + k) % n for i in range(n))
    shifted = multiply(rho, multiply(u, inverse(rho)))
    f0 = multiply(shifted, cut)
    f = multiply(shifted, c_inv)
    delta0 = multiply(f0, u)
    delta = multiply(f, u)
    assert len(cycles(f0)) == 2 * h
    assert len(cycles(f)) == 1
    assert len(cycles(delta)) + len(cycles(u)) == n + 1
    for group in cycles(delta0):
        assert len({table[i] for i in group}) == 1
    assert len(set(table)) == len(cycles(delta0))
    seam = {names[bg[0]] for x, y, bg, _ in bases for names in (x, y)}
    d = [1 if t in seam else t + 2 for t in table]
    for group in cycles(delta):
        assert len({d[i] for i in group}) == 1
    assert len(set(d)) == len(cycles(delta))
    for j, (a, b) in enumerate(zip(actions, bs, strict=True)):
        x, y, bg, bb = bases[j]
        w = 2 * j * k
        v = w + k
        wide = {w + 4 * i + t for i in range(m) for t in [0, 3]}
        narrow = {v + 4 * i + t for i in range(m) for t in [1, 2]}
        for i in range(m):
            assert next_hit(f0, w + 4 * i, wide) == w + 4 * s_inv[i] + 3
            assert next_hit(f0, w + 4 * bs[j - 1][i] + 3, wide) == w + 4 * i
            assert next_hit(f0, v + 4 * i + 2, narrow) == v + 4 * i + 1
            assert next_hit(f0, v + 4 * i + 1, narrow) == v + 4 * a[i] + 2
            if i != bg[i]:
                p = w + 4 * i
                q = u[p]
                assert (table[p], table[rho[q]]) == (x[i], y[i])
                assert (table[q], table[rho[p]]) == (x[bg[i]], y[bg[i]])
            if i != bb[i]:
                p = v + 4 * i + 1
                q = u[p]
                z = bases[(j + 1) % h][0]
                assert (table[p], table[rho[q]]) == (y[bb[i]], z[bb[i]])
                assert (table[q], table[rho[p]]) == (y[i], z[i])
        # Read the actual primitive path rho, sigma inverse, ... , rho.
        slope = []
        pos = v
        for _ in range(k):
            slope.extend((d[u[pos]], -d[(pos - 1) % n]))
            pos = (pos - 1) % n
        slope.append(d[u[pos]])
        compact = [1]
        values = [1 if name in seam else name + 2 for name in x]
        for i in reversed(range(m)):
            j0 = inverse(a)[i]
            compact.extend((-values[bg[j0]], values[j0], -values[i], values[bg[i]]))
        assert reduce_word(slope) == reduce_word(compact)


def main():
    examples = [
        (((0,),), ((0,),)),
        (((0, 2, 3, 1), (1, 2, 0, 3)), ((0, 2, 3, 1), (2, 3, 0, 1))),
        (((0, 1, 3, 4, 2), (0, 2, 3, 1, 4)), ((0, 1, 3, 4, 2), (0, 3, 4, 1, 2))),
    ]
    total = 0
    for (bs, gs), width, offset in product(examples, (1, 2, 3, 4), range(5)):
        check(
            tuple(bs[i % len(bs)] for i in range(width)),
            tuple(gs[i % len(gs)] for i in range(width)),
            offset,
        )
        total += 1
    print("Layer actions, omissions and exact words checked", total)


if __name__ == "__main__":
    main()
