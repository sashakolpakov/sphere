"""Check the shared-transposition construction in C6 * C6."""

from collections import Counter
from itertools import combinations, product
from random import Random

from verify_basis_pinned import SYM, accepts, components, independent, joined, returns
from verify_cubic_generator_expansion import choose, expand, inverse
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs, plane


def build(a, W, R):
    U, V = expand(a, W, R)
    n = len(a)
    z, w = 3 * n, 3 * n + 1
    i = V[z]
    V = list(V) + [i + n]
    V[i], V[i + n], V[i + 2 * n], V[z] = i + 2 * n, w, z, i
    T = list(range(3 * n + 2))
    for j in range(n):
        T[j], T[n + j], T[2 * n + j] = n + j, 2 * n + j, a[j]
    T[z], T[w] = w, z
    return U[:z] + (w, z), tuple(V), tuple(T)


def check_cycle(a, W, T, V):
    n = len(a)
    pin = next(i for i in range(n) if W[i] == i)
    F = mul(a, inv(W), inv(a), W)
    v = list(F) + list(range(n, 3 * n + 2))
    v[pin], v[3 * n] = 3 * n, v[pin]
    i = v.index(a[pin])
    v[i], v[n + pin] = n + pin, v[i]
    assert tuple(v) == mul(T, inv(V), inv(T), V)


def short(S):
    t = mul(S, S, S)
    a, b = [i for i, h in enumerate(t) if i != h]
    assert t == cyc(len(S), (a, b)) and S[a] == b
    return {a, b}


def recover(U, V, stats):
    (w,) = short(U) & short(V)
    z = U[w]
    i, j, k = V[z], V[w], inv(V)[z]
    assert len({w, z, i, j, k}) == 5
    # Reuse the three-copy decoder by restoring its original pin triangle.
    keep = sorted(set(U) - {w})
    S = list(V)
    S[z], S[i], S[j], S[k] = i, j, z, k
    return keep, inverse(returns(U, keep), returns(S, keep), stats)


def check(a, W, rng, stats):
    n = len(a)
    R = choose(a, W, stats)
    U, V, T = build(a, W, R)
    B = mul(inv(V), U, V)
    check_cycle(a, W, T, V)
    assert len(U) == 3 * n + 2 and o(U, B) == 1 and c(mul(U, inv(B))) == n + 2
    assert len(T) - c(mul(U, inv(T))) == n - c(a)
    # Conjugates should contain every transposition.
    edges = [tuple(sorted(short(U)))]
    visited = set(edges)
    for i, j in edges:
        for s in (U, V):
            pair = tuple(sorted((s[i], s[j])))
            if pair not in visited:
                edges.append(pair)
                visited.add(pair)
    assert len(edges) == len(U) * (len(U) - 1) // 2

    s = mul(V, V, V)
    J, A = mul(s, V), mul(s, U, s)
    assert B == mul(inv(J), A, J)
    (shared,) = short(A) & short(B)
    assert shared in short(V) and J[shared] == shared
    L = mul(A, J, inv(A))
    assert o(A, B) == o(A, J) == o(J, L) == 1
    assert c(mul(A, inv(B))) == n and plane(J, L)
    assert mul(J, J, J) == tuple(range(len(J)))
    assert {i for i in J if J[i] == i} == short(V)
    label = components(orbs(U))
    words = orbs(V)
    links = [{label[i] for i in row} for row in words]
    owner = {}

    def match(j, seen):
        for v in links[j]:
            if v in seen:
                continue
            seen.add(v)
            if v not in owner or match(owner[v], seen):
                owner[v] = j
                return True
        return False

    assert all(match(j, set()) for j in range(len(links)))
    for i in range(len(links)):
        seen = {i}
        q = [i]
        for j in q:
            for v in links[j]:
                if owner[v] not in seen:
                    seen.add(owner[v])
                    q.append(owner[v])
        assert len(seen) == len(links)
        stats["Hall searches"] += 1
    # Noncommutative comparison on the old names after the tree equations.
    if c(a) <= 4:
        old = components(orbs(a))
        for assignment in product(SYM, repeat=c(a)):
            X = [assignment[old[i]] for i in a]
            for y in SYM:
                assert accepts(words, X * 3 + [y, y]) == (
                    accepts(orbs(W), X) and y == SYM[0]
                )
                stats["S3 checks"] += 1
    f = tuple(rng.sample(range(len(U)), len(U)))
    keep, (b, Q) = recover(mul(f, U, inv(f)), mul(f, V, inv(f)), stats)
    pos = {x: i for i, x in enumerate(keep)}
    p = [pos[f[i]] for i in range(n)]
    assert all(b[p[i]] == p[a[i]] and Q[p[i]] == p[W[i]] for i in a)
    stats["inverses"] += 1


def main():
    rng = Random(628)
    stats = Counter()
    check((0,), (0,), rng, stats)
    for n in range(1, 7):
        t = tuple(range(1, n)) + (0,)
        seen = set()
        for _ in range(130):
            A, B, C = (tuple(rng.sample(range(n), n)) for _ in range(3))
            if any(
                o(X, Y) != 1 or not plane(X, Y) for X, Y in ((A, B), (B, C), (C, A))
            ):
                A, B = t, t
                if not plane(A, C):
                    continue
            a, W = joined(A, B, C)
            label = components(orbs(a))
            for selection in combinations(orbs(W), c(a)):
                if not independent([tuple(label[x] for x in row) for row in selection]):
                    continue
                I = sorted(i for row in selection for i in row)
                key = (returns(a, I), returns(W, I))
                if key not in seen:
                    check(*key, rng, stats)
                    seen.add(key)
                if len(seen) >= 16:
                    break
            if len(seen) >= 16:
                break
    print("Intersecting transpositions", stats)


if __name__ == "__main__":
    main()
