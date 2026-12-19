"""Verify the disagreement rule and the forced terminal systems."""

from itertools import permutations

from verify_relative_involutions import (
    binary_rank,
    components,
    compose,
    cycles,
    inverse,
)


def coordinates(j, z):
    k = compose(z, j)
    y = compose(k, k, inverse(z), inverse(k))
    w = compose(y, z)
    a = compose(inverse(z), y, z)
    assert all(p == inverse(p) for p in (y, a, j))
    assert all(len(c) in (2, 3) for c in cycles(z))
    assert compose(j, z, j) == compose(a, j, z)
    assert compose(k, k) == compose(w, j, z)
    assert compose(w, j, k) == compose(k, z)
    return k, w, a


def independent(j, z, hidden):
    k, w, a = coordinates(j, z)
    assert {w[i] for i in hidden} == hidden
    assert all(a[i] not in hidden and j[i] not in hidden for i in hidden)
    outside = {j[i] for i in hidden}
    gi = {i: (w[i] if w[i] in outside else w[j[w[i]]]) for i in outside}
    assert all(gi[i] == j[inverse(w)[j[i]]] for i in outside)
    g = {v: i for i, v in gi.items()}
    internal = set()
    for cycle in cycles(k):
        if set(cycle) <= hidden:
            internal.update(cycle)
            for i in cycle:
                assert k[k[k[i]]] == w[a[g[w[a[i]]]]]
    return internal


def close_orbit(m):
    # The terminal case of the proof, before the transitivity restriction.
    n = 5 * m
    j, z = list(range(n)), list(range(n))
    t, u, b, d, v = [[i + m * l for i in range(m)] * 8 for l in range(5)]
    for i in range(m):
        for x, y in ((t[i], d[i]), (u[i], v[i]), (b[i], b[i + 3])):
            j[x], j[y] = y, x
        z[b[i]], z[u[i]] = u[i], b[i]
        z[d[i]], z[t[i + 1]], z[v[i + 3]] = t[i + 1], v[i + 3], d[i]
    k, w, a = coordinates(j, z)
    for i in range(m):
        assert w[t[i]] == u[i] and w[u[i]] == t[i]
        assert w[b[i]] == v[i + 2] and w[d[i]] == b[i + 1] and w[v[i]] == d[i]
        assert a[t[i]] == b[i] and a[u[i + 1]] == d[i]
        assert k[t[i]] == t[i + 1]
    assert independent(j, z, set(t + u)) == set(t)
    assert len(list(components(j, w))) == (3 if m % 3 == 0 else 1)
    assert (binary_rank(k, z) == n) == (m % 3 != 0)
    return j, z


def alternatives(j, z):
    k, w, a = coordinates(j, z)
    n = len(j)
    assert binary_rank(k, z) == n
    assert len(list(components(w, j))) == len(list(components(w, a))) == 1
    short = {i for i in range(n) if w[w[i]] == i}
    independent(j, z, short)
    count = 0
    for dest in permutations(j[i] for i in sorted(short)):
        other = j.copy()
        for u, x in zip(sorted(short), dest, strict=True):
            other[u], other[x] = x, u
        if other == j:
            continue
        s = {i for i in range(n) if j[i] != other[i]}
        one = [i for i in range(n) if sum(t in s for t in [i, k[i], z[i]]) == 1]
        diff = [i for i in range(n) if other[z[other[i]]] != a[other[z[i]]]]
        assert diff and set(one) <= set(diff)
        count += 1
    return count


def check():
    total = 0
    for m in (1, 2, 3, 6):
        j, z = close_orbit(m)
        if m <= 2:
            total += alternatives(j, z)
    for j, z in (
        ([2, 5, 0, 3, 6, 1, 4], [1, 2, 0, 4, 3, 6, 5]),
        ([9, 5, 8, 10, 4, 1, 7, 6, 2, 0, 3], [1, 2, 0, 4, 5, 3, 7, 8, 6, 10, 9]),
        (
            [8, 4, 11, 6, 1, 10, 3, 9, 0, 7, 5, 2],
            [1, 2, 0, 4, 5, 3, 7, 8, 6, 10, 11, 9],
        ),
    ):
        total += alternatives(j, z)
    print(
        "Verified terminal periods 1,2,3,6 and rejected", total, "competing matchings."
    )


if __name__ == "__main__":
    check()
