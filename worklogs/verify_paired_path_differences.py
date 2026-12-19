"""Check the two-block path action and its reduced interval words."""

from random import Random

from verify_odd_lists import components
from verify_positive_tree_branch_extension import cycles, cyclic_word, invert_word
from verify_positive_tree_branch_extension import inverse as iv
from verify_positive_tree_branch_extension import product as mul
from verify_twisted_square_cycles import shorten


def path(s):
    x = list(range(2 * s + 1))
    z = x.copy()
    for i in range(s):
        x[2 * i + 1], x[2 * i + 2] = 2 * i + 2, 2 * i + 1
        z[2 * i], z[2 * i + 1] = 2 * i + 1, 2 * i
    return tuple(x), tuple(z)


def c(p):
    return len(cycles(p))


def compatible(p, q):
    return (
        c(p) + c(q) + c(mul(p, iv(q))) == len(p) + 2 and len(set(components(p, q))) == 1
    )


def block_maps(x, z, y):
    n = len(x)
    a = mul(iv(z), x) + tuple(i + n for i in z)
    b = tuple((i + n) % (2 * n) for i in a)
    r = mul(iv(z), y)
    h = tuple(i + n for i in r) + iv(r)
    return a, b, h


def interval(i, j):
    return tuple(range(i + 1, j + 1)) if i <= j else invert_word(interval(j, i))


def difference_rows(y):
    w = iv(y)
    for i in range(len(y) // 2):
        yield (i + 1,) + interval((w[2 * i + 1] + 1) // 2, (w[2 * i] + 1) // 2)


def test_tree(x, z, y):
    n = len(x)
    L = mul(iv(z), x)
    m = mul(iv(y), mul(iv(z), y))
    a, b, h = block_maps(x, z, y)
    assert compatible(a, b)
    assert compatible(a, h) == compatible(m, L)
    assert compatible(b, h) == compatible(y, x)

    assert c(L) == 1 and c(x) + c(z) == n + 1
    assert labels(a, n) == [("plus", 0)] * n + [("minus", k) for k in components(z)]
    bb = components(b)
    assert bb[:n] == components(x)
    assert all(bb[h[i]] == bb[y[i]] for i in range(n))
    assert tuple(z[h[i] - n] for i in range(n)) == y
    for i, j in enumerate(y):
        assert components(a)[h[i]] == n + components(z)[j]
    return a, b, h


def labels(a, n):
    return [("plus", k) if k < n else ("minus", k - n) for k in components(a)]


def test(s, y):
    x, z = path(s)
    a, b, h = test_tree(x, z, y)
    n = len(x)
    rows = {}
    al, bl = components(a), components(b)
    for i in range(n):
        # The matched pair at i gives A(h i) = B(i) B(h i)^-1.
        d = lambda j: interval(0, (bl[j] + 1) // 2)
        rows[z[h[i] - n]] = d(i) + invert_word(d(h[i]))
        assert al[h[i]] == n + components(z)[z[h[i] - n]]
    for i, w in enumerate(difference_rows(y)):
        r = rows[2 * i] + invert_word(rows[2 * i + 1])
        assert cyclic_word(r) == cyclic_word(w)


def main():
    rng = Random(39971)
    for s in range(1, 15):
        x, z = path(s)
        n = len(x)
        L = mul(z, x)
        for _ in range(7):
            y = tuple(rng.sample(range(n), n))
            test(s, y)
            p = shorten(L, rng)
            test_tree(p, mul(p, iv(L)), y)
        test(s, L)
    for y in [(3, 1, 4, 0, 2), (2, 0, 5, 1, 6, 3, 4), (2, 0, 4, 1, 6, 8, 7, 3, 5)]:
        s = len(y) // 2
        test(s, y)
        x, z = path(s)
        assert compatible(x, y) and compatible(mul(iv(y), mul(z, y)), mul(z, x))
        assert all(len(cyclic_word(w)) >= 2 for w in difference_rows(y))
    print(
        "Verified both block actions, tree labels, cycle tests and interval word order."
    )


if __name__ == "__main__":
    main()
