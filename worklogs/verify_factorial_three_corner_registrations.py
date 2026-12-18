"""Check the three-interior-corner array for a supplied partition of the f-pairs."""


def compose(left, right):
    return [left[i] for i in right]


def inverse(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return result


def cycles(p):
    unseen = set(range(len(p)))
    output = []
    while unseen:
        i = next(iter(unseen))
        cycle = []
        while i in unseen:
            unseen.remove(i)
            cycle.append(i)
            i = p[i]
        output.append(cycle)
    return output


def verify(triples):
    m = 6 * len(triples)
    assert sorted(i for block in triples for i in block) == list(range(m // 2))
    tau = [None] * m
    for a, b, c in triples:
        for i, j in [(a, b), (b, c), (c, a)]:
            tau[2 * i] = 2 * j
            tau[2 * j + 1] = 2 * i + 1
    index = lambda role, i: role * m + i
    p, q, u, registration = ([0] * (4 * m) for _ in range(4))
    for i in range(m):
        mate = i ^ 1
        e, l, r, mid = [index(role, i) for role in range(4)]
        p[e], p[l], p[r], p[mid] = l, e, index(3, mate), index(2, mate)
        q[e], q[r], q[l], q[mid] = r, e, index(3, mate), index(1, mate)
        u[e], u[l], u[r], u[mid] = (i + 1) % m, r, mid, l
        for role in range(4):
            registration[index(role, i)] = index(role, tau[i] if role else i)
    assert compose(registration, u) == compose(u, registration)
    minus = compose(registration, compose(q, inverse(registration)))
    h = compose(minus, p)
    x = compose(p, inverse(u))
    assert h == compose(p, minus)
    assert all(len(cycle) == 2 for cycle in cycles(h))
    assert compose(inverse(h), x) == compose(minus, inverse(u))
    assert compose(inverse(p), x) == inverse(u)
    for matching in (p, minus):
        assert all(len(cycle) == 2 for cycle in cycles(matching))
        rotation = compose(matching, inverse(u))
        assert len(cycles(rotation)) - 2 * m + len(cycles(u)) == 2
    for i in range(m):
        assert (p[i], h[i], minus[i]) == (index(1, i), index(3, tau[i] ^ 1), index(2, tau[i]))
    print('Verified', 4 * m, 'darts and', m, 'quadrilateral words.')


def verify_caps(partners, *, separate_banks=False):
    k = len(partners)
    assert sorted(partners) == list(range(k))
    m = 6 * k
    size = 4 * m + 4 * k
    p, q, u, registration = (list(range(size)) for _ in range(4))
    tau = list(range(m))

    def set_cycle(permutation, sites):
        for i, j in zip(sites, sites[1:] + sites[:1]):
            permutation[i] = j

    outer = []
    if separate_banks:
        for offsets in ((0, 1), (2, 4, 5, 3)):
            for j in range(k):
                outer.extend(6 * j + a for a in offsets)
    else:
        for j in range(k):
            outer.extend(6 * j + a for a in (0, 1, 2, 4, 5, 3))
    set_cycle(u, outer)
    for i, j in enumerate(partners):
        d, b, c = 6 * i, 6 * j + 2, 6 * j + 4
        set_cycle(tau, [d, b, c])
        set_cycle(tau, [d + 1, c + 1, b + 1])
    for i in range(m):
        set_cycle(p, [i, m + i])
        set_cycle(p, [2 * m + i, 3 * m + (i ^ 1)])
        set_cycle(q, [i, 2 * m + i])
        set_cycle(q, [m + i, 3 * m + (i ^ 1)])
        set_cycle(u, [m + i, 2 * m + i, 3 * m + i])
        for role in (1, 2, 3):
            registration[role * m + i] = role * m + tau[i]
    minus = compose(registration, compose(q, inverse(registration)))
    for j in range(k):
        b, e1, e2, e3 = range(4 * m + 4 * j, 4 * m + 4 * j + 4)
        start, end = 6 * j + 2, 6 * j + 4
        assert u[start] == end and u[m + end] == 2 * m + end
        u[start], u[e2], u[e3], u[e1] = e2, e3, e1, end
        u[m + end], u[b] = b, 2 * m + end
        set_cycle(p, [b, e1])
        set_cycle(p, [e2, e3])
        set_cycle(minus, [b, e2])
        set_cycle(minus, [e1, e3])
    assert compose(p, minus) == compose(minus, p)
    assert all(len(cycle) == 2 for cycle in cycles(compose(p, minus)))
    cusps = cycles(u)
    exterior = next(set(cycle) for cycle in cusps if len(cycle) == 9 * k)
    for y in (p, minus):
        assert len(cycles(compose(y, inverse(u)))) - size // 2 + len(cusps) == 2
    for j in range(k):
        b = 4 * m + 4 * j
        square = [b, p[b], minus[p[b]], minus[b]]
        assert len(set(square) & exterior) == 3
        assert any(b in cycle and m + 6 * j + 4 in cycle for cycle in cusps)
    print('Verified', k, 'independent caps on', size, 'darts.')
    return p, minus, u


if __name__ == '__main__':
    verify([(0, 1, 2)])
    verify([(0, 4, 1), (3, 2, 5)])
    verify_caps([0])
    verify_caps([2, 0, 4, 1, 3])
