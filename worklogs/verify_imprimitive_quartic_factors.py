"""Check coefficient factorization, Schreier rewriting and transfer on quartic blocks."""

from collections import Counter
from itertools import permutations, product
from math import comb
from random import Random

from verify_quartic_rail_equation import inv
from verify_schreier_fibre_forests import ct


def clock(n):
    return list(range(1, n)) + [0]


def walk(k, letters):
    v = list(range(k))
    for x in letters:
        v = [x[j] for j in v]
    return v


def planar(c):
    return ct(c) + ct(walk(len(c), [c, clock(len(c))])) == len(c) + 1


def cycles(p):
    seen = set()
    for i in range(len(p)):
        if i in seen:
            continue
        v = []
        while i not in seen:
            v.append(i)
            seen.add(i)
            i = p[i]
        yield v


def tree(c):
    d = len(c)
    f = walk(d, [c, clock(d)])
    sides = {}
    for side, perm in enumerate([f, c]):
        for row in cycles(perm):
            if side:
                row = row[::-1]
            for j in row:
                sides[side, j] = row
    nodes = []

    def descend(side, j, isroot=False):
        row = sides[side, j]
        if not isroot:
            r = row.index(j) + 1
            row = row[r:] + row[:r]
        nodes.append((side, row))
        for i in row if isroot else row[:-1]:
            descend(1 - side, i)

    descend(0, 0, True)
    assert len(nodes) == d + 1
    return nodes


def lift(p, trans):
    d = len(p)
    return [p[i] + d * trans[i][j] for j in range(len(trans[0])) for i in range(d)]


def factors(c, k, u, nodes):
    hs = []
    for idx, (side, row) in enumerate(nodes):
        w = [inv(u[i]) if side else u[i] for i in row]
        if not idx:
            w.append(clock(k))
        hs.append(walk(k, w))
    assert walk(k, reversed(hs)) == clock(k)
    assert planar(lift(c, u)) == (sum(k - ct(h) for h in hs) == k - 1)
    data = {}
    for idx in range(len(nodes) - 1, 0, -1):
        side, row = nodes[idx]
        children = [inv(data[i]) if side else data[i] for i in row[:-1]]
        edge = walk(k, [inv(hs[idx])] + children)
        data[row[-1]] = edge if side else inv(edge)
    assert [data[i] for i in range(len(c))] == list(u)
    return planar(lift(c, u))


def coefficients():
    tests = 0
    for d, k in [(1, 5), (2, 4), (3, 3), (4, 3), (5, 2)]:
        t = clock(k)
        perms = list(map(list, permutations(range(k))))
        for c in permutations(range(d)):
            if not planar(c):
                continue
            nodes = tree(c)
            count = cyclic = 0
            for u in product(perms, repeat=d):
                tests += 1
                if factors(c, k, u, nodes):
                    count += 1
                    cyclic += all(walk(k, [t, w]) == walk(k, [w, t]) for w in u)
            assert count == comb((d + 1) * k, k) // (d * k + 1)
            assert cyclic == d + 1
    return tests


def rows(p, a, X, A):
    d = len(p)
    k = len(X[0])
    R, T = clock(d), clock(k)
    K = walk(d, [p, p, inv(a)])
    L = walk(d, [K, p])
    s = L.index(d - 1)
    Q = walk(d, [p, p, R])
    b = walk(d, [L, R, p])
    P = lift(p, X)
    ia = inv(lift(a, A))
    r = clock(d * k)
    mid = walk(d * k, [P, P, ia])
    last = walk(d * k, [mid, P, r])
    target = walk(d * k, [last, P])
    missing = 0
    for i in range(d):
        h = K[i]
        z = R[L[i]]
        words = []
        for j in range(k):
            pos = d * j + i
            arrow = []
            copy = j
            for index in (i, p[i]):
                arrow.append(d * copy + index)
                copy = X[index][copy]
            copy = inv(A[h])[copy]
            arrow.append(d * copy + h)
            copy = X[h][copy]
            if i == s:
                copy = T[copy]
            assert last[pos] == d * copy + z
            if last[pos] == 0:
                missing += 1
            else:
                arrow.append(d * copy + z)
            copy = X[z][copy]
            assert target[pos] == d * copy + b[i]
            assert arrow == [pos, P[pos], mid[pos]] + ([last[pos]] if last[pos] else [])
            words.extend(arrow)
        if i != s:
            assert Counter(words) == Counter(
                d * j + t for j in range(k) for t in (i, p[i], h, z)
            )
    assert missing == 1
    if ct(Q) == 1:
        fine = walk(d * k, [P, P, r])
        Z = []
        for i in next(cycles(Q)):
            Z.extend([X[i], X[p[i]]])
            if Q[i] == 0:
                Z.append(T)
        assert ct(fine) == ct(walk(k, Z))


if __name__ == "__main__":
    print(coefficients(), "coefficient identities")
    rng = Random(20261218)
    for trial in range(1200):
        d, k = rng.randrange(1, 16), rng.randrange(1, 20)
        p, a = (rng.sample(range(d), d) for _ in range(2))
        X, A = ([rng.sample(range(k), k) for _ in range(d)] for _ in range(2))
        rows(p, a, X, A)
    print("1200 Schreier word and integral transfer checks")
