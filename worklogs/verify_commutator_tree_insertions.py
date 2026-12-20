"""First returns and ordered products for several insertions at each tree site."""

from random import Random

from verify_all_commuting_registers import invariants
from verify_alternating_paired_products import back, literal, read
from verify_full_first_commutator import power_tree
from verify_noncrossing_conjugator import numbers
from verify_positive_three_letter_return import (
    cycles,
    inv,
    mul,
    orbits,
    perm,
    transitive,
)

P, Q, R, T = range(4)


def comm(s, v):
    return mul(s, v, inv(s), inv(v))


def insert(p, lists):
    res = list(p) + [None] * sum(map(len, lists))
    for j, items in enumerate(lists):
        t = inv(p)[j]
        for x in items:
            res[t] = x
            t = x
        res[t] = j
    return tuple(res)


def marks(s, v, red, blue):
    f = comm(s, v)
    assert cycles(f) == 1
    result = []
    for j in next(orbits(f)):
        for kind, items in (
            (T, blue[j][::-1]),
            (R, red[inv(v)[j]][::-1]),
            (Q, blue[inv(s)[f[j]]]),
            (P, red[f[j]]),
        ):
            result.extend((kind, x) for x in items)
    return result


def crossing_check(m, plus, minus):
    stack = []
    for k, x in m:
        if k in (plus, minus):
            if stack and stack[-1] == x:
                stack.pop()
            else:
                stack.append(x)
    assert not stack


def formulas(s, v, red, blue, rng):
    a, b = insert(s, red), insert(v, blue)
    d, n = len(s), len(a)
    r = n - d
    assert cycles(s) == cycles(v) == (d + 1) // 2
    assert cycles(a) == cycles(s) and cycles(b) == cycles(v)
    assert transitive(a, b)
    f = comm(a, b)
    m = marks(s, v, red, blue)
    assert len(m) == 4 * r
    crossing_check(m, P, R)
    crossing_check(m, Q, T)
    lookup = {t: i for i, t in enumerate(m)}
    c = tuple((lookup[(k - 1) % 4, x] + 1) % (4 * r) for k, x in m)
    assert cycles(c) == cycles(f)
    # Actual direction-labelled hits of extra sites in a commutator traversal.
    actual = []
    for row in orbits(f):
        current = []
        for j in row:
            i = j
            for k, w in ((T, inv(b)), (R, inv(a)), (Q, b), (P, a)):
                i = w[i]
                if i >= d:
                    current.append(lookup[k, i])
            assert i == f[j]
        assert current
        actual.extend(zip(current, current[1:] + current[:1], strict=True))
    assert dict(actual) == dict(enumerate(c))
    # A red jump labels each extra site by the difference at the blue ends.
    h = []
    stack = []
    for k, x in m:
        h.append(stack.copy())
        if k in (P, R):
            z = (x - d + 1) * (1 if k == P else -1)
            if stack and stack[-1] == -z:
                stack.pop()
            else:
                stack.append(z)
    assert not stack
    rel = []
    for x in range(d, n):
        w = h[lookup[T, x]]
        rel.append([-z for z in reversed(w)] + h[lookup[Q, x]] + [-(x - d + 1)])
    names = numbers(b)
    orig = [[names[i] + 1 for i in row] for row in orbits(a)]
    assert invariants(cycles(v), orig) == invariants(r, rel)
    for _ in range(5):
        zs = [rng.randrange(6) for _ in range(r)]
        y = [None] * cycles(v)
        rem = list(orbits(a))
        while rem:
            row = next(
                w for w in rem if sum(i < d and y[names[i]] is None for i in w) == 1
            )
            rem.remove(row)
            k = next(k for k, i in enumerate(row) if i < d and y[names[i]] is None)
            y[names[row[k]]] = back[
                read(
                    y[names[i]] if i < d else zs[i - d] for i in row[k + 1 :] + row[:k]
                )
            ]
        val = [
            read(zs[abs(i) - 1] if i > 0 else back[zs[abs(i) - 1]] for i in w)
            for w in h
        ]
        for x in range(d, n):
            assert y[names[x]] == read([back[val[lookup[T, x]]], val[lookup[Q, x]]])
        assert literal(rel, zs) == all(y[names[x]] == zs[x - d] for x in range(d, n))


def main():
    rng = Random(15923)
    for g in (1, 2, 3, 5, 8, 15):
        for r in (1, 2, 3, 7, 12, 21):
            s, v = power_tree(g, 1, rng)
            for p in [s, v]:
                z = list(orbits(p))
                for w in z:
                    rng.shuffle(w)
                if p is s:
                    s = perm(len(p), *z)
                else:
                    v = perm(len(p), *z)
            d = len(s)
            lists = []
            for _ in range(2):
                x = [[] for i in range(d)]
                for i in rng.sample(range(d, d + r), r):
                    x[rng.randrange(d)].append(i)
                lists.append(x)
            formulas(s, v, *lists, rng)
    print(
        "Verified both chord orders, all simultaneous returns and noncommuting substitutions."
    )


if __name__ == "__main__":
    main()
