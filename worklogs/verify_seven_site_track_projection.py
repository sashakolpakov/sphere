"""Check the physical seven-site chain and its free-factor projection."""

from itertools import permutations, product
from random import Random

from verify_adaptive_cycle_certificates import compose
from verify_clock_cycle_substitution import cycles, inverse
from verify_smoothing_complete_bigons import planar, rotation


def rank(words):
    pivots = {}
    for word in words:
        column = 0
        for m in word:
            column ^= 1 << m
        while column:
            k = column.bit_length()
            if k not in pivots:
                pivots[k] = column
                break
            column ^= pivots[k]
    return len(pivots)


def check(n, X, Y, Z):
    roles = {'x': 'tpm', 'y': 'qtpm', 'z': 'qt'}
    sites = [(i, c + h) for i in range(n) for c, hs in roles.items() for h in hs
             if not (i == 0 and h == 'm')]
    index = {site: k for k, site in enumerate(sites)}
    paired = {'x': X, 'y': Y, 'z': Z}
    # Reverse the incoming prototype lists from the positive chain (z is bivalent).
    r = rotation([[index[i, c + h] for h in reversed(hs) if (i, c + h) in index]
                  for i in range(n) for c, hs in roles.items()])
    turns = {'xp': 'yp', 'xm': 'ym', 'xt': 'yt', 'yp': 'xm', 'ym': 'xp',
             'yt': 'zt', 'yq': 'zq', 'zq': 'yq', 'zt': 'xt'}
    f = []
    for i, slot in sites:
        target = turns[slot]
        j = i
        if slot == 'yp':
            if i + 1 < n:
                j += 1
            else:
                target = 'xp'
        elif slot == 'ym':
            j -= 1
        f.append(index[paired[target[0]][j], target])
    s = compose(inverse(f), compose(r, f))
    assert planar(r, s)
    G, P, Q, T = [], [], [], []
    for row in cycles(f):
        letters = [sites[e] for e in row]
        G.append([3 * i + 'xyz'.index(slot[0]) for i, slot in letters])
        sig = letters[0][1][-1]
        if sig in 'pm':
            P.append([i for i, slot in letters if slot[0] == 'x'])
        elif sig == 'q':
            Q.append([i for i, slot in letters if slot[0] == 'y'])
        else:
            T.append([i for i, slot in letters if slot[0] == 'x'])
    V = compose(Y, Z)
    W = compose(X, compose(Z, Y))
    for observed, perm in [(Q, V), (T, W)]:
        assert sorted(i for row in observed for i in row) == list(range(n))
        for row in observed:
            assert all(perm[a] == b for a, b in zip(row, row[1:] + row[:1]))
    deficit = 3 * n - rank(G)
    assert deficit == n - rank(P) + n - len(Q) + n - len(T)
    assert (deficit == 0) == all(list(p) == list(range(n)) for p in (X, Y, Z))


def permutations_fixing_zero(n):
    return [(0, *order) for order in permutations(range(1, n))]


if __name__ == '__main__':
    rng = Random(5708)
    for n in range(2, 9):
        if n <= 4:
            fixed = permutations_fixing_zero(n)
            cases = list(product(fixed, fixed, permutations(range(n))))
        else:
            cases = []
            for _ in range(250):
                X, Y, Z = [tuple(rng.sample(range(n), n)) for _ in range(3)]
                X = (0, *(i for i in X if i))
                Y = (0, *(i for i in Y if i))
                cases.extend([(X, Y, Z), (tuple(range(n)), Y, tuple(inverse(Y)))])
            ident = tuple(range(n))
            cases.append((ident, ident, ident))
        for perms in cases:
            check(n, *perms)
        print(n, len(cases), flush=True)
