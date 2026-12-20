"""Check the six-column example, using free words for the lift identities."""

from verify_boundary_swap import inverse, multiply
from verify_primitive_dihedral_walk import cyclic_order


def cycles(p):
    remaining = set(range(len(p)))
    while remaining:
        u = min(remaining)
        orbit = []
        while u in remaining:
            orbit.append(u)
            remaining.remove(u)
            u = p[u]
        assert u == orbit[0]
        yield orbit


def permutation(n, *cycles):
    out = list(range(n))
    for c in cycles:
        for i, j in zip(c, c[1:] + c[:1], strict=True):
            out[i] = j
    assert len(set(out)) == n
    return tuple(out)


def compose(*maps):
    out = maps[-1]
    for p in maps[-2::-1]:
        out = tuple(p[i] for i in out)
    return out


def full(p):
    return len(list(cycles(p))) == 1


def noncrossing(order, match):
    stack = []
    for u in order:
        if stack and stack[-1] == match[u]:
            stack.pop()
        else:
            stack.append(u)
    return not stack


def lifted(p, g=None):
    if g is None:
        return [(v, ()) for v in p]
    return [(v, multiply(g[u], inverse(g[v]))) for u, v in enumerate(p)]


def product(*lifts):
    out = lifts[-1]
    for p in lifts[-2::-1]:
        out = [(p[i][0], multiply(word, p[i][1])) for i, word in out]
    return out


def check_lifts(y, even, odd, a, m_pair, s, j):
    m = len(y)
    ids = range(m)
    # Independent free letters at column 1, before even imposing A.
    g = [(u + 1,) for u in range(2 * m)]
    x, z = [g[even(i)] for i in ids], [g[odd(i)] for i in ids]
    la, lm, ls, lj = lifted(a, g), lifted(m_pair), lifted(s), lifted(j, g)
    l = product(la, lm)
    d = product(lj, ls, lj, ls, lj, lm)
    xi = [multiply(x[i], inverse(z[(-2 - i) % m])) for i in ids]
    w = [multiply(inverse(x[i]), x[-1 - i]) for i in ids]
    delta = [multiply(w[i], w[y[i]], w[y[y[i]]]) for i in ids]
    h = [multiply(x[i], delta[i], inverse(x[i])) for i in ids]
    for i in ids:
        assert l[even(i)] == (even(i - 1), inverse(xi[i - 1]))
        assert l[odd(i)] == (odd(i - 1), xi[-1 - i])
        assert d[odd(i)] == (even(i), h[i])
        assert d[even(i)] == (
            odd(i + 3),
            multiply(
                *(
                    f
                    for k in (i, i + 2, i + 4)
                    for f in (z[(-1 - k) % m], inverse(z[(k - 1) % m]))
                )
            ),
        )
        assert delta[y[i]] == multiply(inverse(w[i]), delta[i], w[i])
        assert delta[y[-1 - i]] == inverse(delta[i])

    # Both sides after conjugation and multiplication by the indicated factors.
    lb = product(lj, la, lj)
    lz = product(lj, lm, lj)
    ln, lk = product(lz, lj, lz), product(lz, ls, lz)
    lo, lc = product(lk, lz, lk), product(lk, lb, lk)
    assert product(lj, lk, lo, lk, lb, lj) == product(lm, la)
    assert product(lj, lk, lc, ln, lc, ln, lc, lk, lb, lj) == product(l, d, l, d)


def check_rotations(links, vertices):
    rotate = {}
    for u in range(vertices):
        ports = sorted(k for x, k in links if x == u)
        assert ports
        for a, b in zip(ports, ports[1:] + ports[:1], strict=True):
            rotate[u, a] = u, b
    unseen = set(rotate)
    pending = [min(unseen)]
    while pending:
        a = pending.pop()
        if a in unseen:
            unseen.remove(a)
            pending.extend([rotate[a], links[a]])
    assert not unseen
    unseen = set(rotate)
    faces = 0
    while unseen:
        faces += 1
        a = min(unseen)
        while a in unseen:
            unseen.remove(a)
            a = rotate[links[a]]
    assert vertices - len(rotate) // 2 + faces == 2


def check_square_system(m, unit, span):
    rows = [{} for _ in range(2 * m)]
    columns = [{} for _ in range(6)]
    words = []

    def edge(i, j):
        return 6 * i + j + 1

    for i in range(5):
        for left, right, t, p in (
            (i, i + 1, 1 + 2 * (i % 2), unit[i]),
            (max(0, i - 1), min(5, i + 2), 2 * (i % 2), span[i]),
        ):
            for u, v in enumerate(p):
                if u >= v:
                    continue
                for links, a, b in (
                    (rows[u], left, right),
                    (rows[v], left, right),
                    (columns[left], u, v),
                    (columns[right], u, v),
                ):
                    assert (a, t) not in links and (b, t) not in links
                    links[a, t], links[b, t] = (b, t), (a, t)
                words.append(
                    (edge(u, left), -edge(v, left), edge(v, right), -edge(u, right))
                )
    assert len(words) == 10 * m - 4
    for links in rows:
        check_rotations(links, 6)
    for links in columns:
        check_rotations(links, 2 * m)
    words.extend((edge(i, 0),) for i in range(2 * m))
    words.extend((edge(0, j),) for j in range(1, 6))
    return words


