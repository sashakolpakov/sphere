"""Check the alternating identity and the extra inverse cycle words."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_padded_positive_cycle_words import ONE, S3, clock, prefix
from verify_three_letter_square_root import c, inv, mul, orbits, rank2


def conjugate(a, b):
    return mul(a, b, inv(a))


def length(p):
    return len(p) - c(p)


def tree_parts(perms):
    n = len(perms[0])
    one = tuple(range(n))
    roots = list(one)
    first = []
    rest = []
    for p in perms:
        a = one
        for h in orbits(p):
            for i in h[1:]:
                l, r = roots[i], roots[h[0]]
                if l != r:
                    v = list(one)
                    v[h[0]], v[i] = i, h[0]
                    a = mul(tuple(v), a)
                    roots = [r if j == l else j for j in roots]
        first.append(a)
        rest.append(mul(inv(a), p))
        assert length(first[-1]) + length(rest[-1]) == length(p)
    assert c(mul(*first)) == 1
    result = []
    for i, b in enumerate(rest):
        after = mul(*first[i + 1 :], one)
        result.append(conjugate(inv(after), b))
        assert mul(first[i], conjugate(after, result[-1])) == perms[i]
    assert all(prefix(q, mul(*first)) for q in first)
    return first, result


def two_trees(perms):
    n = len(perms[0])
    a, b = tree_parts(perms)
    assert mul(*b) == inv(mul(*a))
    e = sum(map(length, perms)) - 2 * (n - 1)
    g, h = tree_parts(b)
    assert sum(map(length, h)) == e
    assert length(mul(*g, *a)) <= e
    assert e >= 0 and e % 2 == 0


def lift(block, arrows):
    t = len(arrows[0])
    return tuple(t * j + i for j, pi in zip(block, arrows, strict=True) for i in pi)


def test(p, r, q, s, u, v, stats, trees=False):
    n = len(p)
    one = tuple(range(n))
    H = mul(r, q, p)
    T = mul(v, u, s)
    assert c(H) == 1 and prefix(r, H) and prefix(p, H)
    assert all(length(mul(inv(x), T)) + length(x) == length(T) for x in (s, v))
    assert mul(q, v, r, u, p, s) == one
    A = lift((1, 0, 2), (s, u, v))
    B = lift((0, 2, 1), (s, u, v))
    C = lift((1, 2, 0), (mul(p, s), mul(r, u), mul(q, v)))
    F = mul(A, inv(B))
    D, E = mul(C, inv(B)), mul(C, inv(A))
    assert F == lift((1, 2, 0), (one,) * 3) and c(C) == n
    assert len(orbits(D, E)) == 1 and c(D) == c(E) == n + 1
    assert c(A) == c(B) == n + c(T) and len(orbits(A, B)) == c(T)
    assert (
        tuple(D[(0, 2, 1)[j] * n + i] % n for j in range(3) for i in one) == p + r + q
    )
    words = orbits(A) + orbits(B) + orbits(C)
    rows = []
    for i in one:
        j = mul(p, s)[i]
        k = mul(r, u)[j]
        rows.append([1 + h for h in (i, s[i], j, u[j], k, v[k])])
    assert rank2(n, rows) == rank2(3 * n, [[1 + i for i in h] for h in words]) + c(T)
    if trees:
        two_trees([q, v, r, u, p, s])
        stats["tree inverses"] += 1
    stats["lifts"] += 1
    return T, words


def square(Y, S, Z, L, stats):
    n = len(L)
    E = mul(S, inv(Y))
    H = conjugate(mul(Y, Y), L)
    r = Y
    T = mul(inv(H), r, inv(E), inv(r), E)
    p = conjugate(T, E)
    q = mul(inv(r), H, inv(p))
    T2, words = test(p, r, q, T, inv(T), T, stats, trees=n <= 4)
    assert T2 == T and S == mul(inv(T), p, T, r)
    M = mul(inv(S), inv(Y))
    K = mul(inv(S), Y, inv(L), Z)
    assert conjugate(M, T) == K
    assert conjugate(M, mul(r, E)) == S and conjugate(M, E) == Z
    stats["squares"] += 1
    if n > 4 or (n == 4 and stats["squares"] % 3):
        return
    images = set()
    for f in product(S3, repeat=n):
        z = tuple(mul(f[i], inv(f[T[i]])) for i in range(n))
        h = tuple(mul(f[i], inv(f[inv(T)[i]])) for i in range(n))
        values = z + h + z
        if all(mul(*(values[i] for i in w)) == ONE for w in words):
            images.add(tuple(inv(z[i]) for i in inv(M)))
    raw = {
        x
        for x in product(S3, repeat=n)
        if all(mul(x[i], x[S[i]]) == x[Z[i]] for i in range(n))
    }
    checks = orbits(inv(K))
    allowed = {x for x in raw if all(mul(*(x[i] for i in w)) == ONE for w in checks)}
    assert images == allowed
    if len(raw) > 1 and len(allowed) == 1:
        stats["strict on S3"] += 1
    stats["S3 comparisons"] += 1


def main():
    stats = Counter()
    rng = Random(551)
    for n in range(1, 6):
        H = clock(n)
        P = list(permutations(range(n)))
        pre = [p for p in P if prefix(p, H)]
        for Y, S in product(pre, P):
            Z = mul(inv(S), inv(Y), S, S)
            if prefix(Z, H):
                square(Y, S, Z, H, stats)
        if n <= 3:
            choices = product(pre, pre, P, P)
        else:
            choices = (
                (rng.choice(pre), rng.choice(pre), rng.choice(P), rng.choice(P))
                for _ in range(2400)
            )
        for p, r, s, v in choices:
            q = mul(inv(r), H, inv(p))
            u = mul(inv(r), inv(v), inv(q), inv(s), inv(p))
            T = mul(v, u, s)
            if all(length(mul(inv(x), T)) + length(x) == length(T) for x in (s, v)):
                test(p, r, q, s, u, v, stats, trees=True)
                stats["mixed"] += int(s != v)
    assert stats["mixed"] and stats["strict on S3"]
    print(dict(stats))


if __name__ == "__main__":
    main()
