"""Small algebra checks for two coefficient actions on one return word."""

from itertools import combinations, permutations, product

from verify_relative_involutions import (
    binary_rank,
    components,
    compose,
    cycles,
    inverse,
)

S = list(permutations(range(3)))
E = S[0]
INV = {a: tuple(inverse(a)) for a in S}
M = {(a, b): tuple(compose(a, b)) for a in S for b in S}


def cycle_index(p):
    labels = [None] * len(p)
    for t, cycle in enumerate(cycles(p)):
        for i in cycle:
            labels[i] = t
    return labels


def lift_labels(p):
    """Only tuples whose products on p cycles are the identity."""
    groups = list(cycles(p))
    for values in product(S, repeat=len(p) - len(groups)):
        x = [E] * len(p)
        source = iter(values)
        for cycle in groups:
            total = E
            for i in cycle[:-1]:
                x[i] = next(source)
                total = M[total, x[i]]
            x[cycle[-1]] = INV[total]
        yield tuple(x)


def det(matrix):
    if not matrix:
        return 1
    return sum(
        (-1) ** i * a * det([r[:i] + r[i + 1 :] for r in matrix[1:]])
        for i, a in enumerate(matrix[0])
        if a
    )


def trees(j, z):
    left, right = map(cycle_index, (j, z))
    a = max(left) + 1
    b = max(right) + 1
    for chosen in combinations(range(len(j)), a + b - 1):
        labels = list(range(a + b))
        for i in chosen:
            old, new = labels[left[i]], labels[a + right[i]]
            labels = [new if x == old else x for x in labels]
        if len(set(labels)) == 1:
            yield frozenset(chosen)


def rel(x, k, z, i):
    return M[x[i], x[k[i]]] == x[z[i]]


def check(j, z):
    n = len(j)
    names = range(n)
    ji, zi = inverse(j), inverse(z)
    k = compose(z, ji)
    y = compose(k, k, zi, inverse(k))
    w = compose(inverse(y), z)
    r = compose(k, zi, inverse(k))
    assert compose(inverse(r), j) == w
    assert compose(ji, z, ji) == compose(zi, y, z, ji, z)
    assert compose(inverse(k), inverse(k)) == compose(j, inverse(k), r)
    assert compose(inverse(k), inverse(k), inverse(r), k) == j
    for a, b in ((y, z), (j, r)):
        assert len(list(components(a, b))) == 1
        assert sum(len(list(cycles(p))) for p in [a, b, w]) == n + 2
    u = cycle_index(w)
    v = max(u) + 1
    all_trees = set(trees(j, z))
    assert all_trees and all(len(t) == n - v + 1 for t in all_trees)
    matrix = []
    for i in names:
        a, b, c = ji[i], ji[k[i]], ji[z[i]]
        word = [u[t] for t in (i, a, k[i], b, c, z[i])]
        matrix.append(
            [
                sum((-1) ** (l + 1) for l, d in enumerate(word) if d == s)
                for s in range(1, v)
            ]
        )
    minors = set()
    for deleted in combinations(names, n - v + 1):
        d = abs(det([row for i, row in enumerate(matrix) if i not in deleted]))
        if frozenset(deleted) in all_trees:
            minors.add(d)
        else:
            assert d == 0
    assert len(minors) == 1 and (next(iter(minors)) % 2 == 1) == (
        binary_rank(k, z) == n
    )
    original = {x for x in lift_labels(ji) if all(rel(x, k, z, i) for i in names)}
    if n <= 5:
        assert original == {
            x for x in product(S, repeat=n) if all(rel(x, k, z, i) for i in names)
        }
    reduced = set()
    for values in product(S, repeat=v - 1):
        h = [(E, *values)[index] for index in u]
        x = tuple(M[INV[h[i]], h[ji[i]]] for i in names)
        yi = inverse(y)
        dual = tuple(M[h[i], INV[h[yi[i]]]] for i in names)
        bad = {i for i in names if not rel(x, k, z, i)}
        assert {k[z[i]] for i in bad} == {
            i for i in names if not rel(dual, inverse(k), r, i)
        }
        assert all((not bad) == (bad <= tree) for tree in all_trees)
        if not bad:
            assert x not in reduced
            reduced.add(x)
    assert reduced == original
    nonabelian = any(M[a, b] != M[b, a] for x in original for a in x for b in x)
    return len(all_trees), len(original), nonabelian


def alignment():
    # Independent names in the two pairs. Two cycles of each length.
    z = [2, 4, 1, 5, 3, 0]
    j = [1, 0, 3, 2, 5, 4]
    k = compose(z, inverse(j))
    y = compose(k, k, inverse(z), inverse(k))
    w = compose(inverse(y), z)
    p = [2, 0, 4, 5, 3, 1]
    v = compose(p, inverse(w), inverse(p))
    j0 = compose(p, j, inverse(p))
    left, right = (list(cycles(a)) for a in (w, v))
    assert sorted(map(len, left)) == [1, 1, 2, 2]
    offsets = [next(d.index(p[c[0]]) for d in right if p[c[0]] in d) for c in left]
    found = []
    for order in permutations(right):
        if list(map(len, order)) != list(map(len, left)):
            continue
        a = [None] * len(p)
        for src, dest, offset in zip(left, order, offsets, strict=True):
            for t, i in enumerate(src):
                a[i] = dest[(offset - t) % len(dest)]
        assert compose(a, w) == compose(inverse(v), a)
        j1 = compose(inverse(a), j0, a)
        b = compose(z, inverse(j1))
        assert (compose(b, b) == compose(y, b, z)) == (
            compose(inverse(j1), z, inverse(j1))
            == compose(inverse(z), y, z, inverse(j1), z)
        )
        found.append(a)
    assert len(found) == 4 and p in found
    return len(found)


if __name__ == "__main__":
    cases = [
        ([0], [0]),
        ([1, 2, 0, 3], [0, 3, 1, 2]),
        ([2, 3, 0, 1, 4], [1, 0, 4, 2, 3]),
        ([1, 0, 3, 2, 5, 4], [2, 4, 1, 5, 3, 0]),
        ([1, 0, 3, 2, 5, 4, 7, 6], [0, 2, 4, 5, 1, 6, 7, 3]),
    ]
    results = [check(*case) for case in cases]
    assert results[2][1] == 1 and results[3][2] and results[4][2]
    print("Trees, S3 homomorphisms, nonabelian image", results)
    print("Cycle alignments", alignment())
