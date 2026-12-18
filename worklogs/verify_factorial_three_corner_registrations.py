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


if __name__ == '__main__':
    verify([(0, 1, 2)])
    verify([(0, 4, 1), (3, 2, 5)])
