"""Direct block, comparison, transmission and merger checks on rooted tree data."""

from collections import deque
from random import Random


def inv(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def mul(*perms):
    out = perms[-1]
    for p in reversed(perms[:-1]):
        out = tuple(p[j] for j in out)
    return out


def cycles(p):
    seen = set()
    result = []
    for i in range(len(p)):
        row = []
        while i not in seen:
            row.append(i)
            seen.add(i)
            i = p[i]
        if row:
            result.append(row)
    return result


def lift(a):
    n = len(a)
    return tuple(a) + tuple(i + n for i in a) + (2 * n,)


def cubic(h):
    return tuple(h) + tuple(i + len(h) for i in lift(h))


def matrix(p, n=None):
    if n is None:
        n = len(p)
    return [[int(i == j) for j in p] for i in range(n)]


def sub(a, b):
    return [[x - y for x, y in zip(s, t)] for s, t in zip(a, b)]


def push(a, m, b, n):
    out = [[0] * n for _ in range(n)]
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[u][v] += m[i][j]
    return out


def relabel(source, target, root):
    r = {root: root}
    todo = deque([root])
    while todo:
        i = todo.popleft()
        for p, q in zip(source, target):
            j, k = p[i], q[r[i]]
            if j in r:
                assert r[j] == k
            else:
                r[j] = k
                todo.append(j)
    assert len(r) == len(source[0])
    return tuple(r[i] for i in range(len(r)))


def check(n, beta, rng):
    # A cyclic root list, all child vertices leaves.
    # Relative comparisons exist before imposing the quotient tests.
    child = tuple(range(n))
    parent = (n,) * n
    root = 2 * n
    p = child + tuple(range(n + 1, root + 1)) + (n,)
    reversal = tuple(range(n, 2 * n)) + child + (root,)
    assert beta[-1] == n - 1
    alpha = (0,) + tuple(j + 1 for j in beta[:-1])
    delta = mul(inv(beta), alpha)
    f = list(child)
    for orbit in cycles(delta):
        for e, j in zip(orbit, reversed(orbit)):
            f[e] = j
    f = tuple(f)
    g = mul(lift(alpha), f, inv(beta))
    assert set(f) == set(g)
    assert all(f[i] == i for i in range(n) if delta[i] == i)
    p0 = child + tuple(n + i for i in p)
    m = len(p0)
    x = list(range(m))
    flip = rng.randrange(2)
    for e in child:
        a, b = e + n, e + 2 * n
        if flip:
            a, b = b, a
        x[e], x[a], x[b] = a, b, e
    x = tuple(x)

    def k(z):
        out = list(range(m))
        for e, j in enumerate(z):
            out[e], out[j + n] = j + n, e
        return mul(out, p0)

    kf, kg = k(f), k(g)
    yf = mul(kf, x, inv(kf))
    yg = mul(kg, x, inv(kg))
    perm = cubic(alpha)
    assert mul(perm, x) == mul(x, perm)
    assert mul(perm, yf) == mul(yg, perm)
    assert mul(inv(kg), perm, kf) == cubic(beta)
    assert mul(kg, cubic(beta)) == mul(cubic(alpha), kf)
    e = sub(matrix(alpha), matrix(beta))
    e2 = sub(matrix(lift(alpha)), matrix(lift(beta)))
    lhs = sub(matrix(mul(p, lift(beta), inv(p))), matrix(lift(beta)))
    assert sub(lhs, e2) == push(g, e, f, root + 1)
    listvertex = child + parent + (n,)
    fg, ff = mul(listvertex, g), mul(listvertex, f)
    hole = push(fg, e, ff, n + 1)
    first = push(child, e, child, n + 1)
    second = push(parent, e, parent, n + 1)
    assert not any(
        any(row)
        for row in sub(
            sub(sub([[0] * (n + 1) for _ in range(n + 1)], first), second), hole
        )
    )
    d = tuple(
        i if alpha[i] == beta[i] else next(j for j in child if e[alpha[i]][j] < 0)
        for i in child
    )
    assert d == delta
    df = list(range(root + 1))
    for i in child:
        df[f[i]] = f[d[i]]
    new = mul(lift(d), df, p)
    assert new == mul(inv(lift(beta)), p, lift(beta))
    replay = relabel((new, reversal), (p, reversal), root)
    assert replay == lift(beta)
    assert mul(lift(mul(replay[:n], d)), f, inv(replay[:n])) == g
    assert delta != child or g == f
    assignment = list(listvertex)
    cost = 0
    for block in [child, f, tuple(i + n for i in child)]:
        for orbit in cycles(delta):
            s = assignment[block[orbit[0]]]
            for i in orbit[1:]:
                t = assignment[block[i]]
                if t != s:
                    cost += 1
                    assignment = [s if j == t else j for j in assignment]
    length = n - len(cycles(delta))
    assert length % 2 == 0 and length <= cost <= 3 * length // 2
    return f != g


def passing_pair():
    n = 6
    parent = (6, 0, 1, 2, 1, 6)
    p = (7, 8, 9, 3, 4, 5, 11, 0, 10, 2, 1, 12, 6)
    f = (3, 5, 4, 10, 11, 0)
    g = (4, 3, 5, 10, 11, 0)
    a = (0, 2, 1, 3, 5, 4)
    b = (1, 0, 2, 4, 3, 5)
    assert set(f) == set(g)
    w = tuple(range(n)) + parent + (n,)
    assert all(len({w[i] for i in row}) == 1 for row in cycles(p))
    assert len(cycles(p)) == n + 1
    assert mul(w, f) == (3, 5, 4, 1, n, 0)
    assert mul(w, g) == (4, 3, 5, 1, n, 0)
    assert any((parent[i] == n) != (parent[b[i]] == n) for i in range(n))
    sx = tuple(range(n))
    x = tuple(range(n, 3 * n)) + sx + (3 * n,)

    def transport(h):
        sw = list(range(3 * n + 1))
        for i, j in enumerate(h):
            sw[i], sw[j + n] = j + n, i
        return mul(sw, sx + tuple(i + n for i in p))

    k, l = transport(f), transport(g)
    assert mul(l, cubic(b)) == mul(cubic(a), k)
    y, z = (mul(u, x, inv(u)) for u in (k, l))
    assert relabel((x, y), (x, z), 3 * n) == cubic(a)
    for u in (y, z):
        assert len(cycles(mul(u, inv(x)))) == n + 1


def main():
    passing_pair()
    rng = Random(3501)
    wins = 0
    for n in range(1, 19):
        for _ in range(6):
            beta = tuple(rng.sample(range(n - 1), n - 1)) + (n - 1,)
            wins += check(n, beta, rng)
    assert wins > 0
    print(wins, "nontrivial comparisons")


if __name__ == "__main__":
    main()
