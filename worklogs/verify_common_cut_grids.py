"""Direct cycle, signed row and splice checks for common cut grids."""

from itertools import pairwise


def mul(p, q):
    return tuple(p[i] for i in q)


def inv(p):
    out = [None] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def rotate(order):
    out = [None] * len(order)
    for i, j in pairwise(order + order[:1]):
        out[i] = j
    return tuple(out)


def walk(p, start):
    result = [start]
    while p[result[-1]] != start:
        result.append(p[result[-1]])
    return result


def parts(*perms):
    seen = set()
    result = []
    for i in range(len(perms[0])):
        if i in seen:
            continue
        queue = [i]
        seen.add(i)
        for j in queue:
            for p in perms:
                if p[j] not in seen:
                    seen.add(p[j])
                    queue.append(p[j])
        result.append(queue)
    return result


def check(a, x, y):
    d = mul(a, y)
    ax, dx = mul(a, x), mul(d, x)
    assert sum(len(parts(p)) for p in (a, ax, d, dx)) == len(a) + 4
    for p, q in ((a, x), (d, x), (a, d), (ax, dx)):
        assert len(parts(p, q)) == 1

    # Free reduction leaves only equalities of letters, even after splicing.
    links = [set() for _ in parts(x)]
    for s, t in parts(y):
        row = []
        for i, sign in zip((s, a[s], t, a[t]), (1, -1, 1, -1)):
            letter = sign * (1 + i // 2)
            if row and row[-1] == -letter:
                row.pop()
            else:
                row.append(letter)
        while row and row[0] == -row[-1]:
            row = row[1:-1]
        if row:
            u, v = row
            assert u * v < 0
            u, v = abs(u) - 1, abs(v) - 1
            links[u].add(v)
            links[v].add(u)
    reached = {0}
    queue = [0]
    for i in queue:
        queue.extend(links[i] - reached)
        reached.update(links[i])
    assert len(reached) == len(links)


def verify_splice(a, x, y, x0, cuts, z, block):
    # Use the dual on the second input, with all d sites inserted in its order.
    def join(p, q):
        return p + tuple(n + i for i in q)

    n = len(a)
    d = mul(a, y)
    w = list(range(2 * n))
    for t, i in enumerate(cuts):
        w[i] = n + i
        w[n + i] = cuts[t - 1]
    new = mul(w, join(a, d))
    check(new, join(x, x), join(y, y))
    order = mul(join(x0, z), new)
    expected = []
    for i in walk(mul(x0, a), 0):
        expected.extend(n + j for j in block.get(i, []))
        expected.append(i)
    assert len(expected) == 2 * n
    assert order == rotate(expected)


def test(rows, columns, color, marked):
    m = len(rows)
    r, pi = rotate(rows), rotate(columns)
    x = tuple(i ^ 1 for i in range(2 * m))
    y = [None] * (2 * m)
    for i in rows:
        y[2 * i] = 2 * pi[i] + 1
        y[2 * pi[i] + 1] = 2 * i
    y = tuple(y)
    assert len(parts(x, y)) == 1
    order = [s for i in rows for s in (2 * i + 1, 2 * i)]
    for b in (0, 1):
        stack = []
        for s in order:
            if color[(s if s % 2 else y[s]) // 2] != b:
                continue
            if stack and stack[-1] == y[s]:
                stack.pop()
            else:
                stack.append(s)
        assert not stack

    z = tuple(x[i] if color[i // 2] else i for i in range(2 * m))
    # Build D by deleting the colour-one d sites from the complete order.
    d = mul(z, rotate(order))
    a, f = mul(d, y), mul(x, d)
    check(a, x, y)
    sigma = mul(r, inv(pi))
    assert len(parts(x, mul(mul(a, y), inv(a)))) == len(parts(sigma))
    reps = set()
    for cycle in parts(sigma):
        choices = marked.intersection(cycle)
        assert len(choices) <= 1
        reps.add(next(iter(choices), cycle[-1]))
    x0 = tuple(z[i] ^ int(i // 2 in reps) for i in range(2 * m))
    b = mul(x0, a)
    assert len(parts(b)) == 1
    assert sum(i != j for i, j in enumerate(x0)) == 2 * (len(parts(a)) - 1)
    assert [i // 2 for i in walk(b, 2 * columns[0]) if i % 2 == 0] == columns

    for p in (d, f):
        assert [i // 2 for i in walk(p, 2 * rows[0]) if i % 2 == 0] == rows
    h = [2 * i + 1 - color[i] for i in range(m)]
    assert set(walk(d, h[0])).intersection(walk(mul(d, x), h[0])) == set(h)
    for p in (d, mul(d, x)):
        sites = set(h)
        assert [i for i in walk(p, h[rows[0]]) if i in sites] == [h[i] for i in rows]
    starts = {x0[h[i]]: i for i in rows}
    expanded = []
    for j in columns:
        if j in reps:
            cycle = walk(sigma, j)
            expanded.extend(cycle[1:] + [j])
    cut_order = walk(b, x0[h[expanded[0]]])
    assert [starts[i] for i in cut_order if i in starts] == expanded

    if marked:
        cuts = [h[i] for i in rows if i in marked]
        assert all(x0[h[i]] == 2 * i and h[i] == 2 * i + 1 for i in marked)
        assert [j for j in expanded if j in marked] == [
            j for j in columns if j in marked
        ]
        blocks = {}
        second = mul(z, d)
        limits = {z[i] for i in cuts}
        for i in cuts:
            seq = [z[i]]
            while second[seq[-1]] not in limits:
                seq.append(second[seq[-1]])
            assert {x[j] for j in seq} == set(seq)
            blocks[x0[i]] = seq
        verify_splice(a, x, y, x0, cuts, z, blocks)


def grid(h):
    k = 2 * h
    snake = [(u, v if u % 2 == 0 else k - 1 - v) for u in range(k) for v in range(k)]
    rows = [k * u + v for u, v in snake]
    columns = [k * v + u for u, v in snake]
    color = [None] * (k * k)
    for i, j in pairwise(columns + columns[:1]):
        color[j] = 1 if i // k == j // k else min(i, j) // k % 2
    marks = {k * u + v for u in range(1, k, 2) for v in range(0, k, 2)}
    assert len(marks) == h * h
    test(rows, columns, color, marks)


if __name__ == "__main__":
    for m in range(1, 13):
        order = list(range(m))
        test(order, order, [i % 2 for i in order], set())
    for h in range(1, 13):
        grid(h)
    print(
        "Common orders, actual cuts, signed rows and dual splices checked through h=12."
    )
