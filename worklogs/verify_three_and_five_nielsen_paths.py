"""Check the local path circuits and the new five-site Nielsen action."""

from itertools import product as choices
from random import Random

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


BLOCKS = {
    'U': ((1, 0), (0, 1)),
    'W': ((0, 1), (1, 0)),
    'J': ((1, 0), (1, 0)),
    'P': ((1, 0, 2), (0, 2, 1)),
}


def local_circuits(blocks, cyclic, phases):
    t, v, exits, entrances = [], [], [], []
    for name in blocks:
        a, b = BLOCKS[name]
        base = len(t)
        t.extend(base + j for j in a)
        v.extend(base + j for j in b)
        exits.append(next(((base + i, base + j) for i, j in enumerate(a) if i < j), None))
        entrances.append(next(((base + i, base + j) for i, j in enumerate(b) if i < j), None))
    n = len(t)
    d = tuple(n + i for i in inverse(t)) + product(v, product(t, inverse(v)))
    alpha = list(range(2 * n))
    for i, ph in enumerate(phases):
        j = (i + 1) % len(blocks) if cyclic else i + 1
        x, z = exits[i]
        b, c = entrances[j]
        if ph:
            b, c = c, b
        rot = [x, n + b, z, n + c]
        for a, u in zip(rot, rot[1:] + rot[:1]):
            alpha[a] = u
    return count(product(d, inverse(alpha)))


def test_local():
    for k in range(1, 7):
        for p in choices(range(2), repeat=k - 1):
            assert local_circuits('P' * k, False, p) == 1
        for p in choices(range(2), repeat=k):
            assert local_circuits('J' + 'P' * (k - 1), True, p) == 3
    for k in range(5):
        for mid in choices('JP', repeat=k):
            for p in choices(range(2), repeat=k + 1):
                assert local_circuits('U' + ''.join(mid) + 'W', False, p) == 1 + mid.count('J') % 2


def test_five():
    rng = Random(4324)
    for n in range(1, 17):
        for _ in range(8):
            t = rng.sample(range(n), n)
            unused = rng.sample(range(n), n)
            segs = [[] for _ in t]
            for cycle in cycles(t):
                segs[rng.choice(cycle)].append(unused.pop())
            for site in unused:
                segs[rng.randrange(n)].append(site)
            old = rho_of(t, segs)
            tau, nu = returns(old, n)
            Y, T, p = path_pair(old, product(nu, tau))
            m = 5 * n
            V = product(T, product(Y, T))
            new = tuple(m + i for i in p) + product(T, inverse(p))
            assert returns(new, m) == (T, V)
            assert count(product(T, product(V, product(T, V)))) == n
            a = row_perm(product(V, T))
            ao = row_perm(product(nu, tau))
            assert count(new) + count(product(a, inverse(new))) - m == count(old) + count(product(ao, inverse(old))) - n
            # Read the old image of e from the first T endpoint sent to the first V endpoint of e.
            q = inverse(p)
            def label(j):
                return j % n + (n if j // n == 2 else 0)
            assert tuple(label(q[(0 if i < n else 2) * n + i % n]) for i in range(2 * n)) == old


if __name__ == '__main__':
    test_local()
    test_five()
    print('Checked the local three-sheet cycle counts and the five-sheet encoding and recovery.')
