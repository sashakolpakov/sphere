"""Verify parallel copies, their noncommuting transports and signed expansions."""

from itertools import product
from random import Random

from verify_alternating_paired_products import (
    back,
    check_det,
    literal,
    read,
    relations,
    table,
)
from verify_paired_activations import det
from verify_positive_three_letter_return import cycles, inv, mul, orbits, perm


def plane(R, P):
    C = mul(P, R, inv(P))
    return (
        len(list(orbits(R, C))) == 1 and 2 * cycles(R) + cycles(mul(R, C)) == len(R) + 2
    )


def expand(R, P, cycle, width):
    # Name the first lifted orbit by the old names. It is physically
    # first and last at alternating contacts.
    n = len(R)
    assert len(cycle) % 2 == 0
    size = n + (width - 1) * len(cycle)
    bundle = [[i] for i in range(n)]
    for j, i in enumerate(cycle):
        assert P[i] == cycle[(j + 1) % len(cycle)]
        a = n + (width - 1) * j
        block = [i, *range(a, a + width - 1)]
        bundle[i] = block if j % 2 == 0 else block[::-1]
    r, p = [-1] * size, [-1] * size
    for i, block in enumerate(bundle):
        for k, v in enumerate(block):
            r[v] = block[k + 1] if k + 1 < len(block) else bundle[R[i]][0]
            p[v] = bundle[P[i]][-1 - k]
    assert tuple(p[:n]) == P
    assert all(j == R[i] for i, j in enumerate(first_return(r, n)))
    assert cycles(p) == cycles(P) + width - 1
    assert plane(r, p) == plane(R, P)
    return tuple(r), tuple(p), bundle


def first_return(p, n):
    for i in range(n):
        j = p[i]
        while j >= n:
            j = p[j]
        yield j


def power(x, a):
    return read([x if a >= 0 else back[x]] * abs(a))


def transport(A, D, n, rng):
    # Arbitrary noncommutative letters of S3, with a cut just before
    # returning to contact zero. Check closure instead of assuming it.
    W = read(reversed(A))
    if table[W][D] != table[D][W]:
        return False, False
    y = [rng.randrange(6) for _ in range(2 * n - 1)]
    y.append(read([back[read(y)], power(W, -n), D]))
    assert read([power(W, n), *y]) == D
    A0 = list(A)
    channels = [[] for _ in A]
    for i, v in enumerate(y):
        assert read(reversed(A)) == W
        X = [v]
        for a in A:
            X.append(table[a][X[-1]])
        assert X[-1] == table[W][v]
        for j, ch in enumerate(channels):
            ch.append(X[j if i % 2 == 0 else len(A) - 1 - j])
        # Apply each individual square, without prefix products.
        A = [table[back[X[j]]][X[j + 1]] for j in reversed(range(len(A)))]
        W = read([back[v], W, v])
        assert read(reversed(A)) == W
    for a, values in zip(A0, channels, strict=True):
        assert read([power(a, n), *values]) == D
    central = all(table[a][D] == table[D][a] for a in A0)
    assert (A == A0) == central
    noncommuting = any(table[a][b] != table[b][a] for a in A0 for b in A0)
    return central and noncommuting, not central


def signed_family(t, rng):
    R = perm(3, (0, 1, 2))
    P = perm(3, (1, 2))
    r, p, bundles = expand(R, P, [1, 2], t)
    assert plane(r, p)
    assert all(len(c) == 2 for c in list(orbits(p))[1:])
    for eps in (1, -1):
        signs = [1] * ((t + eps) // 2) + [-1] * ((t - eps) // 2)
        rng.shuffle(signs)
        k = [0] + [1 + s for s in signs]
        base = [0, 1 + eps]
        assert check_det(r, p, k) == check_det(R, P, base)
        if t > 1:
            gram = [
                [signs[i] * (i == j) + signs[-1] for j in range(t - 1)]
                for i in range(t - 1)
            ]
            assert abs(det(gram)) == 1
        if t == 3:
            # Include a nontrivial old solution set to test uniqueness.
            old = relations(R, P, base)
            lifted = relations(r, p, k)
            models = {x for x in product(range(6), repeat=3) if literal(old, x)}
            assert (len(models) == 1) == (eps == 1)
            for x in product(range(6), repeat=len(r)):
                if literal(lifted, x):
                    models.remove(tuple(x[row[0]] for row in bundles))
            assert not models


def main():
    rng = Random(31627)
    noncommuting = failed = 0
    for n in (1, 2, 3, 7):
        for t in range(1, 8):
            for _ in range(30):
                A = [rng.randrange(6) for _ in range(t)]
                for D in range(6):
                    good, bad = transport(A, D, n, rng)
                    noncommuting += good
                    failed += bad
    assert noncommuting and failed
    for t in (1, 3, 5, 7, 9, 13):
        signed_family(t, rng)
    print("Checked parallel rotations, signed kernels and S3 solution bijections.")
    print(noncommuting, "noncommuting closures and", failed, "rejected closures.")


if __name__ == "__main__":
    main()
