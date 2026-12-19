"""Exact colour and orbit checks for the relative cubic comparison."""

from fractions import Fraction
from itertools import product
from math import prod

from verify_relative_involutions import components, compose, cycles, inverse

HALF = Fraction(1, 2)
W = [[1, -HALF, -HALF], [1, 0, -1], [1, -1, 0]]
P = [[0, 0, 0], [0, HALF, -HALF], [0, -HALF, HALF]]


def multiply(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def colourings(p, palette):
    parts = list(cycles(p))
    for cells in product(palette, repeat=len(parts)):
        s = [None] * len(p)
        for colour, part in zip(cells, parts):
            for i in part:
                s[i] = colour
        yield s


def weight(s, t):
    return prod(W[x][y] for x, y in zip(s, t))


def direct(pi, beta):
    return sum(weight(s, compose(s, beta)) for s in colourings(pi, range(3)))


def factored(q, k, z):
    qi, zi = inverse(q), inverse(z)
    total = 0
    # Sum only indices (a,h,b) at which the row factor is nonzero.
    for values in product(range(3), repeat=len(q)):
        h = list(values)
        a, b = compose(h, qi), compose(h, zi, qi)
        if compose(a, k) == h:
            total += weight(h, compose(b, k, z))
    return total


def contracted(pi, beta):
    """Contract singletons, then use the sign involutions component by component."""
    parts = [c for c in cycles(pi) if len(c) > 1]
    idx = {i: j for j, c in enumerate(parts) for i in c}
    arcs = []
    for i, source in idx.items():
        j = beta[i]
        while j not in idx:
            j = beta[j]
        arcs.append((source, idx[j], j != beta[i]))
    total = 0
    parity_kill = False
    for mask in product((False, True), repeat=len(parts)):
        edges = [[] for _ in parts]
        ends = [0] * len(parts)
        for i, j, marked in arcs:
            if marked:
                if not (mask[i] and mask[j]):
                    break
                ends[i] += 1
                ends[j] += 1
            elif mask[i] and mask[j]:
                edges[i].append(j)
                edges[j].append(i)
        else:
            signs = {}
            blocks = []
            for i, active in enumerate(mask):
                if not active or i in signs:
                    continue
                block = [i]
                signs[i] = 1
                for u in block:
                    for v in edges[u]:
                        if v not in signs:
                            block.append(v)
                            signs[v] = 3 - signs[u]
                blocks.append(block)
            if any(signs[u] == signs[v] for u in signs for v in edges[u]):
                continue
            if any(sum(ends[i] for i in block) % 2 for block in blocks):
                parity_kill = True
                continue
            total += 2 ** len(blocks) * prod(
                (P if marked else W)[signs.get(i, 0)][signs.get(j, 0)]
                for i, j, marked in arcs
            )
    return total, parity_kill


def check_sector(q, k, z, rho, tau, f, g, orbits, subset=None, p=3):
    """Check the full and projected colour-array tests against orbit power sums."""
    palette = []
    for r in range(1, p):
        copies = pow(r, -1, p) if subset is None else 1
        palette.extend((r, j, t) for j in range(copies) for t in range(r))
    qi, fi, gi = inverse(q), inverse(f), inverse(g)
    assert rho == compose(fi, qi, k, f) and tau == compose(gi, qi, k, g)
    total = 0
    for s in colourings(rho, palette):
        projected = [colour[:2] for colour in s]
        a, h = compose(s, fi, qi), compose(s, fi)
        b, l = compose(projected, gi, qi), compose(projected, gi)
        assert compose(a, k) == h
        assert (compose(b, k) == l) == (compose(projected, tau) == projected)
        if compose(b, k) != l:
            continue
        if subset is None:
            total += 1
        elif all(i in subset or not t for i, (_, _, t) in enumerate(s)):
            total += prod(pow(s[i][0], -1, p) for i in subset)
    expected = 1
    for orbit in orbits:
        allowed = set(orbit) if subset is None else set(orbit) & subset
        h = sum(set(c) <= allowed for c in cycles(rho))
        exponent = h - (1 if subset is None else len(allowed))
        expected *= -int(exponent % (p - 1) == 0)
    assert total % p == expected % p


def check_pair(q, k, z):
    n = len(q)
    identity = list(range(n))
    y = compose(q, q, inverse(z), inverse(q))
    assert compose(k, k) == compose(y, k, z)
    pi = compose(inverse(q), k)
    beta, gamma = [compose(inverse(p), pi, p) for p in (q, z)]
    assert compose(beta, pi) == gamma
    orbits = list(components(pi, beta))
    e = len(list(cycles(pi))) - len(orbits)
    fixed = [int(x == y) for x, y in zip(q, k)]
    a = sum(fixed[i] * (1 - fixed[z[i]]) for i in range(n))
    assert 2 * a == sum((fixed[i] - fixed[z[i]]) ** 2 for i in range(n))
    assert a == sum(fixed[i] and beta[i] != i for i in range(n))
    smallest = min((len(c) for c in cycles(pi) if len(c) > 1), default=2)
    assert smallest * e >= (smallest - 1) * a
    if any(fixed) and len(list(components(y, z))) == 1:
        assert (a == 0) == (e == 0) == (q == k)
    value = direct(pi, beta)
    assert value == direct(pi, gamma) == factored(q, k, z) == contracted(pi, beta)[0]
    if q == k:
        assert value == 1
    if q != k or n <= 4:
        for rho, tau, f, g in [
            (pi, gamma, identity, z),
            (gamma, beta, z, q),
            (beta, pi, q, identity),
        ]:
            check_sector(q, k, z, rho, tau, f, g, orbits)
            check_sector(q, k, z, rho, tau, f, g, orbits, set(range(0, n, 2)))
    return value


def main():
    assert multiply(W, W) == multiply(P, W) == P
    q = [1, 5, 7, 0, 2, 6, 4, 3]
    k = [1, 2, 4, 7, 3, 6, 0, 5]
    z = [2, 1, 0, 3, 5, 4, 6, 7]
    for first, second in product((q, k), repeat=2):
        assert check_pair(first, second, z) == int(first == second)
    check_pair([1, 2, 0], [1, 2, 0], [0, 2, 1])
    # A graph for the cancellation lemma alone. The two run ends are separated
    # by a vertex forced to zero, so the last parity condition is essential.
    pi = [1, 0, 3, 2, 5, 6, 7, 4, 8]
    beta = [8, 5, 4, 6, 1, 3, 7, 0, 2]
    assert contracted(pi, beta) == (0, True) and direct(pi, beta) == 0
    print(
        "Verified boundary ranks, sector sums, transfer factorization and sign reversal."
    )


if __name__ == "__main__":
    main()
