"""Replay the universal folded graphs and all intermediate identifications on test pairs."""

from itertools import permutations

from verify_four_cycle_rotations import count, inverse, mul, orbit_labels, permutation


def arrows(k, z):
    for i in range(len(k)):
        yield 0, (i, 1), (k[i], 0)
        yield 0, (i, 2), (k[i], 1)
        yield 1, (i, 2), (z[i], 1)
        yield 1, (i, 0), (z[i], 0)


def quotient(k, z, S):
    n = len(k)
    proj = {}
    b = 0
    for i in range(n):
        first, second, third = i in S, k[i] in S, z[i] in S
        w = first + second + third
        if w == 2:
            return None
        b += w == 1
        proj[i, 0] = (i, 0)
        proj[i, 1] = (i, 0 if first else 1)
        proj[i, 2] = (i, 0 if third else 1 if second else 2)
    edges = {(g, proj[u], proj[v]) for g, u, v in arrows(k, z)}
    for g in [0, 1]:
        assert len({u for a, u, v in edges if a == g}) == 2 * n - len(S)
        assert len({v for a, u, v in edges if a == g}) == 2 * n - len(S)
    assert len(edges) == 4 * n - 2 * len(S)
    rank = len(edges) - len(set(proj.values())) + 1
    assert b % 3 == 0 and rank == n + 1 + b // 3
    cut = sum((i in S) != (p[i] in S) for p in (k, z) for i in range(n))
    assert cut == 4 * (rank - n - 1)
    if S and len(S) < n:
        assert rank >= n + 2
    return proj


def check(k, z, compare=False):
    n = len(k)
    assert orbit_labels(k, z)[1] == 1
    y = mul(mul(k, k), inverse(mul(k, z)))
    assert orbit_labels(y, z)[1] == 1
    assert count(y) + count(z) + count(mul(z, inverse(y))) == n + 2
    for mask in range(1 << n):
        quotient(k, z, {i for i in range(n) if mask & (1 << i)})
    if not compare:
        return 0
    checked = 0
    for h in permutations(range(n)):
        if h == k or mul(h, h) != mul(y, mul(h, z)):
            continue
        checked += 1
        S = {i for i in range(n) if k[i] == h[i]}
        p = quotient(k, z, S)
        assert p is not None
        f = [tuple(range(n)), mul(inverse(h), k), mul(inverse(mul(h, h)), mul(k, k))]
        for g, u, v in arrows(k, z):
            assert (h, z)[g][f[u[1]][u[0]]] == f[v[1]][v[0]]
        for i in range(n):
            for j in range(3):
                for b in range(3):
                    assert (p[i, j] == p[i, b]) == (f[j][i] == f[b][i])
    return checked


def main():
    seen = 0
    for z in [
        permutation(5, [(0, 1), (2, 3)]),
        permutation(5, [(1, 2, 3), (0, 4)]),
        permutation(5, [(0, 1, 2, 3, 4)]),
    ]:
        for k in permutations(range(5)):
            y = mul(mul(k, k), inverse(mul(k, z)))
            if (
                orbit_labels(y, z)[1] == 1
                and count(y) + count(z) + count(mul(z, inverse(y))) == 7
            ):
                seen += check(k, z, True)
    assert seen
    check(permutation(6, [(0, 4, 2), (1, 3)]), permutation(6, [(1, 2), (3, 4, 5)]))
    k = (1, 5, 7, 0, 2, 6, 4, 3)
    h = (1, 2, 4, 7, 3, 6, 0, 5)
    z = (2, 1, 0, 3, 5, 4, 6, 7)
    assert quotient(k, z, {i for i in range(8) if k[i] == h[i]}) is not None
    print(
        "Verified the folded image ranks and sheet identifications for distinct roots."
    )


if __name__ == "__main__":
    main()
