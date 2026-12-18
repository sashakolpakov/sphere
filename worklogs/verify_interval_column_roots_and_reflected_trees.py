"""Trace the cube-root interval fixture and the reflected plane-tree registration."""

from random import Random

from verify_wheel_registration_counts import compose, cycles, inverse, rank


def check_columns(rng, groups, offsets):
    n = 6 * groups
    pairs = list(range(n // 2))
    rng.shuffle(pairs)
    p = tuple(i ^ 1 for i in range(n))
    a = [None] * n
    for j in range(0, len(pairs), 3):
        block = [2 * i for i in pairs[j:j+3]]
        cycle = block + [i ^ 1 for i in block]
        for u, v in zip(cycle, cycle[1:] + cycle[:1]):
            a[u] = v
    q = inverse(compose(a, a))
    assert compose(compose(a, a), a) == p
    gates = [5 * i + port for i in range(n) for port in (0, 3)]
    e = list(range(5 * n))
    for i, j in zip(gates, gates[1:] + gates[:1]):
        e[i] = j
    row = []
    for i in range(n):
        s, t = (rng.randrange(2), rng.randrange(3)) if offsets else (0, 0)
        row.extend([5 * p[i]+3+(pos+s) % 2 for pos in range(2)])
        row.extend([5 * q[i]+(pos+t) % 3 for pos in range(3)])
    mu = {}
    for start in gates:
        x = row[start]
        while x not in gates:
            x = row[x]
        mu[start] = x
    nu = []
    for i in range(n):
        x = mu[5*i]
        while x % 5 == 0:
            x = mu[x+3]
        nu.append(x // 5)
    assert sorted(nu) == list(range(n))
    actual = []
    for perm in (row, compose(e, row)):
        for word in cycles(perm):
            value = 0
            for x in word:
                i, phase = divmod(x, 5)
                other = q[i] if phase >= 2 else p[i]
                value ^= (1 << i) ^ (1 << other)
            actual.append(value)
    changes = n - len(cycles(tuple((i+1) % n for i in nu)))
    assert n - groups - rank(actual) >= changes - groups + 1 >= 0
    if not offsets:
        assert all(mu[5*i] == 5*p[i]+3 and mu[5*i+3] == 5*p[i] for i in range(n))
        assert compose(q, compose(p, q)) == inverse(a) and compose(q, p) == tuple(a)


def check_tree(rng, k):
    turns = [[0]]
    edge = [0]
    for i in range(k):
        u = rng.randrange(len(turns))
        first, second = 2*i+1, 2*i+2
        turns[u].insert(rng.randrange(len(turns[u])+1), first)
        turns.append([second])
        edge.extend([second, first])
    rot = [None] * (2*k+1)
    for block in turns:
        for a, b in zip(block, block[1:] + block[:1]):
            rot[a] = b
    target = compose(rot, compose(edge, inverse(rot)))
    clock = compose(edge, target)
    assert len(cycles(clock)) == 1
    root = next(i for i, x in enumerate(target) if x == i)
    coords = [root]
    for _ in range(2 * k):
        coords.append(clock[coords[-1]])
    assert all(target[coords[i]] == coords[-i] and edge[coords[i]] == coords[1-i]
               for i in range(2*k+1))


def main():
    rng = Random(77199)
    for k in range(1, 65):
        check_tree(rng, k)
    for groups in range(1, 10):
        for offsets in (False, True):
            for _ in range(12):
                check_columns(rng, groups, offsets)
    print('Checked circle normalization on 64 trees and 216 marked macro transports.')


if __name__ == '__main__':
    main()
