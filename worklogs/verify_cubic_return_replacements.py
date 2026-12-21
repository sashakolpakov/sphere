"""Check the three sets of names for independent replacements of cubic returns."""

from itertools import permutations, product
from math import comb

from verify_commuting_orbit_trees import count
from verify_cross_label_components import rank
from verify_reflected_commuting_matchings import Reflected
from verify_residue_complements import clock, cycles, from_cycles, inv, length, mul
from verify_three_active_roles import two
from verify_two_block_return_endomorphism import eliminate


def check(k, z, h, *, transfer=False):
    n = len(k)
    u = tuple(range(n))
    r = inv(z)
    d = mul(k, r)
    y = mul(k, d, inv(k))
    p = mul(h, k)
    assert mul(y, k, z) == mul(k, k)
    x = tuple(range(n, 2 * n)) + u + tuple(range(2 * n, 3 * n))
    b = two(two(r, r), p)
    l = d + tuple(range(2 * n, 3 * n)) + tuple(range(n, 2 * n))
    a = tuple(2 * n + j for j in p) + inv(k) + tuple(n + j for j in r)
    assert mul(x, b) == mul(b, x)
    assert mul(a, x, l) == b
    assert count(a, l) == count(y, z, h) == 1
    assert count(l) == n + count(y)
    assert count(a) == count(mul(inv(z), h))
    assert count(mul(inv(l), a)) == count(z) + count(mul(inv(y), h))
    assert count(a) + count(l) + count(mul(inv(l), a)) == 3 * n + 2
    # Read all commuting squares with X labels -x, x, d in signed notation.
    labels = [-j - 1 for j in u] + [j + 1 for j in range(2 * n)]
    for i in range(3 * n):
        j = i % n
        squares = (labels[i], labels[l[x[i]]], -labels[b[i]], -labels[l[i]])
        dx = (n + j + 1, r[j] + 1, d[j] + 1, -j - 1)
        if i < n:
            expect = dx[-1:] + dx[:-1]
        elif i < 2 * n:
            expect = tuple(-t for t in reversed(dx))
        else:
            expect = (n + j + 1, j + 1, -n - p[j] - 1, -j - 1)
        assert squares == expect
    assert k == mul(l[:n], inv(b[:n])) and h == mul(
        tuple(j - 2 * n for j in b[2 * n :]), inv(k)
    )
    if not transfer:
        return
    swap = tuple((j + 3 * n) % (6 * n) for j in range(6 * n))
    v = Reflected(swap, mul(swap, two(x, inv(x))), two(l, inv(a)))
    assert v.b == two(b, inv(b))
    total = 0
    for i in v.paired:
        if i < n:
            v.slope(i, 2, 0)
            total += 2
        else:
            q = next(len(c) for c in cycles(p) if i - 2 * n in c)
            v.slope(i, -2, 3 * q)
            total += 2 + 3 * q
    assert total == 2 * count(z) + 2 * count(p) + 3 * n
    assert v.check() == 12 * n + total


def path_test():
    for n in range(1, 6):
        ps = list(permutations(range(n)))
        # Geodesics after right multiplication by K at order three.
        for t in ps:
            allowed = set()
            for p in ps:
                if length(mul(inv(t), p)) + length(mul(t, p)) != length(mul(t, t)):
                    continue
                fixed = [i for i in range(n) if p[i] == i]
                for subset in product((0, 1), repeat=len(fixed)):
                    allowed.add(
                        frozenset(j for j, v in zip(fixed, subset, strict=True) if v)
                    )
            expect = {
                frozenset(i for i in choices if i >= 0)
                for choices in product(*[(-1, *c) for c in cycles(t) if len(c) % 2])
            }
            assert allowed == expect
    for n in range(1, 5):
        ps = list(permutations(range(n)))
        for k, z in product(ps, repeat=2):
            y = mul(k, k, inv(z), inv(k))
            for h in ps:
                if count(y, z, h) != 1:
                    continue
                if (
                    count(y) + count(z) + count(mul(inv(y), h)) + count(mul(inv(z), h))
                    == 2 * n + 2
                ):
                    check(k, z, h)


def trees(q):
    if q == 0:
        yield None
    for i in range(q):
        yield from product(trees(i), trees(q - 1 - i))


def number(tree):
    triples = []
    pairs = []

    def visit(t):
        j = 3 * len(triples)
        triples.append((j, j + 1, j + 2))
        for pos, child in enumerate(t, 1):
            if child is not None:
                pairs.append((j + pos, visit(child)))
        return j

    visit(tree)
    k = from_cycles(triples)
    t = list(range(len(k)))
    for a, b in pairs:
        t[a], t[b] = b, a
    z = mul(tuple(t), inv(k))
    walk = [0]
    while z[walk[-1]] != 0:
        walk.append(z[walk[-1]])
    assert len(walk) == len(k)
    return tuple(walk.index(k[j]) for j in walk)


def test_trees(q):
    n = 3 * q
    z = clock(n)
    stock = set()
    for tree in trees(q):
        k = number(tree)
        assert mul(k, k) == mul(z, k, z)
        check(k, z, z, transfer=not stock)
        t = mul(z, k)
        assert t == inv(t)
        fixed = {i for i in range(n) if t[i] == i}
        assert len(fixed) == q + 2
        old = [(i + 1, k[i] + 1, -z[i] - 1) for i in range(n)]
        assert (
            n - rank([(1 << i) ^ (1 << k[i]) ^ (1 << z[i]) for i in range(n)]) == q + 1
        )
        for keep in [None, *fixed]:
            pinned = fixed - {keep}
            new = [(z[i] + 1,) if z[i] in pinned else old[i] for i in range(n)]
            eliminate(new, n)
        for a in range(n):
            stock.add(tuple((k[i - a] + a) % n for i in range(n)))
    assert len(stock) * (q + 2) * (q + 1) == n * comb(2 * q, q)
    return len(stock)


def main():
    path_test()
    print("Pin locations and labelled commuting equations passed.")
    print("Repaired roots at fixed coefficients:", [test_trees(q) for q in range(1, 7)])


if __name__ == "__main__":
    main()
