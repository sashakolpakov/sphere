"""Check the three-subdivision rule and positive partial permutation chart."""

from collections import Counter

from verify_involution_square_trees import (
    address,
    construct,
    cycles,
    flag_matchings,
    inverse,
    product,
    regina,
)
from verify_visible_component_pins import orbit_labels


def add_three(b, c, p):
    n, q = len(b), b[p]
    assert q != p
    bb = list(b) + list(range(n, n + 6))
    for i, j in [(p, n), (n + 1, n + 2), (n + 3, n + 4), (n + 5, q)]:
        bb[i], bb[j] = j, i
    cc = c + tuple(n + (i ^ 1) for i in range(6))
    return tuple(bb), cc


def chart(b, c):
    d = product(c, b)
    z = product(b, d)
    y = product(d, inverse(c))
    assert product(b, z) == d
    assert product(b, product(y, b)) == product(z, product(b, inverse(z)))
    assert orbit_labels(y, z)[1] == 1
    assert sum(len(cycles(p)) for p in [y, z, product(y, z)]) == len(d) + 2
    return d, y, z


def signs(b, z):
    values = {0: 1}
    queue = [0]
    for i in queue:
        for j, s in [(z[i], 1), (b[i], -1)]:
            if i != j and j not in values:
                values[j] = s * values[i]
                queue.append(j)
            if i != j:
                assert values[j] == s * values[i]
    assert len(values) == len(b)
    return values


def check_chart(b, c):
    d, y, z = chart(b, c)
    eps = signs(b, z)
    assert all(len(t) in (2, 3) for t in cycles(z))
    assert all(len(t) in (12, 13, 14, 15, 16, 18, 24, 25, 26) for t in cycles(d))
    for i in range(len(b)):
        if b[i] == i:
            if eps[i] > 0:
                eps = {j: -s for j, s in eps.items()}
            break
    assert all(eps[i] < 0 for i in range(len(b)) if b[i] == i)
    left = [i for i in range(len(b)) if eps[i] > 0 and i != b[i]]
    right = [b[i] for i in left]
    epos, eneg = [list(map(d.__getitem__, row)) for row in [left, right]]
    assert list(map(y.__getitem__, epos)) == eneg
    g = regina.GroupPresentation(len(left))
    ids = {i: k for k, pair in enumerate(zip(left, right)) for i in pair}
    p = {k: ids[z[i]] for k, i in enumerate(left) if z[i] in ids}
    r = {k: ids[z[i]] for k, i in enumerate(right) if z[i] in ids}
    for partial in [p, r]:
        assert len(set(partial.values())) == len(partial)
        for i, j in partial.items():
            assert i != j
            if j in partial and partial[j] != i:
                assert partial[partial[j]] == i
    q = len(left)
    f = len(b) - 2 * q
    assert len(p) == q and len(r) == q - f
    tails = set(p) - set(r)
    starts = set(p) - set(r.values())
    assert {r[i] for i in starts} == tails
    closed = r | {r[i]: i for i in starts}
    perms = [tuple(h[i] for i in range(q)) for h in [p, closed]]
    for h in perms:
        assert Counter(map(len, cycles(h))) == {2: q // 3, 3: q // 9}
    assert orbit_labels(*perms)[1] == 1
    signs_x = {i: eps[i] for i in ids}
    for k, (i, j) in enumerate(zip(left, right)):
        assert z[i] == left[p[k]] if k in p else b[z[i]] == z[i]
        assert z[j] == right[r[k]] if k in r else b[z[j]] == z[j]
        # Column of X^t E and ZX + XQ = E, using signed unit vectors.
        col = Counter()
        for v, s in [(d[i], 1), (d[j], -1)]:
            if v in ids:
                col[ids[v]] += s * signs_x[v]
        assert all(t < 0 for t in col.values())
        assert dict(col) == {
            v: -m for v, m in Counter(x[k] for x in (p, r) if k in x).items()
        }
        vec = Counter()
        for v, s in [(z[i], 1), (z[j], -1), (d[i], -1), (d[j], 1)]:
            vec[v] += s
        for h, t in col.items():
            vec[left[h]] += t
            vec[right[h]] -= t
        assert all(v == 0 for v in vec.values())
        word = regina.GroupExpression()
        word.addTermLast(k, -1)
        for partial in (p, r):
            if k in partial:
                word.addTermLast(partial[k], 1)
        g.addRelation(word)
    g.simplify()
    assert g.countGenerators() == 0
    for links, first, second in [(epos, p, r), (eneg, r, p)]:
        back = {v: i for i, v in enumerate(links) if v in ids}
        induced = {i: back[z[v]] for v, i in back.items() if z[v] in back}
        h = {v: i for i, v in first.items()}
        compose = {
            i: h[second[v]] for i, v in first.items() if v in second and second[v] in h
        }
        assert induced == compose
    for real, first, second, one, two in [
        (left, p, r, epos, eneg),
        (right, r, p, eneg, epos),
    ]:
        found = {v: two[i] for i, v in second.items()}
        prev = inverse(z)
        for i in range(len(real)):
            if i not in first:
                found[i] = prev[one[i]]
        while len(found) < len(real):
            before = len(found)
            for i, v in first.items():
                if v in found:
                    found[i] = prev[found[v]]
            assert len(found) > before
        assert real == [found[i] for i in range(len(real))]
    return len(left), len(p), len(r)


def test():
    for sph in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        ranks = flag_matchings(sph)
        m = len(ranks[0])
        rows = (tuple(range(m)), *ranks)
        b, _, z, _, _ = construct(tuple(rows[i] for i in (3, 0, 2, 1)))
        c = product(b, product(z, b))
        for i in range(m):
            p = address(24, i, m)
            assert b[p] == p + 1
            b, c = add_three(b, c, p)
            chart(b, c)
        q, s, t = check_chart(b, c)
        n = sph.size()
        assert 432 * n <= len(b) < 492 * n and q == 216 * n
        print("N, sites, pairs, p arrows, r arrows", n, len(b), q, s, t)


if __name__ == "__main__":
    test()
