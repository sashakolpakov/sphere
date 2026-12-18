"""Direct deleted-square checks for the odd-dihedral and three-sheet seeds."""

from itertools import product
from math import gcd

from regina import engine as regina

from verify_tree_shore_positive_cycles import compose, cycles, inverse


def square_rows(x, r, y):
    x_back, y_back = inverse(x), inverse(y)
    return [(i, y_back[i], r[y_back[i]], x_back[i]) for i in range(len(x))]


def presentation(rows, omitted):
    group = regina.GroupPresentation(len(rows) - 1)
    for i, row in enumerate(rows):
        if i == omitted:
            continue
        word = regina.GroupExpression()
        for sheet, sign in zip(row, (1, -1, 1, -1)):
            if sheet:
                word.addTermLast(sheet - 1, sign)
        group.addRelation(word)
    group.simplify()
    return group


def rooted_code(p, q):
    sites = [0]
    names = {0: 0}
    code = []
    for i in sites:
        for j in (p[i], q[i]):
            if j not in names:
                names[j] = len(sites)
                sites.append(j)
            code.append(names[j])
    assert len(sites) == len(p)
    assert sum(len(cycles(v)) for v in (p, q, compose(p, q))) == len(p) + 2
    return tuple(code)


def check(x, r, y, s, holes):
    assert s == compose(r, compose(inverse(y), x))
    assert rooted_code(x, r) == rooted_code(y, s)
    rows = square_rows(x, r, y)
    for hole in holes:
        assert presentation(rows, hole).countGenerators() == 0


def dihedral(n, a):
    x = tuple((i + 1) % n for i in range(n))
    r = tuple((1 - i) % n for i in range(n))
    y = tuple((i + a) % n for i in range(n))
    s = tuple((a - i) % n for i in range(n))
    return x, r, y, s


def join(packets):
    n = len(packets[0][0])
    total = n * len(packets)
    h = tuple((i + n) % total if i % n == 0 else i for i in range(total))
    x, r, y, s = (
        tuple(n * j + k for j, packet in enumerate(packets) for k in packet[pos])
        for pos in range(4)
    )
    return compose(h, x), r, compose(h, y), s


def main():
    for n in (3, 5, 7, 9):
        for a in range(n):
            if gcd(a, n) == gcd(a - 1, n) == 1:
                check(*dihedral(n, a), range(n))

    # A compatible rooted white dihedral chart with a nonaffine K.
    x, r, _, _ = dihedral(7, 2)
    k = (0, 1, 5, 6, 4, 2, 3)
    y, s = compose(x, k), compose(k, r)
    assert rooted_code(x, r) == rooted_code(y, s)
    assert s == compose(r, compose(inverse(y), x))
    rows = square_rows(x, r, y)
    edges = (0, 0, 0, 1, 0, 0, 1)  # differences supported on {2,3,5,6}
    assert all(sum(edges[j] for j in row) % 2 == 0 for row in rows)
    assert not presentation(rows, None).abelianisation().isTrivial()

    x, r = (1, 0, 2), (2, 1, 0)
    small = [(x, r, x, r), (x, r, r, x)]
    for seed in small:
        check(*seed, [0])
    for stock, copies in ((small, 4), ([dihedral(5, a) for a in (2, 3, 4)], 2)):
        n = len(stock[0][0])
        words = set()
        for choice in product(stock, repeat=copies):
            joined = join(choice)
            check(*joined, range(0, n * copies, n))
            words.add(joined)
        assert len(words) == len(stock) ** copies
    print("Direct square groups, omitted rows, rooted types, and cyclic joins verified.")


if __name__ == "__main__":
    main()
