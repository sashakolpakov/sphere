"""Test the fixed-output-size inverse after arbitrary changes of site names."""

from random import Random

from verify_variable_alternating_flag_marker import (
    A,
    B,
    C,
    I,
    cycles,
    inverse,
    mul,
    raw,
    triples,
)


def add(h, i, w):
    a, b, c = h
    m = len(a)
    x, y, z = w
    u = a + tuple(m + j for j in x)
    v = b + tuple(m + j for j in y)
    link = list(c) + [m + j for j in z]
    for j, s in zip(triples(a, i), triples(inverse(x), I), strict=True):
        k, r = c[j], m + z[s]
        link[j] = m + s
        link[m + s] = j
        link[k] = r
        link[r] = k
    return (u, v, tuple(link)), m + 1


def decode(X, i, piece):
    a, _, c = piece
    holes = set(triples(a, I) + triples(a, C[I]))
    found = {1: i}
    todo = [1]
    for j in todo:
        for f, g in zip(piece, X, strict=True):
            if j in holes and f == c:
                continue
            k = f[j]
            if k not in found:
                todo.append(k)
                found[k] = g[found[j]]
            assert found[k] == g[found[j]]
    assert len(found) == len(a)
    u = X[2][found[I]]
    old = list(X[2])
    for j in holes:
        old[X[2][found[j]]] = X[2][found[c[j]]]
    return (X[0], X[1], tuple(old)), u


def main():
    base = (A, B, C)
    rng = Random(50)
    for k in (2, 4, 10, 70):
        for z in (1, 2, 6):
            X, i = base, 37
            for _ in range(z):
                X, i = add(X, i, base)
            X, i = add(X, i, raw(k))
            p = mul(X[1], X[2])
            assert sum(len(row) == 8 * k + 15 for row in cycles(p)) == 2
            n = len(p)
            rel = tuple(rng.sample(range(n), n))
            X = tuple(mul(rel, mul(v, inverse(rel))) for v in X)
            i = rel[i]
            X, i = decode(X, i, raw(k))
            for _ in range(z):
                X, i = decode(X, i, base)
            assert i == rel[37] and all(
                new[rel[j]] == rel[k2]
                for new, old in zip(X, base, strict=True)
                for j, k2 in enumerate(old)
            )
    print("Recovered 12 nested substitutions after simultaneous renaming.")


if __name__ == "__main__":
    main()
