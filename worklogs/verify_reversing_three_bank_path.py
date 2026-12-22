"""Reversed doubling, both inverses and the paired row matrix."""

from collections import Counter
from itertools import permutations, product
from math import prod

from verify_extra_word_ranks import c, clock, inv, mul, orbits, rank
from verify_matching_layers_in_the_prism import ids
from verify_positive_three_letter_return import perm
from verify_three_bank_positive_conjugator import INV, MUL, prefix, pure


def path(N):
    return tuple(perm(N, *[[i, i + 1] for i in range(h, N - 1, 2)]) for h in (1, 0))


def pairings(N):
    def visit(remaining, pairs):
        if not remaining:
            yield perm(N, *pairs)
            return
        i = min(remaining)
        for j in sorted(remaining - {i}):
            yield from visit(remaining - {i, j}, pairs + [[i, j]])

    yield from visit(set(range(N)), [])


def paired_rows(walks, matching, exception=False):
    sets = {frozenset(w) for w in walks}
    left, right, root = [], [], []
    while sets:
        a = sets.pop()
        b = frozenset(matching[i] for i in a)
        if a == b:
            root.append(a)
        else:
            sets.remove(b)
            left.append(a)
            right.append(b)
    assert len(root) == int(exception)
    return left, right, root


def determinant(M):
    return sum(
        (-1) ** sum(x > y for j, y in enumerate(p) for x in p[:j])
        * prod(M[i][p[i]] for i in range(len(M)))
        for p in permutations(range(len(M)))
    )


def path_checks(A, B, S, T, stats):
    N = len(A)
    D = mul(S, T)
    P, Q = mul(A, S), mul(B, T)
    K = mul(A, B)
    assert mul(S, P, S) == inv(P) and mul(T, Q, T) == inv(Q)
    assert mul(P, D, inv(Q)) == K
    assert mul(S, K, inv(D), S) == mul(inv(P), Q)
    assert mul(D, Q, inv(D)) == mul(S, inv(Q), S)
    assert prefix(D, K) and c(P) + c(Q) == c(D) + 1
    assert c(P) + c(Q) + c(mul(inv(P), Q)) == N + 2
    assert (mul(S, T) == mul(T, S)) == (D == inv(D))
    if all((i - S[i]) % 2 and (i - T[i]) % 2 for i in range(N)):
        folded(A, B, S, T)
        stats["parity restrictions"] += 1
    lx, rx, _ = paired_rows(orbits(D), S)
    assert all({T[i] for i in x} == y for x, y in zip(lx, rx, strict=True))
    a, b, root = paired_rows(orbits(P), S, True)
    d, e, _ = paired_rows(orbits(Q), T)
    rows = a + d + b + e
    M = [[len(r & w) for w in lx + rx] for r in rows + root]
    g = len(lx)
    assert len(rows) == 2 * g
    assert all(
        M[i][j] == M[g + i][(j + g) % (2 * g)] for i in range(g) for j in range(2 * g)
    )
    plus, minus = [
        [[M[i][j] + s * M[i][g + j] for j in range(g)] for i in range(g)]
        for s in (1, -1)
    ]
    if D == inv(D):
        for j, w in enumerate(lx):
            assert len(w) in (1, 2)
            assert sum(row[j] for row in plus) <= 2 * len(w)
    if 2 * g <= 6:
        assert determinant(M[:-1]) == determinant(plus) * determinant(minus)
    assert (rank(M, 2) == 2 * g) == (rank(plus, 2) == g)
    if rank(plus, 2) == g:
        assert len(orbits(P, Q)) == 1
        stats["binary passes"] += 1
    # Given independently renamed P,Q,D and a single endpoint image, recover S.
    rename = mul(S, B, T)
    k = mul(rename, P, D, inv(Q), inv(rename))
    p = mul(rename, P, inv(rename))
    found = {0: rename[0]}
    for _ in range(N):
        i = next(reversed(found))
        found[K[i]] = k[found[i]]
    assert tuple(found[i] for i in range(N)) == rename
    assert mul(A, inv(rename), p, rename) == S
    stats["path checks"] += 1


