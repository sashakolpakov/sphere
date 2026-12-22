"""Check the positive triple on the additional square words in S3."""

from collections import Counter
from itertools import permutations, product

from verify_extra_word_ranks import c, clock, indicator, inv, mul, orbits, prefix, rank
from verify_matching_layers_in_the_prism import GROUP, ONE, pure, word_test


def functions(n, parts):
    """One value per part, common right multiplier fixed."""
    h = {i: r for r, part in enumerate(parts) for i in part}
    for tail in product(GROUP, repeat=len(parts) - 1):
        values = (ONE,) + tail
        yield tuple(values[h[i]] for i in range(n))


def on_parts(w, parts):
    return all(len({w[i] for i in row}) == 1 for row in parts)


def arrows(w, V):
    return tuple(mul(w[j], inv(w[i])) for i, j in enumerate(V))


def check(L, Y, Z, S, stats):
    n = len(L)
    F = mul(inv(Y), Z)
    D, X = mul(inv(Z), S), mul(inv(Y), S)
    E, U = mul(inv(Z), L, inv(Y), Z), mul(inv(Z), L)
    W = mul(U, X)
    assert W == mul(E, D) and F == mul(X, inv(D)) == mul(inv(U), E)
    if any(
        c(r) + c(s) + c(W) != n + 2 * len(orbits(r, s)) for r, s in [(E, D), (U, X)]
    ):
        return
    for A, B in [(E, U), (E, W), (U, W)]:
        assert c(A) + c(B) + c(mul(inv(A), B)) == n + 2 * len(orbits(A, B))
    H, J, A, T, P = [
        orbits(*p) for p in [(Y, Z), (Y, Z, S), (D, X), (U, E), (D, E, X, U)]
    ]
    assert c(F) == len(H) + len(T) - 1
    assert len(orbits(Y, Z, U, E)) == 1
    V = inv(U)
    predicted = set()
    constancy = True
    words = orbits(W)
    for w in functions(n, H):
        x = tuple(mul(inv(w[i]), w[S[i]]) for i in range(n))
        assert all(mul(x[i], x[S[i]]) == x[Z[i]] for i in range(n))
        if not word_test(x, words):
            continue
        y = arrows(w, V)
        assert y not in predicted
        predicted.add(y)
        constancy &= on_parts(w, J)
    direct = pure(E) & pure(U) & pure(W)
    assert direct == predicted
    gradients = {arrows(f, V) for f in functions(n, A)}
    assert gradients <= direct and len(gradients) == len(GROUP) ** (len(A) - len(P))
    stats["plane"] += 1
    if len(A) != len(J) + len(P) - 1:
        return
    assert constancy == (direct == gradients)
    stats["tree"] += 1
    if not constancy:
        return
    stats["positive"] += 1
    stats["positive genus"] += int(len(A) > len(H))
    stats["nontrivial pins"] += int(len(A) > len(P))
    rows = [
        [int(i == z) + int(S[i] == z) - int(Z[i] == z) for z in range(n)]
        for i in range(n)
    ]
    if rank(rows + indicator(n, words), 2) < n:
        stats["positive but extra binary kernel"] += 1


def main():
    stats = Counter()
    for n in range(1, 6):
        L = clock(n)
        perms = list(permutations(range(n)))
        for Y in perms:
            if not prefix(Y, L):
                continue
            for S in perms:
                Z = mul(inv(S), inv(Y), S, S)
                if prefix(Z, L):
                    check(L, Y, Z, S, stats)
    assert stats["positive genus"] and stats["nontrivial pins"]
    print(dict(stats))


if __name__ == "__main__":
    main()
