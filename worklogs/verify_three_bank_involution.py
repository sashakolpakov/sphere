"""Check the transversal, the two orders, positive words and shortening."""

from collections import Counter
from itertools import permutations, product
from math import factorial, prod

from verify_four_occurrence_square import ret
from verify_klein_loop_contractions import chain, index
from verify_three_bank_positive_conjugator import prefix
from verify_three_letter_square_root import c, inv, mul, orbits, rank2

group = [a for a in permutations(range(4)) if c(a) % 2 == 0]
INV = [group.index(inv(a)) for a in group]
MUL = [[group.index(mul(a, b)) for b in group] for a in group]


def pure(values, cycles):
    for w in cycles:
        u = 0
        for i in w:
            u = MUL[u][values[i]]
        if u:
            return False
    return True


def rotate(n, lists):
    p = list(range(n))
    for w in lists:
        for x, y in zip(w, w[1:] + w[:1], strict=True):
            p[x] = y
    return tuple(p)


def order(p, q):
    n = len(p)
    f = mul(q, inv(p))
    a = index(orbits(p))
    picked = []
    for w in orbits(f):
        nodes = []
        for i in w:
            if not nodes:
                nodes.append(i)
            elif a[nodes[0]] != a[i]:
                old = a[i]
                a = {k: (a[nodes[0]] if y == old else y) for k, y in a.items()}
                nodes.append(i)
        picked.append(nodes)
    u = mul(rotate(n, picked), p)
    assert c(u) == 1 and prefix(p, u) and prefix(q, u)


def matches(w):
    if not w:
        yield []
        return
    for k in range(1, len(w)):
        for sub in matches(w[1:k] + w[k + 1 :]):
            yield [(w[0], w[k]), *sub]


def compare(f, q, j, p, e, stats):
    d = len(p) // 4
    ids = index(orbits(f))
    images = set()
    for h in product(range(12), repeat=d):
        val = (0, *h)
        x = tuple(MUL[INV[val[ids[i]]]][val[ids[q[i]]]] for i in range(4 * d))
        if all(x[i] == x[y] for i, y in enumerate(j)):
            assert x not in images
            images.add(x)
    ids = index(orbits(q, j))
    found = set()
    for values in product(range(12), repeat=d):
        x = tuple(
            (INV[values[ids[i]]] if i != y else values[ids[i]]) for i, y in enumerate(e)
        )
        assert pure(x, orbits(q)) and all(x[i] == x[y] for i, y in enumerate(e))
        if pure(x, orbits(p)):
            found.add(x)
            if any(MUL[a][b] != MUL[b][a] for a, b in product(set(x), repeat=2)):
                stats["noncommuting"] += 1
    assert images == found
    stats["solution checks"] += 1
    return found


def shorten(p, q, e, values, stats):
    n = len(p)
    while any(len(w) > 3 for w in orbits(p)):
        w = next(w for w in orbits(p) if len(w) > 3)
        a, b = w[:2]
        k = len(p)
        h = rotate(
            k + 2, [v for v in orbits(p) if v != w] + [[a, b, k], [k + 1, *w[2:]]]
        )
        t = q + (k + 1, k)
        g = e + (k, k + 1)
        for r, s in (
            (mul(h, t), mul(p, q)),
            (mul(h, g, t, g), mul(p, e, q, e)),
            (mul(h, g, t), mul(p, e, q)),
        ):
            assert c(r) == c(s) and ret(r, range(k)) == s
        values = [(*x, INV[MUL[x[a]][x[b]]], MUL[x[a]][x[b]]) for x in values]
        assert all(pure(x, orbits(h) + orbits(t)) for x in values)
        p, q, e = h, t, g
        stats["splits"] += 1
    assert len(p) <= 10 * n // 4 and c(p) + c(q) - 1 == c(e)
    assert prefix(e, mul(p, e, q))
    order(p, q)


def case(f, j, q, stats):
    n = len(f)
    d = n // 4
    p = mul(f, q)
    assert c(f) == c(p) == c(mul(f, j)) == d + 1
    assert len(orbits(f, j)) == len(orbits(f, q)) == 1 and mul(j, q) == mul(q, j)
    order(p, q)
    ids = index(orbits(f))
    squares = orbits(j, q)
    assert all(len(w) == 4 for w in squares)
    rows = [[ids[i] + 1 for i in w] for w in squares]
    parity = int(rank2(d + 1, rows) == 1)
    total = 0
    for bits in product((0, 1), repeat=d):
        X = sorted(
            i
            for b, w in zip(bits, squares, strict=True)
            for i in (w[0] if not b else q[w[0]], j[w[0]] if not b else j[q[w[0]]])
        )
        l = tuple((j[i] if i in X else i) for i in range(n))
        e = mul(q, l, q)
        k = mul(p, e, q)
        assert mul(l, e) == j and k == mul(f, l)
        assert c(e) == c(p) + c(q) - 1
        assert (c(k) == 1) == (
            rank2(d + 1, [[ids[i] + 1, ids[l[i]] + 1] for i in X]) == 1
        )
        if d <= 4:
            count = sum(c(mul(f, rotate(n, w))) == 1 for w in matches(X))
            assert count == factorial(d - 1) * prod(
                len(set(w) & set(X)) for w in orbits(f)
            )
            stats["tree formulas"] += 1
        if c(k) != 1:
            continue
        total += 1
        assert prefix(e, k)
        values = compare(f, q, j, p, e, stats) if d <= 4 else []
        shorten(p, q, e, values, stats)
        stats["trees"] += 1
    assert total % 2 == parity and total
    stats["determinants"] += 1


def main():
    stats = Counter()
    for d in range(1, 9):
        f, j, q = chain(d)
        if c(mul(f, q)) == d + 1:
            case(f, j, q, stats)
    old = (3, 4, 5, 7, 1, 6, 2, 0)
    both = list(old + tuple(t + 8 for t in old))
    both[0], both[8] = both[8], both[0]
    for f in (old, tuple(both)):
        case(
            f,
            tuple(i ^ 1 for i in range(len(f))),
            tuple(i ^ 2 for i in range(len(f))),
            stats,
        )
    assert stats["noncommuting"] and stats["splits"]
    print(dict(stats))


if __name__ == "__main__":
    main()
