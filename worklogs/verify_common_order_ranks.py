"""Common orders and binary ranks for a fixed passing triple in the flag mother."""

from itertools import combinations, product

from verify_cross_cycle_label_exchanges import reduced_group
from verify_residue_complements import cycles, inv, length, mul, prefix, prefixes
from verify_signed_dual_pair import cycle_names, plane
from verify_twin_tour import orb, rank


def matching(n, pairs):
    out = list(range(n))
    for i, j in pairs:
        out[i], out[j] = j, i
    return tuple(out)


def lorders(u, w):
    for x in prefixes(mul(inv(u), w)):
        if length(x) != len(cycles(u)) - 1:
            continue
        order = mul(u, x)
        if len(cycles(order)) == 1:
            assert prefix(u, order) and prefix(w, order)
            yield order


def crosses(order, edges, other):
    (row,) = cycles(order)

    def apart(i, j, k, l):
        a, b = sorted((row.index(i), row.index(j)))
        return (a < row.index(k) < b) != (a < row.index(l) < b)

    return rank(
        [
            sum(1 << h for h, (k, l) in enumerate(other) if apart(i, j, k, l))
            for i, j in edges
        ]
    )


def group(u, w, pairs):
    s, t = cycle_names(u), cycle_names(w)
    left, right = sorted(set(s)), sorted(set(t))
    a = [1 + left.index(i) for i in s]
    b = [1 + len(left) + right.index(i) for i in t]
    rows = [[a[i], b[i], -b[j], -a[j]] for i, j in pairs] + [[a[0]], [b[0]]]
    assert reduced_group(len(left) + len(right), rows) == ([], [])


def check(u, w, pairs, orders):
    n = len(u)
    two_colours = set()
    for k in range(len(pairs) + 1):
        for edges in combinations(pairs, k):
            a = matching(n, edges)
            rw = len(cycles(w)) - len(orb(w, a))
            assert length(mul(a, w)) == length(w) - k + 2 * rw
            for l in orders:
                r = crosses(l, edges, edges)
                assert r == k + 1 - len(cycles(mul(a, l))) and r <= 2 * rw
                if k == len(cycles(u)) - 1 and len(orb(a, u)) == 1:
                    assert r
                    if any(
                        all(
                            not crosses(l, s, s)
                            for s in (
                                [e for e, b in zip(edges, bits, strict=True) if b == z]
                                for z in (0, 1)
                            )
                        )
                        for bits in product((0, 1), repeat=k)
                    ):
                        two_colours.add(l)
            others = [e for e in pairs if e not in edges]
            b = matching(n, others)
            order = mul(b, inv(w))
            if len(cycles(order)) == 1 and len(others) == len(cycles(w)) - 1:
                assert crosses(order, edges, others) == rw

    assert two_colours


def main():
    r = tuple(i ^ 1 for i in range(12))
    u = (11, 7, 9, 10, 4, 2, 5, 8, 3, 6, 1, 0)
    w = (9, 8, 6, 2, 7, 10, 5, 4, 3, 0, 1, 11)
    pairs = cycles(r)
    group(u, w, pairs)
    assert plane(u, w) and plane(u, r) and plane(w, r)
    orders = list(lorders(u, w))
    assert len(orders) == 8
    check(u, w, pairs, orders)
    check(w, u, pairs, orders)
    print(
        "All common orders, spanning trees, mixed crossing ranks and group eliminations verified."
    )


if __name__ == "__main__":
    main()
