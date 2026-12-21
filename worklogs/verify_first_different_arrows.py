"""Test first differing arrows, with the same colours at every step."""

from collections import defaultdict
from itertools import product
from math import log2

from verify_mixing_two_cubic_extensions import K, Q, Y, Z
from verify_relative_involutions import check_group, components, compose, inverse


def signature(s, z, d):
    return tuple(compose(s, inverse(d)) + compose(s, inverse(z), inverse(d)))


def orbit_ids(q, k, z):
    p = compose(inverse(q), k)
    b = compose(inverse(q), p, q)
    g = compose(inverse(z), p, z)
    assert compose(b, p) == g
    ids = {}
    for j, block in enumerate(components(p, g)):
        ids.update(dict.fromkeys(block, j))
    return tuple(ids[i] for i in range(len(q)))


def propagate(fixed, y, z):
    while True:
        old = len(fixed)
        back = {v: i for i, v in fixed.items()}
        yr = inverse(y)

        def force(i, j):
            assert fixed.setdefault(i, j) == j

        for i in range(len(y)):
            if i in fixed and z[i] in fixed:
                force(fixed[i], y[fixed[z[i]]])
            if i in fixed and fixed[i] in fixed:
                force(z[i], yr[fixed[fixed[i]]])
            if z[i] in fixed and y[fixed[z[i]]] in back:
                force(i, back[y[fixed[z[i]]]])
        if old == len(fixed):
            return fixed


def branch(q, roots, fixed, y, z):
    n = len(q)
    blocks = list(zip(*(orbit_ids(q, k, z) for k in roots), strict=True))
    qr, zr = inverse(q), inverse(z)
    forced = propagate(fixed, y, z)
    h = sum(q[i] != j for i, j in forced.items())
    for i, j in forced.items():
        assert all(k[i] == j for k in roots)
        for g in (range(n), zr, qr):
            assert blocks[g[i]] == blocks[g[qr[j]]]
    r = n - len(set(blocks))
    assert r * 2 >= h
    return r


def check(y, z, family):
    n = len(y)
    family = [tuple(v) for v in family]
    for k in family:
        assert compose(k, k) == compose(y, k, z)
    sig = {k: [signature(s, z, k) for s in product(range(2), repeat=n)] for k in family}
    weights = []
    hits = 0
    for q in family:
        options = family
        prefix = {}
        cost = 0
        while len(options) > 1:
            i = max(range(n), key=lambda t: len({d[t] for d in options}))
            groups = defaultdict(list)
            for d in options:
                groups[d[i]].append(d)
            mass = 1
            for j, roots in groups.items():
                if j == q[i]:
                    continue
                r = branch(q, roots, {**prefix, i: j}, y, z)
                mass += 2 ** (-r)
                seen = sum(
                    any(sig[q][s] == sig[k][s] for k in roots) for s in range(2**n)
                )
                assert seen <= 2 ** (n - r)
                hits += len(roots) > 1
            cost += log2(mass)
            options = groups[q[i]]
            prefix[i] = q[i]
        weights.append(cost)
    # H(root | colouring, signature) is an exact average of log fibre sizes.
    residual = sum(
        log2(sum(sig[q][s] == sig[k][s] for k in family))
        for q in family
        for s in range(2**n)
    ) / (2**n * len(family))
    assert residual <= sum(weights) / len(family) + 1e-12
    print(n, len(family), hits, residual, max(weights))
    return hits


if __name__ == "__main__":
    for root in (K, Q):
        check_group(root, Z)
    check(Y, Z, [Q, K])
    coeff = [3 * i + j for i in range(3) for j in (1, 0, 2)]
    roots = [
        [3 * i + (j + a) % 3 for i, a in enumerate(v) for j in range(3)]
        for v in product(range(3), repeat=3)
    ]
    assert check(coeff, coeff, roots) > 0
