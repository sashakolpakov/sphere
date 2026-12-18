"""Check the signed rail words against the quartic positive equations."""

from fractions import Fraction
from itertools import permutations
from math import comb, factorial
from random import Random

from verify_quartet_return_trees import noncrossing
from verify_rail_tree_quotient import data, pairs
from verify_schreier_fibre_forests import ct


def inv(p):
    return [p.index(i) for i in range(len(p))]


def matching(p):
    q = [2 * len(p)] * (2 * len(p) + 1)
    for i, j in enumerate(p):
        q[2 * i] = 2 * j + 1
        q[2 * j + 1] = 2 * i
    return q


def quartic(p, a):
    g = len(p)
    n = 2 * g
    t = matching(p)
    delta = matching(a)
    d = [t[delta[i]] for i in t]
    e = data(d)[0]
    phi = [t[e[i]] for i in t]
    ip = inv(p)
    ia = inv(a)
    b = [p[(p[ia[p[p[i]]]] + 1) % g] for i in range(g)]
    half = [p[ia[p[i]]] for i in range(g)]
    q = [(j + 1) % g for j in half]
    gamma = [half[i] for i in q]
    assert ct(gamma) == ct([b[ia[i]] for i in range(g)])
    assert ct(q) <= g + 1 - ct(gamma)
    assert all(q[q[i]] == (gamma[i] + 1) % g for i in range(g))
    k = b.index(p[0])
    closed = matching(b)
    v = 2 * p[0] + 1
    opened = closed.copy()
    opened[2 * k], opened[n], opened[v] = n, 2 * k, v
    assert phi == opened
    ring = list(range(n + 1))
    exposed = 2 * k < v and not any(i < 2 * k < v < j for i, j in pairs(closed))
    assert noncrossing(phi, ring) == (noncrossing(closed, ring) and exposed)
    assert (ct(t, data(t)[0]) == 1) == (ct([(p[p[i]] + 1) % g for i in range(g)]) == 1)
    if noncrossing(delta, ring):
        assert ct(a) + ct([(j + 1) % g for j in a]) == g + 1
    x = [0] * (n + 1)
    for i in range(g):
        x[2 * i] = i + 1
        x[2 * i + 1] = -ip[i] - 1
    for i in range(g):
        u = 2 * p[i]
        j = d[u]
        # x_j x_u^-1 = x_{j+1} x_{u+1}^-1.
        # Invert the relator and rotate it to begin with x_{u+1}^-1.
        word = tuple(z for z in (-x[u + 1], x[u], -x[j], x[j + 1]) if z)
        lifted = (i + 1, p[i] + 1, ia[p[p[i]]] + 1)
        if k != i:
            lifted += (ip[b[i]] + 1,)
        assert word == lifted


def path_count(g):
    observed = 0
    for p in permutations(range(g)):
        i = 0
        for t in range(1, g + 1):
            i = (p[p[i]] + 1) % g
            if i == 0:
                observed += t == g
                break
    assert observed == factorial(g - 1) * sum(
        Fraction(1, comb(g - 1, j)) for j in range(g)
    )
    return observed


if __name__ == "__main__":
    print("Path counts", [path_count(g) for g in range(1, 9)])
    rng = Random(18515)
    tests = 0
    for g in range(1, 5):
        for p in permutations(range(g)):
            for a in permutations(range(g)):
                quartic(p, a)
                tests += 1
    for g in range(5, 51):
        for _ in range(20):
            p = rng.sample(range(g), g)
            a = rng.sample(range(g), g)
            quartic(p, a)
            tests += 1
    print(tests, "quartic tests including the exact ordered words")