def raw_paths(stats):
    for N in (2, 4, 6, 8):
        A, B = path(N)
        K = mul(A, B)
        by_d = Counter()
        for S, T in product(pairings(N), repeat=2):
            D = mul(S, T)
            by_d[D] += 1
            if prefix(D, K) and c(mul(A, S)) + c(mul(B, T)) == c(D) + 1:
                path_checks(A, B, S, T, stats)
        for D, count in by_d.items():
            sizes = Counter(map(len, orbits(D)))
            assert all(t % 2 == 0 for t in sizes.values())
            assert count == prod(
                prod(range(1, t, 2)) * l ** (t // 2) for l, t in sizes.items()
            )


def check_group(P, Q, E, P1, Q1, D, stats):
    # The second bank reads inverses of the independent old generators.
    n = len(P)
    words = orbits(P) + orbits(Q)
    new = orbits(P1) + orbits(Q1)
    idx = ids(E)
    halves = [[], []]
    partial = (
        [w for w in new if all(i < n for i in w)],
        [[i - n for i in w] for w in new if all(i >= n for i in w)],
    )
    for labels in product(range(6), repeat=c(E)):
        z = tuple(labels[i] for i in idx)
        passed = pure(z, words)
        for j, w in enumerate((z, tuple(INV[x] for x in z))):
            assert pure(w, partial[j]) == passed
            if passed:
                halves[j].append(w)
        stats["individual group assignments"] += 1
        if passed and any(MUL[i][j] != MUL[j][i] for i in labels for j in labels):
            stats["noncommuting input solutions"] += 1
    for a, b in product(*halves):
        full = a + b
        assert all(full[i] == full[D[i]] for i in range(2 * n))
        assert pure(full, new)
        stats["joint group solutions"] += 1


def folded(A, B, S, T):
    N = len(A)
    C = clock(N // 2)
    V = tuple(i // 2 for i in S[::2])
    W = tuple(i // 2 for i in T[::2])
    D = mul(S, T)
    E, F = tuple(i // 2 for i in D[::2]), tuple(i // 2 for i in inv(D)[1::2])
    assert prefix(E, C) and prefix(F, C)
    assert mul(V, E) == W == mul(F, V)
    P, Q = mul(C, V), mul(V, E)
    assert c(P) + c(Q) == c(E) + 1
    assert mul(P, E, inv(Q)) == C
    assert c(mul(inv(P), Q)) == c(mul(inv(C), F)) == len(C) + 1 - c(E)
    p = mul(perm(N, [0, N - 1]), A, S)
    q = mul(B, T)
    assert P == tuple(i // 2 for i in p[::2])
    assert Q == tuple(i // 2 for i in q[::2])
    assert tuple(i // 2 for i in p[1::2]) == mul(V, inv(P), inv(V))
    assert tuple(i // 2 for i in q[1::2]) == mul(W, inv(Q), inv(W))


def gradients(P, Q, E, stats):
    C = mul(P, E, inv(Q))
    R = mul(inv(E), C)
    F = mul(Q, E, inv(Q))
    assert c(Q) + c(mul(R, Q)) + c(R) == len(E) + 2
    k = len(orbits(Q, R))
    if k != 1:
        return
    idx = ids(R)
    got = set()
    for tail in product(range(6), repeat=c(R) - 1):
        a = (0,) + tail
        h = tuple(a[i] for i in idx)
        x = tuple(MUL[h[i]][INV[h[Q[i]]]] for i in range(len(E)))
        works = all(
            MUL[INV[h[i]]][h[E[i]]] == MUL[INV[h[Q[i]]]][h[F[Q[i]]]]
            for i in range(len(E))
        )
        assert works == all(x[i] == x[E[i]] for i in range(len(E)))
        if works:
            assert pure(x, orbits(P) + orbits(Q)) and x not in got
            got.add(x)
    idx = ids(E)
    wanted = set()
    for a in product(range(6), repeat=c(E)):
        x = tuple(a[i] for i in idx)
        if pure(x, orbits(P) + orbits(Q)):
            wanted.add(x)
    assert got == wanted
    stats["gradient checks"] += 1


def double(P, Q, E, stats):
    n = len(P)

    def both(a, b):
        return a + tuple(n + j for j in b)

    P0 = both(P, inv(P))
    Q1 = both(Q, mul(E, inv(Q), inv(E)))
    D = both(E, inv(E))
    S = tuple(range(n, 2 * n)) + tuple(range(n))
    T = tuple(n + j for j in E) + inv(E)
    assert mul(S, T) == D
    tau = perm(2 * n, [0, P0[S[0]]])
    P1 = mul(tau, P0)
    first, second = mul(P1, S), mul(T, inv(Q1))
    assert mul(first, second) == mul(P1, D, inv(Q1))
    assert c(mul(first, second)) == 1
    check_group(P, Q, E, P1, Q1, D, stats)
    gradients(P, Q, E, stats)
    if Q == inv(Q) and all(i != j for i, j in enumerate(Q)):
        assert mul(second, T) == mul(T, second)
        assert all(i != j for i, j in zip(second, T, strict=True))
        stats["commuting B,T"] += 1
    order = [0]
    for j in range(1, 2 * n):
        order.append((second if j % 2 else first)[order[-1]])
    order = tuple(order)
    assert len(set(order)) == 2 * n

    def renamed(p):
        return mul(inv(order), p, order)

    A, B = path(2 * n)
    assert renamed(first) == A and renamed(second) == B
    s, t = renamed(S), renamed(T)
    assert all((i - s[i]) % 2 and (i - t[i]) % 2 for i in range(2 * n))
    path_checks(A, B, s, t, stats)
    # Decode with the path endpoint 0 and the two original prefixes alone.
    p = mul(perm(2 * n, [0, 2 * n - 1]), A, s)
    q = mul(B, t)
    d = mul(s, t)
    sites = {0: 0}
    todo = [0]
    for i in todo:
        for a, b in ((P, p), (Q, q)):
            if a[i] not in sites:
                todo.append(a[i])
                sites[a[i]] = b[sites[i]]
            assert sites[a[i]] == b[sites[i]]
    assert len(sites) == n == len(set(sites.values()))
    old = {j: i for i, j in sites.items()}
    assert tuple(old[d[sites[i]]] for i in range(n)) == E
    stats["commuting lifts" if E == inv(E) else "other lifts"] += 1


def main():
    stats = Counter()
    raw_paths(stats)
    for n in range(1, 5):
        L = clock(n)
        perms = list(permutations(range(n)))
        nc = [p for p in perms if prefix(p, L)]
        for P, Q in product(nc, repeat=2):
            if len(orbits(P, Q)) != 1:
                continue
            for E in perms:
                if c(E) != c(P) + c(Q) - 1:
                    continue
                K = mul(P, E, inv(Q))
                if c(K) == 1 and prefix(E, K):
                    double(P, Q, E, stats)
    assert stats["commuting lifts"] and stats["other lifts"]
    assert stats["binary passes"] and stats["noncommuting input solutions"]
    print(dict(stats))


if __name__ == "__main__":
    main()