def check_lists_and_group(y, p):
    m = len(y)
    ids = range(m)

    def d(i):
        return (-2 - i) % m

    def symbol(i):
        c = {i, y[i], y[y[i]]}
        reverse = {m - 1 - k for k in c}
        return [] if c == reverse else [m + min(c | reverse)]

    lists = list(cycles(p))
    for i in ids:
        if i <= d(i):
            lists.append([i, d(i)] + symbol(i) + symbol(d(i)))
    while any(lists):
        forced = {w[0] for w in lists if len(w) == 1}
        assert forced
        lists = [[a for a in w if a not in forced] for w in lists]

    rels = [(1,)]
    for i in ids:
        rels.extend([(i + 1, -d(i) - 1), (i + 1, -p[i] - 1)])
        rels.append(tuple(a for j in (i, y[i], y[y[i]]) for a in (-j - 1, m - j)))
    assert cyclic_order(set(range(1, m + 1)), rels) == 1


def check_recovery(y, p):
    # Reconstruct a scrambled second list with no triangle markings.
    m = len(y)
    true = tuple((2 * i + 3) % m for i in range(m))
    d = tuple((-2 - i) % m for i in range(m))

    def rename(mapping):
        result = [None] * m
        for i, j in enumerate(mapping):
            result[true[i]] = true[j]
        return result

    d2, p2, q = map(rename, (d, p, y[1:] + y[:1]))
    assert compose(d2, q, d2, q) == tuple(range(m))
    matches = {}
    reverse = {}

    def add(i, j):
        assert matches.setdefault(i, j) == j and reverse.setdefault(j, i) == i

    add(m - 1, next(i for i, j in enumerate(d2) if i == j))
    while True:
        size = len(matches)
        for i, j in list(matches.items()):
            add(d[i], d2[j])
            add(p[i], p2[j])
        for i in range(m):
            # Start just after a missing inverse crossing, or just
            # before the T^-1 preceding a missing forward crossing.
            for direction in (1, -1):
                x = i
                for step in range(3):
                    t = (x - direction) % m
                    if t not in matches:
                        break
                    u = q[matches[t]] if direction == 1 else q.index(matches[t])
                    if step == 2:
                        add(i, u)
                    elif u not in reverse:
                        break
                    else:
                        x = reverse[u]
        if size == len(matches):
            break
    assert matches == dict(enumerate(true))


def check(y, p, example=False):
    m = len(y)
    ids = range(m)

    def even(i):
        return 2 * (i % m)

    def odd(i):
        return (2 * i + 3) % (2 * m)

    def swap(f):
        return permutation(2 * m, *[(even(i), odd(f(i))) for i in ids])

    def separate(f, g):
        out = [None] * (2 * m)
        for i in ids:
            out[even(i)], out[odd(i)] = even(f(i)), odd(g(i))
        return tuple(out)

    assert all(y[y[y[i]]] == i and y[-1 - y[i]] == m - 1 - i for i in ids)
    a = swap(lambda i: -2 - i)
    m_pair = swap(lambda i: -1 - i)
    s = separate(lambda i: -1 - i, lambda i: -4 - i)
    j = separate(lambda i: y[-1 - i], lambda i: -2 - i)
    z = compose(j, m_pair, j)
    n, k = compose(z, j, z), compose(z, s, z)
    o, b = compose(k, z, k), compose(j, a, j)
    assert m_pair == compose(a, s, a, s, a)
    assert b == compose(k, a, k)
    assert o == compose(a, n, a, n, a)
    assert all(
        full(compose(later, earlier))
        for later, earlier in ((j, a), (z, j), (k, z), (a, k), (a, n))
    )
    check_lifts(y, even, odd, a, m_pair, s, j)
    new_a = swap(lambda i: p[i])
    for order, progress in (
        (compose(m_pair, s), lambda i: (i + 3) % m),
        (compose(b, j), lambda i: y[(i + 1) % m]),
    ):
        assert all(
            order[even(i)] == odd(i) and order[odd(i)] == even(progress(i)) for i in ids
        )
        assert full(order) and noncrossing(next(cycles(order)), new_a)
    words = check_square_system(m, [new_a, j, z, k, a], [m_pair, s, b, n, o])
    if example:
        check_lists_and_group(y, p)
        check_recovery(y, p)
        assert cyclic_order(set(range(1, 12 * m + 1)), words) == 1


if __name__ == "__main__":
    for m in (5, 7, 11):
        check(tuple(range(m)), tuple(range(m)))
    check(
        permutation(13, (0, 3, 11), (1, 9, 12), (2, 4, 7), (5, 8, 10)),
        permutation(13, (0, 3), (2, 12, 8), (7, 10)),
        example=True,
    )
    print("Verified six-column rotations, lifts, list test and both groups at m=13.")
