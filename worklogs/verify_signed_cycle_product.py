"""Verify the signed permutation equations and the cycle incidence rank test."""

from random import Random

from verify_commuting_grid import verify
from verify_opposite_conjugates import (
    cycles,
    defect,
    inv,
    inverse,
    mul,
    names,
    reduce_word,
)


def test(rho, R, eps):
    n = len(rho)
    I = range(n)
    J = range(2 * n)
    S = tuple(n + i for i in inv(rho)) + rho
    T = tuple(range(n, 2 * n)) + tuple(I)
    U = tuple((R[i % n] + n * ((i // n) ^ eps[i % n])) for i in J)
    K = tuple(I) + tuple(n + i for i in inv(rho))
    W = mul(K, U, inv(K))
    assert mul(S, W) == mul(W, S)
    assert mul(inv(K), S, K) == T
    assert mul(S, T)[:n] == rho
    slopes = [(1, 0) if max(row) < n else (1, -1) for row in cycles(K)]
    verify(S, W, K, slopes)
    z = [(i + 1,) for i in I] + [(-i - 1,) for i in I]
    E = [()] * n + [(rho[i] + 1,) for i in I]
    X = [reduce_word(inverse(E[i]) + E[S[i]]) for i in J]
    assert [X[K[i]] for i in J] == z
    D = [
        reduce_word(E[i] + inverse(E[W[i]]) + E[W[S[i]]] + inverse(E[S[i]])) for i in J
    ]
    pi = names(rho)
    rows = cycles(rho)
    words = []
    for i in I:
        g = rows[pi[i]]
        j = g.index(i)
        around = g[j:] + g[:j]
        prod = tuple(x + 1 for x in around)
        words.append(prod)
        index = S[i]
        got = ()
        for _ in around:
            got += E[index]
            index = inv(K)[index]
        assert got == prod and index == S[i]
        assert D[i] == reduce_word(z[U[i]] + inverse(z[i]))
        assert D[S[i]] == inverse(D[i])
        assert reduce_word(inverse(prod) + z[i]) == inverse(prod[1:])
    for i in I:
        assert reduce_word(inverse(z[i]) + inverse(words[i]) + z[i]) == inverse(
            words[rho[i]]
        )
    m = len(rows)
    direct = defect(n, [(i, R[i], *rows[pi[i]]) for i in I])
    inc = [[pi[i] for i in row] for row in cycles(R)]
    Nrows = len(inc)
    if defect(m, inc) != m - Nrows:
        assert direct
        return
    kernel = []
    for t in range(1 << m):
        x = [0] * n
        for row in cycles(R):
            val = 0
            for i in row:
                x[i] = val
                val ^= (t >> pi[i]) & 1
            if val:
                break
        else:
            right = t
            for i in I:
                if x[i]:
                    right ^= 1 << pi[i]
            kernel.append((t, right))
    radical = sum(
        all((s & r).bit_count() % 2 == 0 for s, _ in kernel) for _, r in kernel
    )
    assert radical == 1 << direct


def main():
    rng = Random(432)
    for n in range(1, 11):
        for _ in range(60):
            rho = tuple(rng.sample(range(n), n))
            R = tuple(rng.sample(range(n), n))
            test(rho, R, [rng.randrange(2) for _ in range(n)])
    print("Signed words, conjugation transports and the nullity calculation passed.")


if __name__ == "__main__":
    main()
