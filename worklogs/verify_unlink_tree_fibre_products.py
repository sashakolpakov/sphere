#!/usr/bin/env python3
"""Check fibre-product identities on explicit tree actions, not a census."""
from math import gcd


def tree_rows(n, coloured_edges, colours=3):
    rows = [list(range(n)) for _ in range(colours)]
    for a, b, c in coloured_edges:
        assert rows[c][a] == a and rows[c][b] == b
        rows[c][a], rows[c][b] = b, a
    return rows


def path(n, reverse=False):
    return tree_rows(n, [(i, i + 1, (i + int(reverse)) % 2)
                         for i in range(n - 1)])


def stats(rows):
    n = len(rows[0])
    edges = sum(sum(i < p[i] for i in range(n)) for p in rows)
    unseen, components = set(range(n)), []
    while unseen:
        x = min(unseen)
        unseen.remove(x)
        stack, part = [x], {x}
        while stack:
            u = stack.pop()
            for p in rows:
                v = p[u]
                if v in unseen:
                    unseen.remove(v)
                    part.add(v)
                    stack.append(v)
        e = sum(sum(i < p[i] for i in part) for p in rows)
        components.append((frozenset(part), e - len(part) + 1))
    return edges, components


def product(left, right):
    d, e = len(left[0]), len(right[0])
    return [[p[i] * e + q[j] for i in range(d) for j in range(e)]
            for p, q in zip(left, right)]


def check_formula(left, right):
    d, e = len(left[0]), len(right[0])
    a = [sum(i < p[i] for i in range(d)) for p in left]
    b = [sum(i < p[i] for i in range(e)) for p in right]
    assert sum(a) == d - 1 and sum(b) == e - 1
    edges, components = stats(product(left, right))
    assert edges == e * (d - 1) + d * (e - 1) - 2 * sum(x*y for x,y in zip(a,b))
    if len(components) == 1:
        assert (components[0][1] == 0) == (2 * sum(x*y for x,y in zip(a,b)) == (d-1)*(e-1))
    return components


def main():
    for d in range(3, 15):
        for e in range(3, 15):
            for reverse in [False, True]:
                comps = check_formula(path(d), path(e, reverse))
                spherical = len(comps) == 1 and comps[0][1] == 0
                assert spherical == (gcd(d, e) == 1)

    branching = tree_rows(5, [(0,1,0),(2,3,0),(1,2,1),(1,4,2)])
    binary = tree_rows(2, [(0,1,0)])
    comps = check_formula(binary, branching)
    assert len(comps) == 1 and comps[0][1] == 0
    for e in range(3, 15):
        comps = check_formula(branching, path(e))
        assert not (len(comps) == 1 and comps[0][1] == 0)

    # The diagonal is a spherical PROPER component: this guards the scope.
    comps = check_formula(branching, branching)
    diagonal = frozenset(i * 5 + i for i in range(5))
    assert any(part == diagonal and rank == 0 for part, rank in comps)
    assert len(comps) > 1
    print("Product identity, all path degree pairs 3..14, binary exception, "
          "and diagonal-component scope passed")


if __name__ == "__main__":
    main()
