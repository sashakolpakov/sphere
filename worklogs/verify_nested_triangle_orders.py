"""Verify nested six-column inputs and the repeated roles in their two orders."""

from itertools import permutations
from random import Random

from verify_six_column_triangle_returns import compose, full, permutation


def packet_order(pi):
    return [
        2 + 12 * (pi[j] if 4 <= s <= 6 else j) + s
        for j in range(len(pi))
        for s in range(12)
    ] + [2 + 12 * len(pi)]


def positions(order):
    return {u: i for i, u in enumerate(order)}


def check(p, *, extra=False):
    k = len(p) + 2
    assert p[0] == 2 and p[-1] == k - 1 and sorted(p) == list(range(2, k))
    m = 6 * k + 1
    o = m // 2
    c = tuple((i + 1) % m for i in range(m))
    star = tuple(reversed(range(m)))
    a = list(range(k))
    b = list(range(2 * k + 1, k + 1, -1))
    u = [k, k + 1] + [0] * (k - 2)
    for j, i in enumerate(p):
        u[i] = 2 * k + 2 + j
    triangles = list(zip(a, b, u, strict=True))
    opposite = [(star[i], star[l], star[j]) for i, j, l in triangles]
    y = permutation(m, *triangles, *opposite)
    t = compose(y, y, c)
    r = compose(y, y, star)
    d = tuple(star[(j + 1) % m] for j in range(m))
    assert compose(y, t) == c
    assert compose(t, d) == r and compose(r, y, r) == compose(y, y)
    assert compose(r, t, r, t) == tuple(range(m))
    assert full(t) and full(compose(y, c))
    if extra:
        assert full(compose(c, t, t))

    first = [u[0], b[1], a[0], u[1], a[-1], b[0]]
    first.extend(s for i in p for s in (b[i], a[i - 1], u[i]))
    traversal = first + [o] + [r[i] for i in reversed(first)]
    assert permutation(m, traversal) == t
    second = [b[0]] + [s for i in p[:-1] for s in (a[i], b[i + 1], u[i])]
    second.extend([a[-1], a[0], b[1], u[0], a[1], b[2], u[1], u[-1]])
    assert permutation(
        m, second + [o] + [y[star[i]] for i in reversed(second)]
    ) == compose(y, c)

    roles = {}
    for i in p:
        q = (a[i - 1], b[i], star[a[i]], star[b[i - 1]])
        assert (d[q[0]], d[q[1]]) == q[2:]
        roles[i] = q
    # All independent assignments at once over an elementary abelian 2-group.
    x = [0] * m
    for i, q in roles.items():
        for s in q:
            x[s] = 1 << i
    w = [x[s] ^ x[r[s]] for s in range(m)]
    for i in range(m):
        assert x[i] == x[d[i]]
        assert w[i] ^ w[y[i]] ^ w[y[y[i]]] == 0
    assert [i for i in range(m) if i == d[i]] == [star[0]] == [r[u[0]]]

    pos = positions(traversal)
    assert all(pos[r[i]] == m - 1 - pos[i] for i in range(m))
    outside = tuple((i, pos[i]) for i in range(m) if not x[i])
    by_c = tuple(roles[i] for i in sorted(p))
    by_t = tuple(tuple(pos[v] for v in roles[i]) for i in p)
    # The role registration alone reads the whole permutation.
    assert [by_c.index(tuple(traversal[j] for j in q)) + 2 for q in by_t] == p
    return outside, by_c, by_t


def main():
    random = Random(644)
    for k in range(6, 60):
        standard = check(list(range(2, k)))
        p = list(range(3, k - 1))
        random.shuffle(p)
        assert check([2, *p, k - 1]) == standard
    for h in range(1, 6):
        standard = check(packet_order(range(h)), extra=True)
        for pi in permutations(range(h)):
            assert check(packet_order(pi), extra=True) == standard
    for h in [11, 37, 89]:
        check(packet_order(random.sample(range(h), h)), extra=True)
    print(
        "Nested full orders, extra packet order, binary assignments and roles verified."
    )


if __name__ == "__main__":
    main()
