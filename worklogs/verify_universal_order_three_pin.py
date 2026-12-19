"""Check coset joins, pin recovery, simultaneous prefixes and ordered relations."""

from collections import Counter
from itertools import combinations

from verify_cube_identifications import prefix
from verify_flag_origami_realization import flag_matchings, regina
from verify_four_active_sites import top
from verify_odd_lists import components
from verify_positive_tree_branch_extension import (
    cycles,
    cyclic_word,
    invert_word,
    word_rows,
)
from verify_positive_tree_branch_extension import inverse as iv
from verify_positive_tree_branch_extension import product as mul


def count(p):
    return len(cycles(p))


def test_pair(p, q):
    orbits = len(set(components(p, q)))
    assert count(p) + count(q) + count(mul(p, iv(q))) == len(p) + 2 * orbits
    return orbits


def join(a, b, c):
    d = components(a, b)
    if len(set(d)) == 1:
        return None
    i = next(i for i, j in enumerate(c) if d[i] != d[j])
    j = iv(a)[c[i]]
    assert d[i] != d[j] and components(a, c)[i] == components(a, c)[j]
    new = list(a)
    new[i], new[j] = new[j], new[i]
    new = tuple(new)
    assert test_pair(new, b) == test_pair(a, b) - 1
    assert test_pair(new, c) == test_pair(a, c)
    assert components(new, c) == components(a, c)
    assert count(new) == count(a) - 1 and prefix(a, new)
    return new


def connect(a, b, c):
    original = (a, b, c)
    while q := join(a, b, c):
        a = q
    while q := join(a, c, b):
        a = q
    while q := join(b, c, a):
        b = q
    result = (a, b, c)
    assert all(test_pair(x, y) == 1 for x, y in combinations(result, 2))
    assert all(prefix(p, q) for p, q in zip(original, result))
    return result


def successor(row):
    order = list(range(len(row)))
    for i, j in zip(row, row[1:] + row[:1]):
        order[i] = j
    return tuple(order)


def trace(p, i):
    row = [i]
    while p[row[-1]] != i:
        row.append(p[row[-1]])
    return row


def split(v, phi, r):
    (o,) = [i for i, j in enumerate(phi) if i == j]
    row = trace(v, o)[1:]
    p = list(v)
    p[o], p[row[r - 1]], p[row[-1]] = o, row[0], row[r]
    types = {row[0]: 0}
    queue = list(types)
    for i in queue:
        for j, t in ((p[i], types[i]), (phi[i], (types[i] + 1) % 3)):
            if j not in types:
                types[j] = t
                queue.append(j)
            assert types[j] == t
    assert len(types) == len(p) - 1
    return p, types


def hubs(v, phi, s, letters):
    h = len(v)
    H = tuple(range(h))
    X = tuple(i + h for i in H)
    S = X + s
    P = tuple(h + i for i in iv(phi)) + mul(s, phi)
    U = s + X
    V = H + tuple(h + i for i in v)
    assert count(S) == count(P) == 1
    assert all(prefix(p, q) for p in [U, V] for q in [S, P])
    z = [()] * h + [invert_word(x) for x in letters]
    labels = [invert_word(z[i]) + z[j] for i, j in enumerate(P)]
    for q in (H + X, U, V):
        assert not word_rows(mul(iv(q), P), labels)
    words = word_rows(phi, letters)
    inverse_words = Counter()
    for word, num in words.items():
        inverse_words[cyclic_word(invert_word(word))] += num
    assert word_rows(mul(iv(S), P), labels) == words + inverse_words


def pin(a, b, c, j):
    n = len(a)
    o = 3 * n
    phi = tuple((i + n) % o for i in range(o)) + (o,)
    old = list(a) + [n + i for i in b] + [2 * n + i for i in c] + [o]
    v = old.copy()
    r = trace(v, j)
    t = trace(v, n + j)
    v[o], v[r[-1]], v[t[-1]] = j, n + j, o
    v = tuple(v)
    w = mul(phi, mul(v, iv(phi)))
    assert test_pair(v, w) == 1
    s = successor(top(v, w))
    p, types = split(v, phi, len(r))
    assert p == old and all(types[i] == i // n for i in range(o))

    letters = [() for i in v]
    for row in cycles(v):
        if o not in row:
            for i in row:
                letters[i] = (min(row) + 1,)
    assert not letters[j] and not letters[j + n]
    triangles = Counter(
        cyclic_word(letters[i] + letters[i + n] + letters[i + 2 * n]) for i in range(n)
    )
    assert word_rows(phi, letters) == triangles
    for i in range(n):
        assert letters[i] == letters[a[i]]
        assert letters[i + n] == letters[n + b[i]]
        assert letters[i + 2 * n] == letters[2 * n + c[i]]
    hubs(v, phi, s, letters)


def main():
    ex = regina.Example3
    for tri in (
        ex.threeSphere(),
        ex.lens(5, 2),
        ex.sphereBundle(),
        ex.threeTorus(),
        ex.simplicialSphere(),
    ):
        a, b, c = connect(*flag_matchings(tri))
        N = tri.size()
        assert len(a) == 12 * N
        assert count(a) == N + 2 and count(b) == 5 * N + 1 - tri.countVertices()
        assert all(len(row) % 3 == 0 for row in cycles(a))
        assert all(len(row) % 2 == 0 for row in cycles(b))
        assert all(len(row) == 2 for row in cycles(c))
        for j in {0, N, 5 * N + 2, 12 * N - 1}:
            pin(a, b, c, j)
    print(
        "Verified the three joins, cycle counts, inverse, common prefixes and four word systems."
    )


if __name__ == "__main__":
    main()
