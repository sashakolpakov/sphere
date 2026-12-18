"""Check the universal four-site path substitution in the flag mother."""

from random import Random

from verify_matching_word_insertions import group, perm
from verify_nielsen_permutation import (
    count,
    cycles,
    inverse,
    path_pair,
    product,
    returns,
    rho_of,
    row_perm,
)


def routes(f, i, j):
    n = len(f) // 3
    unseen = set(range(3 * n))

    def step(h):
        w = f[h]
        if w < n:
            return n * i + w
        if w // n - 1 == j:
            return 2 * n + w % n
        return -1 - w % n

    paths = []
    for a in range(n):
        k = n * (1 - i) + a
        while k >= 0:
            unseen.remove(k)
            k = step(k)
        paths.append(-1 - k)
    circuits = 0
    while unseen:
        k = next(iter(unseen))
        circuits += 1
        while k in unseen:
            unseen.remove(k)
            k = step(k)
    assert sorted(paths) == list(range(n))
    return tuple(paths), circuits


def lift(f):
    n = len(f) // 3
    t = perm(
        [
            [n * k + i for k in c]
            for c in [(0, 1), (2, 3), (5, 6), (4,), (7,)]
            for i in range(n)
        ]
    )
    v = perm(
        [
            [n * k + i for k in c]
            for c in [(0, 3), (5, 4), (7, 6), (1,), (2,)]
            for i in range(n)
        ]
    )
    y = product(t, product(v, t))
    ports = lambda pairs: [(x * n + i, b * n + i) for x, b in pairs for i in range(n)]
    source = ports([(0, 1), (2, 3), (5, 6)])
    target = ports([(0, 3), (5, 4), (7, 6)])
    partial = {}
    for i, s in enumerate(source):
        partial.update(zip(s, target[f[i]]))

    endpoints = {}
    total = 0
    for i in (0, 1):
        for j in (0, 1):
            endpoints[i, j], k = routes(f, i, j)
            total += k
    p = tuple(4 * n + i for i in endpoints[1, 1]) + tuple(
        7 * n + i for i in endpoints[0, 0]
    )
    for i, s in enumerate(p, n):
        while i in partial:
            i = partial[i]
        assert i == s
    twist = product(
        inverse(endpoints[1, 1]),
        product(endpoints[1, 0], product(inverse(endpoints[0, 0]), endpoints[0, 1])),
    )
    full = partial | {s: i for i, s in enumerate(p, n)}
    z = tuple(full[i] for i in range(8 * n))
    assert product(z, t) == product(v, z)
    assert count(z) + count(product(y, z)) == total + 2 * n + count(twist)
    rho = tuple(8 * n + i for i in z) + product(t, inverse(z))
    assert returns(rho, 8 * n) == (t, v)
    assert count(rho) + count(
        product(row_perm(product(v, t)), inverse(rho))
    ) == total + 7 * n + count(twist)
    return rho, total + count(twist), partial, y


def port_group(f):
    n = len(f) // 3
    g = inverse(f)
    rels = [[1 + i, 1 + n + i, -1 - g[i]] for i in range(n)] + [
        [1 + 2 * n + i, -1 - g[n * j + i]] for i in range(n) for j in (1, 2)
    ]
    return group(3 * n, rels)


def nielsen(rho):
    m = len(rho) // 2
    return group(
        2 * m,
        [
            [i + 1] + ([m + i + 1] if i < m else []) + [-1 - j]
            for i, j in enumerate(rho)
        ],
    )


def compare(g, h):
    assert g.abelianisation() == h.abelianisation()
    if not g.countRelations() and not h.countRelations():
        assert g.countGenerators() == h.countGenerators()


def substitution(rho):
    n = len(rho) // 2
    tau, nu = returns(rho, n)
    y5, _, z5 = path_pair(rho, product(nu, tau))
    f = [-1] * (3 * n)
    for i, j in enumerate(rho):
        f[j if j < n else j + n] = i
    for i in range(n):
        f[n + i] = 2 * n + i
    lifted, score, partial, y = lift(f)
    assert tuple(f[j if j < n else j + n] for j in rho) == tuple(range(2 * n))

    def inject(roles):
        return tuple(a * n + i for a in roles for i in range(n))

    s = inject([0, 1, 5, 6, 4])
    r = inject([0, 1, 5, 3, 4])
    extended = partial | {s[i]: r[j] for i, j in enumerate(z5)}
    extended.update({7 * n + i: 2 * n + i for i in range(n)})
    z = tuple(extended[i] for i in range(8 * n))
    assert all(z[h] == j for h, j in partial.items())

    def check(p, q, extra):
        for i, start in enumerate(s):
            k = p[start]
            while k not in s:
                k = p[k]
            assert k == s[q[i]]
        assert count(p) == count(q) + extra

    check(z, z5, n)
    check(product(y, z), product(y5, z5), 0)
    assert score >= count(z) + count(product(y, z)) - 2 * n
    g = nielsen(rho)
    compare(port_group(f), g)
    compare(nielsen(lifted), g)
    if not g.countGenerators() and count(z5) + count(product(y5, z5)) == 2 * n + 2:
        assert score == n + 2
        return True
    return False


def main():
    rng = Random(545)
    passed = 0
    for n in range(1, 11):
        for rep in range(25):
            f = rng.sample(range(3 * n), 3 * n)
            lifted, _, _, _ = lift(f)
            if rep < 3:
                compare(port_group(f), nielsen(lifted))
            t = tuple(rng.sample(range(n), n))
            parts = [[] for _ in t]
            free = rng.sample(range(n), n)
            for c in cycles(t):
                parts[rng.choice(c)].append(free.pop())
            for i in free:
                parts[rng.randrange(n)].append(i)
            rho = rho_of(t, parts)
            reached = {0}
            while True:
                r = (
                    reached
                    | {rho[i] for i in reached}
                    | {(i + n) % (2 * n) for i in reached}
                )
                if r == reached:
                    break
                reached = r
            if len(r) == 2 * n:
                passed += substitution(rho)
    assert passed
    print(
        f"Verified paths, closures, groups and four-site lifts including {passed} passing inputs."
    )


if __name__ == "__main__":
    main()
