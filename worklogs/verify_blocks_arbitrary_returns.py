"""Test block returns on arbitrary cycles of contracted free-mother actions."""

from collections import Counter
from fractions import Fraction
from itertools import permutations
from random import Random

from verify_four_cycle_kernel import BLOCK, generated, valid
from verify_registration_blocks import rank
from verify_two_hub_rotations import inv, mul, orbs


def read(U, V, W, blocks, rng, stats):
    n = len(W)
    A = inv(U)
    E = mul(A, V)
    X = mul(A, W)
    Y = mul(inv(V), W)
    assert mul(X, inv(Y)) == E
    assert valid(X, Y, W)
    vertices = orbs(E)
    q = len(vertices)
    cycles = orbs(W)
    assert len(cycles) == q
    v = {i: j for j, orb in enumerate(vertices) for i in orb}

    def edge(i, j):
        return (1 << v[i]) ^ (1 << v[A[j]])

    sums = []
    for C in cycles:
        z = x = 0
        for i in C:
            z ^= edge(i, i)
            x ^= edge(i, W[i])
        assert z == x
        sums.append(z)
    assert rank(sums) == q - 1
    retained = [C for C in cycles if all(blocks[i] == blocks[A[i]] for i in C)]
    cut = sum(blocks[i] != blocks[A[i]] for i in range(n))
    assert len(retained) >= q - cut
    phi = tuple(rng.sample(range(n), n))
    T = mul(phi, X, inv(phi))
    F = mul(phi, E, inv(phi))
    assert mul(T, inv(mul(phi, Y, inv(phi)))) == F

    def record(order):
        out = {b: [] for b in order}
        vectors = []
        partial = []
        for C in retained:
            last = max((blocks[i] for i in C), key=order.index)
            z = 0
            for i in C:
                if blocks[i] != last:
                    continue
                j, l = W[i], 1
                while blocks[j] != last:
                    j, l = W[j], l + 1
                out[last].append((i, A[j], l))
                vectors.append(edge(i, j))
                z ^= edge(i, i)
            partial.append(z)
        return out, rank(vectors), rank(partial)

    parts = set(blocks)
    w = sum(Fraction(1, len({blocks[i] for i in C})) for C in retained)
    avg = Fraction(0)
    for j, order in enumerate(permutations(sorted(parts)), 1):
        out, r, t = record(order)
        assert t <= r
        avg += t
    assert avg / j >= w - 1
    order = rng.sample(sorted(parts), len(parts))
    out, r, t = record(order)
    forward = {}
    reverse = {}

    def install(i, a):
        for _ in range(len(vertices[v[i]])):
            assert forward.get(i, a) == a and reverse.get(a, i) == i
            forward[i] = a
            reverse[a] = i
            i, a = E[i], F[a]

    for orb in vertices:
        if len({blocks[i] for i in orb}) > 1:
            install(orb[0], phi[orb[0]])
    roots = 0
    Ti = inv(T)
    assert sum(l for batch in out.values() for i, j, l in batch) <= n
    for b in order:
        known = set(forward)
        known_inv = set(reverse)
        left = list(out[b])
        while True:
            for a, (i, j, l) in enumerate(left):
                if i in forward or j in forward:
                    left.pop(a)
                    backwards = j in forward and (i not in forward or rng.randrange(2))
                    if backwards:
                        i, j = j, i
                    step, op = (Ti, A) if backwards else (T, U)
                    x = step[forward[i]]
                    for _ in range(l - 1):
                        assert x in known_inv
                        y = op[reverse[x]]
                        assert y in known
                        x = step[forward[y]]
                    install(j, x)
                    stats["traversals", bool(backwards), l > 1] += 1
                    break
            else:
                candidates = [
                    i for i in range(n) if blocks[i] == b and i not in forward
                ]
                if not candidates:
                    break
                i = rng.choice(candidates)
                install(i, phi[i])
                roots += 1
        assert not left
    assert roots <= q - r
    assert tuple(forward[i] for i in range(n)) == phi
    assert mul(U, inv(phi), T, phi) == W
    stats["tests"] += 1


def main():
    stats = Counter()
    rng = Random(5342987)
    for n in range(1, 33):
        for _ in range(5):
            U, V, W = BLOCK[1:] if n == 12 else generated(n, rng)
            for A, P, Q in ((U, V, W), (inv(U), mul(inv(U), W), mul(inv(U), V))):
                k = rng.randint(2, 4)
                for choice in (rng.choices(range(k), k=n), [0] * n):
                    read(A, P, Q, choice, rng, stats)
                names = {i: rng.randrange(k) for i in range(n)}
                for orb in orbs(A):
                    for i in orb:
                        names[i] = names[orb[0]]
                read(A, P, Q, [names[i] for i in range(n)], rng, stats)
    for backwards in (True, False):
        assert stats["traversals", backwards, True] > 0
    print(stats)


if __name__ == "__main__":
    main()
