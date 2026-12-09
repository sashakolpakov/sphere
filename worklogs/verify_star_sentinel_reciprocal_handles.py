"""Exact and optional native checks of the star-sentinel reciprocal batch."""

import argparse

from verify_paired_block_separator import (
    cycle, inverse, cycles, interval, first_return, split,
    insert_after, regina_check,
)


def add_pair(U, V, p, r):
    a, b = len(U), len(U) + 1
    up = U + [b, U[p]]
    up[p] = a
    vp = V + [V[r], a]
    vp[r] = b
    return up, vp, (a, b)


def source(m, i, j):
    U, V = cycle(list(range(m))), list(range(m))
    U, V, first = add_pair(U, V, i, j)
    U, V, second = add_pair(U, V, j, i)
    return U, V, (first, second)


def exact(m, i, j):
    U, V, pairs = source(m, i, j)
    n = len(U)
    assert len(cycles(U)) == 1 and len(cycles(V)) == m
    Ui = inverse(U)
    Q = [V[Ui[x]] for x in range(n)]
    assert len(cycles(Q)) == 1
    words = [0] * m + [1, -1, 2, -2]
    auxiliaries = []
    for generator, (a, b) in enumerate(pairs, 1):
        Ui = inverse(U)
        Q = [V[Ui[x]] for x in range(len(U))]
        interval(Q, a, b)
        assert interval(U, a, b) == [a, b]
        assert interval(V, b, b) == [b]
        assert words[a] == generator and words[b] == -generator
        auxiliaries.append(len(U))
        U, V = split(U, a, b), split(V, b, b)
        words = [0 if abs(x) == generator else x for x in words] + [0]
    Ui = inverse(U)
    Q = [V[Ui[x]] for x in range(len(U))]
    z, zp = auxiliaries
    assert U[i] == z and U[j] == zp
    assert Q[z] == zp and Q[zp] == z
    assert first_return(U, range(m)) == dict(enumerate(cycle(list(range(m)))))
    assert all(len([x for x in row if x < m]) <= 1 for row in cycles(V))
    assert all(U[k] not in (z, zp) for k in range(m) if k not in (i, j))
    return U, V, pairs


def native(m, i, j):
    U, V, pairs = source(m, i, j)
    n = len(U)
    u, v = inverse(U), inverse(V)
    ui = inverse(u)
    delta = [v[ui[x]] for x in range(n)]
    di = inverse(delta)
    A, B, D = [list(range(2*n)) for _ in range(3)]
    for x in range(n):
        A[x], A[n+x] = n+x, x
        B[n+x], B[x] = delta[x], n+di[x]
        D[x], D[n+u[x]] = n+u[x], x
    original = [row.copy() for row in (A, B, D)]

    def apply(a, b, d):
        nonlocal A, B, D
        Ai, Bi = inverse(A), inverse(B)
        cu = [Ai[D[x]] for x in range(len(A))]
        cv = [Bi[D[x]] for x in range(len(A))]
        cq = [Bi[A[x]] for x in range(len(A))]
        interval(cu, a, d)
        interval(cv, b, d)
        interval(cq, a, b)
        A, B, D = insert_after(A, a), insert_after(B, b), insert_after(D, d)

    for a, b in pairs:
        apply(b, b, a)
    physical = {x: n+u[x] for x in range(n)}
    for row, reference in ((A, U), (B, V)):
        ri = inverse(row)
        assert all(ri[D[physical[x]]] == physical[reference[x]] for x in range(n))
    for a, b in pairs:
        z = len(U)
        physical[z] = len(A)
        apply(physical[a], physical[b], physical[b])
        U, V = split(U, a, b), split(V, b, b)
        Ai, Bi = inverse(A), inverse(B)
        assert all(Ai[D[physical[x]]] == physical[U[x]] for x in physical)
        assert all(Bi[D[physical[x]]] == physical[V[x]] for x in physical)
    for row, old in zip((A, B, D), original):
        assert first_return(row, range(2*n)) == dict(enumerate(old))
    assert 2*len(A) == 4*m + 24
    return regina_check((A, B, D))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regina", action="store_true")
    args = parser.parse_args()
    count = 0
    for m in range(2, 9):
        for i in range(m):
            for j in range(m):
                if i != j:
                    exact(m, i, j)
                    count += 1
    print(f"PASS: {count} exact reciprocal batches, including adjacent/wrapping gaps")
    if args.regina:
        for m, i, j in ((2, 0, 1), (4, 0, 2), (6, 5, 1)):
            before, after = native(m, i, j)
            print(f"PASS native m={m}, gaps=({i},{j}): S^3, {before}->{after} tetrahedra")
