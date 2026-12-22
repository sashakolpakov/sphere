"""Exact checks for joint orbit sizes and low weight power-sum tests."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import prod

from verify_relative_cycle_entropy import parts
from verify_residue_complements import inv, mul


def rank(rows):
    basis = {}
    for row in rows:
        v = dict(row)
        while v:
            i = max(v)
            if i not in basis:
                basis[i] = v
                break
            u = basis[i]
            a, b = u[i], v[i]
            v = {
                j: z
                for j in u.keys() | v.keys()
                if (z := a * v.get(j, 0) - b * u.get(j, 0))
            }
    return len(basis)


def powers(mu, s):
    # Evaluation in s variables, with exact integer exponents.
    d = {(0,) * s: 1}
    for a in mu:
        e = defaultdict(int)
        for u, v in d.items():
            for i in range(s):
                e[u[:i] + (u[i] + a,) + u[i + 1 :]] += v
        d = e
    return d


def low(mu, s, cost):
    return {
        u: v
        for u, v in powers(mu, s).items()
        if prod(i**a for i, a in enumerate(u, 1)) <= cost
    }


def witness(ell):
    s = len(ell)
    a = tuple(reversed(ell))
    full = prod((i + 1) ** (v - 1) for i, v in enumerate(a))
    for j in range(s):
        rhs = (j + 1) ** a[j] * prod((i + 1) ** a[i] for i in range(j + 1, s))
        den = prod(i ** a[i] for i in range(j + 1, s))
        for t in range(s):
            cofactor = prod(
                i ** (v - 1)
                for i, v in zip(
                    [k + 1 for k in range(s) if k != t],
                    [w for k, w in enumerate(a) if k != j],
                    strict=True,
                )
            )
            assert (t + 1) * full * den <= rhs * cofactor
    cost = prod((i + 1) ** v for i, v in enumerate(a)) // prod(
        i ** a[i] for i in range(1, s)
    )
    before = [low(mu, s, cost) for mu in parts(ell[-1]) if set(mu) <= set(ell[:-1])]
    assert rank(before + [low((ell[-1],), s, cost)]) == rank(before) + 1


def residual(mu):
    m = Counter(mu)
    cost = 1
    while m:
        a = sorted(m, reverse=True)
        for j, v in enumerate(a):
            if m[v] == 1:
                continue
            # Product rounded up to retain an integral weight cutoff.
            num = (j + 1) ** v * prod((i + 1) ** a[i] for i in range(j + 1, len(a)))
            den = prod(i ** a[i] for i in range(j + 1, len(a)))
            cost *= (num + den - 1) // den
        m = Counter({v: k - 1 for v, k in m.items() if k > 1})
    return cost


def orbit_test():
    C = (6, 4, 5, 2, 3, 1, 0)
    w = (5, 2, 3, 6, 4, 0, 1)
    v = (2, 3, 6, 4, 0, 1, 5)
    r = mul(inv(w), v)
    p = mul(C, w)
    q = mul(w, p)
    s = mul(inv(p), r, p)
    t = mul(inv(q), r, q)
    assert mul(t, s, r) == tuple(range(7))
    assert mul(inv(q), v, C, v) == mul(s, r)
    n = 4
    colours = (2, 3)
    identity = tuple(range(n))
    for a, b in product(permutations(identity), repeat=2):
        todo = set(identity)
        value = 1
        while todo:
            x = todo.pop()
            row = [x]
            for i in row:
                for y in (a[i], b[i]):
                    if y in todo:
                        todo.remove(y)
                        row.append(y)
            value *= sum(z ** len(row) for z in colours)
        assert value == sum(
            prod(u)
            for u in product(colours, repeat=n)
            if all(u[i] == u[a[i]] == u[b[i]] for i in identity)
        )


if __name__ == "__main__":
    for s in range(1, 5):
        for ell in combinations(range(1, 9), s):
            witness(ell)
    print("Jacobians and degree tests passed")
    for n in range(1, 14):
        groups = defaultdict(list)
        for mu in parts(n):
            support = tuple(sorted(set(mu)))
            rest = list(mu)
            for l in support:
                rest.remove(l)
            groups[support].append((rest, residual(mu)))
        for support, group in groups.items():
            cost = max(k for _, k in group)
            values = [low(rest, len(support), cost) for rest, _ in group]
            assert rank(values) == len(values)
    print("residual power sums through degree 13 passed")
    orbit_test()
    print("orbit colour identity and relative products passed")
