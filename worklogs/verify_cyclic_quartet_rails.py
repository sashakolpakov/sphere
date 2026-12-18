"""Check the rail differences directly against the two-matching presentation."""

from regina import engine as regina
from verify_odd_path_universal import normalize
from verify_quartet_return_trees import noncrossing, path
from verify_schreier_fibre_forests import ct, cycles, model, orbits


def orders(g):
    n = 2 * g
    b = (g * g + 1) // 2 % n
    p = [(j + b if j % 2 == 0 else j - b) % n for j in range(n)] + [n]
    delta = [j ^ 1 for j in range(n)] + [n]
    theta = [p[(p[j] + 1) % (n + 1)] for j in range(n + 1)]
    phi = list(range(n + 1))
    for j in range(n + 1):
        phi[theta[j]] = theta[delta[j]]
    return p, delta, theta, phi


def actual(g, native):
    a, u = path(g)
    m = len(a)
    n = 2 * g
    p, delta, theta, phi = orders(g)
    b = [2 * p[i // 2] + i % 2 for i in range(m)]
    v = [2 * (delta[i // 2] if i % 2 else phi[i // 2]) + i % 2 for i in range(m)]
    x = [b[i] for i in u]
    y = [b[v[j]] for j in b]
    assert ct(a, b) == 1
    assert noncrossing(v, next(cycles([u[j] for j in a])))
    assert ct(a, y) == g + 1
    names = [0] * (n + 1)
    for j in range(n):
        if j < p[j]:
            names[j], names[p[j]] = j + 1, -j - 1
    old_words = []
    for sites in orbits(a, y):
        if len(sites) % 2:
            continue
        i = min(sites)
        word = []
        while True:
            word.extend((-names[i // 2], names[y[i] // 2]))
            i = a[y[i]]
            if i == min(sites):
                break
        old_words.append(normalize(tuple(j for j in word if j)))
    new_words = []
    for j in range(n):
        k = delta[j]
        if j < k:
            word = (-names[j], names[theta[j]], -names[theta[k]], names[k])
            new_words.append(normalize(tuple(i for i in word if i)))
    assert sorted(old_words) == sorted(new_words)
    k = -2
    i = 0
    for _ in range(g):
        k = -k - (1 if i < g else -1)
        i = p[(i + g) % n]
    expected = 3 if g % 4 == 1 else 1
    assert i == 0 and abs(k + 2) == expected
    if native:
        _, rows = model(a, b, x, y)
        group = regina.GroupPresentation(m - 1, [])
        for row in rows:
            word = regina.GroupExpression()
            for letter in row:
                word.addTermLast(abs(letter) - 1, 1 if letter > 0 else -1)
            group.addRelation(word)
        group.simplify()
        assert group.countGenerators() <= 1
        ab = group.abelianisation()
        assert ab.rank() == 0 and ab.countInvariantFactors() == (expected == 3)
        if expected == 3:
            assert ab.invariantFactor(0).longValue() == 3


if __name__ == "__main__":
    for genus in range(1, 42, 2):
        actual(genus, native=genus <= 11)
    print("Rail words and cyclic orders agree, including six full native simplifications.")
