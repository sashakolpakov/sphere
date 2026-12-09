"""Deterministic checks of the reciprocal catalogue-selector formula."""

from random import Random


def inverse(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return out


def check(P, t, rng):
    n = P * P * t
    words = []
    for _ in range(P):
        word = [b for b in range(P) for _ in range(t)]
        rng.shuffle(word)
        words.append(word)
    L = []
    for a, word in enumerate(words):
        seen = [0] * P
        for b in word:
            L.append((a * P + b) * t + seen[b])
            seen[b] += 1
    Li = inverse(L)
    D = []
    for a in range(P):
        for b in range(P):
            for k in range(t):
                D.append((b * P + a) * t + (k if a != b else k ^ 1))
    rho = [Li[D[L[i]]] for i in range(n)]
    assert sorted(rho) == list(range(n))
    assert all(rho[i] != i and rho[rho[i]] == i for i in range(n))
    assert [j // (P * t) for j in rho] == sum(words, [])


if __name__ == "__main__":
    rng = Random(20261209)
    cases = 0
    for P in range(2, 9):
        for t in (2, 4, 6, 2 * P):
            for _ in range(25):
                check(P, t, rng)
                cases += 1
    print(f"PASS: {cases} reciprocal selectors; involution, exact conjugation and word inverse")
