"""Check positive-cube changes of variables and the two-permutation decoder."""

from random import Random

from verify_all_commuting_registers import invariants
from verify_five_directed_returns import orbits, parts
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm, transitive


def swap(triple):
    c, d, w = triple
    return d, c, inv(w)


def turn(triple):
    c, d, w = triple
    return c, mul(inv(c), inv(d)), inv(mul(w, c))


def rows(triple):
    c, _, w = triple
    return [[j + 1, w[i] + 1, w[w[i]] + 1] for i, j in enumerate(inv(c))]


def profile(triple):
    c, d, w = triple
    x, y, z = w, mul(w, c), inv(mul(w, w, c))
    assert mul(x, y, z) == perm(len(w))
    assert mul(w, w, c, w) == d
    names = x, y, z
    f = cycles(mul(c, d)), cycles(d), cycles(c)
    assert f == tuple(cycles(mul(inv(names[i - 2]), names[i - 1])) for i in range(3))
    return tuple(zip(f, map(cycles, names), strict=True))


def describe_forest(triple):
    c, d, w = triple
    p, q = orbits(c), orbits(d)
    graph = {}
    for i, k in enumerate(inv(w)):
        v, u = (0, p[i]), (1, q[k])
        graph.setdefault(v, []).append((i, u))
        graph.setdefault(u, []).append((i, v))
    child = {}
    seen = set()
    for start in graph:
        if start in seen:
            continue
        queue = [start]
        seen.add(start)
        for v in queue:
            for i, u in graph[v]:
                if u not in seen:
                    child[i] = u[0]
                    seen.add(u)
                    queue.append(u)
    known = {i: j for i, j in enumerate(c) if i not in child}
    o = len(parts(c, mul(w, w, w)))
    assert len(known) == len(w) - cycles(c) - cycles(d) + o
    return known, child, {c[i]: side for i, side in child.items()}


def decode(w, forest, closing):
    """The first run gets closing bits from an oracle, the replay only from a list."""
    known, at_tail, at_head = forest
    wi = inv(w)
    w2 = mul(w, w)
    w2i = inv(w2)
    forward = [{}, {}]
    backward = [{}, {}]

    def install(i, j):
        assert i not in forward[0] and j not in backward[0]
        for side, (x, y) in enumerate(((i, j), (wi[i], w2[j]))):
            forward[side][x] = y
            backward[side][y] = x

    for i, j in known.items():
        install(i, j)

    def query(side, rev, site):
        if rev:
            j = w2i[site] if side else site
            side = at_head[j]
            site = w2[j] if side else j
        else:
            i = w[site] if side else site
            side = at_tail[i]
            site = wi[i] if side else i
        links = (forward if rev else backward)[side]
        target = site
        while True:
            if target not in links:
                if closing(side, rev, site, target):
                    x, y = (target, site) if rev else (site, target)
                    install(w[x] if side else x, w2i[y] if side else y)
                    return
                query(side, not rev, target)
            target = links[target]

    for i in range(len(w)):
        if i not in forward[0]:
            query(0, False, i)
    return tuple(tuple(p[i] for i in range(len(w))) for p in forward)


def check(triple, finite=False):
    c, d, w = triple
    n = len(w)
    x, y, z = profile(triple)
    if finite:
        assert transitive(c, d)
        assert x[0] + y[0] + z[0] == n + 2
        assert all(f >= b and (f - b) % 2 == 0 for f, b in (x, y, z))
        for f, b in (x, y, z):
            if f == 1:
                assert b == 1 and n % 3
                assert invariants(n, rows(triple)) == (0, [3])
    assert profile(swap(triple)) == (x, z, y)
    assert profile(turn(triple)) == (y, x, z)
    assert swap(swap(triple)) == triple
    assert turn(turn(triple)) == tuple(mul(inv(c), g, c) for g in triple)
    r = triple
    for _ in range(3):
        r = swap(turn(r))
    assert r == triple
    old = rows(triple)
    wi = inv(w)
    for i, (a, b) in enumerate(
        zip(rows(swap(triple)), rows(turn(triple)), strict=True)
    ):
        lhs = [-w[j - 1] - 1 for j in a]
        rhs = inverse(old[wi[wi[i]]])
        assert lhs == rhs[-1:] + rhs[:-1]
        assert [-w[c[j - 1]] - 1 for j in b] == inverse(old[wi[i]])
    data = describe_forest(triple)
    bits = []

    def record(side, rev, site, target):
        x0, y0 = (target, site) if rev else (site, target)
        bits.append((d if side else c)[x0] == y0)
        return bits[-1]

    assert decode(w, data, record) == (c, d)
    assert len(bits) <= 2 * (n - len(data[0]))
    stream = iter(bits)
    assert decode(w, data, lambda *_: next(stream)) == (c, d)
    assert next(stream, None) is None


def main():
    # Known finite inputs from verify_positive_klein_cube.py.
    cases = [
        (
            perm(10, (0, 4), (1, 5, 7), (2, 6), (3, 9, 8)),
            perm(10, (0, 1, 2), (3, 4, 5), (6, 7, 8)),
        ),
        (perm(6, (0, 1, 3), (2, 5, 4)), perm(6, (0, 1, 2), (3, 4, 5))),
    ]
    cases.extend(
        (perm(n), perm(n, tuple(range(n)))) for n in (1, 2, 4, 5, 7, 8, 10, 11, 13)
    )
    for c, w in cases:
        data = c, mul(w, w, c, w), w
        for _ in range(3):
            check(data, True)
            check(swap(data), True)
            data = swap(turn(data))
    # The decoder and the word maps do not use planarity or group finiteness.
    rng = Random(592)
    for n in (3, 7, 15, 32, 63):
        for _ in range(12):
            c, w = (tuple(rng.sample(range(n), n)) for _ in range(2))
            check((c, mul(w, w, c, w), w))
    print(
        "Two word substitutions, six coefficient orders and paired forest replays checked."
    )


if __name__ == "__main__":
    main()
