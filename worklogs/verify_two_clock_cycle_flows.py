"""Check the two clock chain maps against literal source lifts and voltage rows."""

from itertools import permutations, product
from random import Random

from verify_four_comparisons_for_paired_doublets import (
    components, compose, cycles, from_cycles, inverse,
)


def rank_mod(rows, p):
    pivots = {}
    for row in rows:
        v = [x % p for x in row]
        for i in range(len(v)):
            if v[i] == 0:
                continue
            if i in pivots:
                q = v[i]
                v = [(a-q*b) % p for a, b in zip(v, pivots[i])]
            else:
                q = pow(v[i], -1, p)
                pivots[i] = [(q*a) % p for a in v]
                break
    return len(pivots)


def orbits(*rows):
    return len(set(components(*rows)))


def source(x, j, y, yprime):
    n = len(x)
    vertex = from_cycles(16, [[0, 4, 6, 2, 3, 1], [5, 9, 11, 7],
                             [8, 13, 12], [10, 14, 15]])
    rotation = [vertex[a]*n + i for a in range(16) for i in range(n)]
    pairs = []
    for i, acts in enumerate((x, j, y, yprime, x, j, y, yprime)):
        pairs.extend([(2*i+1)*n + q for q in acts])
        pairs.extend([2*i*n + q for q in inverse(acts)])
    o = orbits(rotation, pairs)
    return o, 2*o - 4*n + 8*n - len(cycles(compose(rotation, pairs)))


def local(x, y):
    t = compose(inverse(x), y)
    q = compose(inverse(t), compose(y, t))
    v = compose(x, compose(inverse(y), compose(x, compose(y, inverse(x)))))
    yi = inverse(y)
    native, chains = [], []
    for i in range(len(x)):
        row = [0]*len(x)
        row[y[q[i]]] -= 1
        row[y[i]] += 1
        row[y[t[i]]] += 1
        native.append(row)
        vec = [0]*len(x)
        vec[i] += 1
        vec[x[i]] -= 1
        vec[x[yi[i]]] += 1
        chains.append(vec)
    assert sorted(native) == sorted(chains)
    return v, chains


def check(x, j, y, yprime):
    n = len(x)
    v, fx = local(x, y)
    a, fj = local(j, yprime)
    o, two_genus = source(x, j, y, yprime)
    np, nt = orbits(v, a), orbits(y, yprime)
    sums = [len(cycles(p)) for p in
            (v, a, compose(a, inverse(v)), y, yprime, compose(inverse(y), yprime))]
    gp2, gt2 = 2*np + n - sum(sums[:3]), 2*nt + n - sum(sums[3:])
    assert 2*(np + nt - n - o) == gp2 + gt2 - two_genus
    if o != 1 or two_genus:
        return False
    merges = orbits(y, v) - orbits(y, x) + orbits(yprime, a) - orbits(yprime, j)
    C = orbits(v, a, y, yprime)
    assert merges >= C - 1
    for p in (2, 3):
        nullity = n - rank_mod(fx + fj, p)
        assert nullity >= merges - C + 1 + (gp2 + gt2)//2
    return True


def five_roles():
    rng = Random(569)
    k = 23
    y = [k*r+i for r in (1, 4, 0, 3, 2) for i in range(k)]
    target = [k*r+i for r in (0, 3, 4, 1, 2) for i in range(k)]
    for _ in range(20):
        sigma = rng.sample(range(k), k)
        x = list(range(5*k))
        for i in range(k):
            for a, b in ((i, k+sigma[i]), (2*k+i, 3*k+sigma[sigma[i]])):
                x[a], x[b] = b, a
        v, fx = local(x, y)
        assert v == target
        assert all(row[2*k+i] == row[4*k+i] for row in fx for i in range(k))


if __name__ == '__main__':
    passes = sum(check(*rows) for rows in product(permutations(range(3)), repeat=4))
    rng = Random(530)
    for n in (4, 5, 6, 7):
        for _ in range(150):
            rows = [rng.sample(range(n), n) for _ in range(4)]
            passes += check(*rows)
    five_roles()
    print(f"literal source and transpose checks passed, including {passes} "
          "connected planar sources and 20 arbitrary five-role orders")
