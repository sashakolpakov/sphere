"""Check the two tree word systems against the four returns on 3n sites.

Run python3 -B worklogs/verify_comparison_of_two_orders.py.
"""

from collections import Counter
from itertools import permutations, product

from verify_two_block_return_endomorphism import inv, mul, perm


def orbits(*gens):
    unseen = set(range(len(gens[0])))
    result = []
    while unseen:
        part = [min(unseen)]
        unseen.remove(part[0])
        for i in part:
            for p in gens:
                if p[i] in unseen:
                    part.append(p[i])
                    unseen.remove(p[i])
        result.append(part)
    return result


def count(p):
    return len(orbits(p))


def words(p, labels):
    return [tuple(j for i in cycle for j in labels[i]) for cycle in orbits(p)]


def cyclic(rows):
    return sorted(min(w[i:] + w[:i] for i in range(len(w))) for w in rows if w)


def nullity(n, rows):
    basis = {}
    for row in rows:
        x = 0
        for j in row:
            x ^= 1 << (abs(j) - 1)
        while x:
            i = x.bit_length()
            if i not in basis:
                basis[i] = x
                break
            x ^= basis[i]
    return n - len(basis)


def direct(n, shift, p, a, b):
    """Build the four returns first, then read the words after substitution."""
    sites = range(n)
    r = perm(3 * n, *((i, n + i) for i in sites))
    t = perm(3 * n, *((n + i, 2 * n + i) for i in sites))
    z = tuple(n + i for i in sites) + tuple(2 * n + i for i in sites) + shift
    q = tuple(2 * n + i for i in p) + tuple(n + i for i in b) + shift
    assert count(z) == 1
    assert all(count(h) + count(mul(z, inv(h))) == 3 * n + 1 for h in (r, t))
    k = mul(b, p)
    assert len(orbits(k, mul(shift, k))) == 1
    assert count(k) + count(mul(shift, k)) == n + 1
    assert mul(t, q) == tuple(n + i for i in p) + tuple(2 * n + i for i in b) + shift
    assert mul(r, inv(z), t, q) == tuple(n + i for i in p) + b + tuple(
        2 * n + i for i in sites
    )
    one = [(i + 1,) for i in sites]
    other = [(-1 - i,) for i in inv(p)]
    labels = one + other + [()] * n
    rows = words(q, labels) + words(mul(r, q), labels)
    assert cyclic(rows) == cyclic(
        words(a, one)
        + words(b, other)
        + words(mul(b, a), [one[i] + other[a[i]] for i in sites])
    )
    return rows


def tree_words(x, f, v):
    return words(x, [(i + 1,) for i in range(len(x))]) + words(
        f, [(-i - 1, j + 1) for i, j in enumerate(inv(v))]
    )


# Integer codes for the elements of the noncommutative group S_3.
S3 = tuple(permutations(range(3)))
MULT = [[S3.index(mul(g, h)) for h in S3] for g in S3]
INV = [S3.index(inv(g)) for g in S3]


def solves(values, rows):
    for row in rows:
        w = 0
        for j in row:
            i = values[abs(j) - 1]
            w = MULT[w][i if j > 0 else INV[i]]
        if w:
            return False
    return True


def recover(z, x, f, v):
    """Propagate the two directed systems of differences from a single root."""
    n = len(x)
    back = inv(v)
    s = [None] * n
    s[0] = 0
    todo = [0]
    for i in todo:
        d = MULT[z[back[i]]][INV[z[f[i]]]]
        for j, diff in [(x[i], z[i]), (f[i], d)]:
            value = MULT[INV[diff]][s[i]]
            if s[j] is None:
                s[j] = value
                todo.append(j)
            assert s[j] == value
    assert len(todo) == n
    return s


def compare_s3(x, f, v, a, b, p, rows, tree, components):
    n = len(x)
    answers = Counter()
    pins = Counter()
    for z in product(range(6), repeat=n):
        if not solves(z, tree):
            continue
        s = recover(z, x, f, v)
        first = tuple(MULT[INV[s[i]]][s[a[i]]] for i in range(n))
        second = tuple(MULT[INV[s[i]]][s[b[i]]] for i in range(n))
        assert all(first[i] == INV[second[p[i]]] for i in range(n))
        answers[first] += 1
        if all(s[orbit[0]] == 0 for orbit in components):
            pins[first] += 1
    actual = [g for g in product(range(6), repeat=n) if solves(g, rows)]
    assert pins == Counter(actual)
    assert answers == Counter({g: 6 ** (len(components) - 1) for g in actual})


def verify(shift, x, v, stats):
    n = len(shift)
    f = mul(inv(x), shift)
    p = mul(v, inv(x))
    a, b = mul(shift, p), inv(v)
    rows = direct(n, shift, p, a, b)
    tree = tree_words(x, f, v)
    components = orbits(a, b)
    k = len(components)
    ell = len(orbits(f, v))
    score = count(a) + count(b) + count(mul(b, a))
    assert score <= n + 2 * min(k, ell)
    d = nullity(n, rows)
    assert d >= n + k + ell - score
    assert nullity(n, tree) >= ell - 1
    tests = (
        k == ell
        and count(f) + count(v) + count(mul(f, v)) == n + 2 * ell
        and count(x) + count(mul(shift, v, inv(x), inv(v))) == n + 1
    )
    assert not (d == 0 and not tests)
    stats["inputs"] += 1
    if not tests:
        return
    assert score == n + 2 * k
    stats["cycle equalities"] += 1
    assert nullity(n, tree) == d + k - 1
    if n <= 4:
        compare_s3(x, f, v, a, b, p, rows, tree, components)
        stats["S3 comparisons"] += 1
        if k > 1:
            stats["disconnected S3 comparisons"] += 1


def matched_example():
    # Two independent generators including noncommuting S3 images.
    r = 4
    n = 4 * r
    shift = perm(n, list(range(n)))
    x = perm(n, *((4 * i, 4 * i + 2) for i in range(r)))
    p = tuple(j for i in range(2 * r) for j in (2 * (i ^ 2) + 1, 2 * i))
    v = mul(p, x)
    f = mul(inv(x), shift)
    a, b = mul(shift, p), inv(v)
    rows = direct(n, shift, p, a, b)
    tree = tree_words(x, f, v)
    assert len(orbits(a, b)) == len(orbits(f, v)) == 1
    assert count(a) + count(b) + count(mul(b, a)) == n + 2
    assert nullity(n, rows) == nullity(n, tree) == 2
    images = set()
    for left, right in product(range(6), repeat=2):
        s = [0]
        for value in (left, INV[left], right, INV[right]):
            s.extend([0, value, value, 0])
        assert s.pop() == 0
        z = tuple(MULT[s[i]][INV[s[x[i]]]] for i in range(n))
        assert solves(z, tree)
        assert recover(z, x, f, v) == s
        first = tuple(MULT[INV[s[i]]][s[a[i]]] for i in range(n))
        assert solves(first, rows)
        images.add(first)
    assert len(images) == 36


def main():
    stats = Counter()
    for n in range(1, 6):
        shift = perm(n, list(range(n)))
        for x in permutations(range(n)):
            if count(x) + count(mul(inv(x), shift)) != n + 1:
                continue
            for v in permutations(range(n)):
                verify(shift, x, v, stats)
    matched_example()
    print(dict(stats))


if __name__ == "__main__":
    main()
