#!/usr/bin/env python3
"""Verify the tree chronology quotient on one fixed seven-sheet tree."""
from collections import defaultdict
from itertools import permutations
from math import factorial, prod


def main():
    edges = ((0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6))
    n = 7
    incident = [[i for i, edge in enumerate(edges) if v in edge]
                for v in range(n)]
    classes = defaultdict(set)
    returns = {}
    for order in permutations(range(len(edges))):
        signature = tuple(tuple(e for e in order if e in incident[v])
                          for v in range(n))
        classes[signature].add(order)
        # Appending the transposition swaps the two successor entries.
        p = list(range(n))
        for e in order:
            u, v = edges[e]
            p[u], p[v] = p[v], p[u]
        seen, x = set(), 0
        while x not in seen:
            seen.add(x)
            x = p[x]
        assert x == 0 and len(seen) == n
        old = returns.setdefault(signature, tuple(p))
        assert old == tuple(p)

    assert len(classes) == prod(factorial(len(v)) for v in incident)
    assert sum(map(len, classes.values())) == factorial(len(edges))
    for orders in classes.values():
        start = next(iter(orders))
        reached, pending = {start}, [start]
        while pending:
            order = pending.pop()
            for j in range(len(order) - 1):
                if not set(edges[order[j]]).isdisjoint(edges[order[j + 1]]):
                    continue
                changed = list(order)
                changed[j], changed[j + 1] = changed[j + 1], changed[j]
                changed = tuple(changed)
                assert changed in orders
                if changed not in reached:
                    reached.add(changed)
                    pending.append(changed)
        assert reached == orders
    print(f"{factorial(len(edges))} branch orders, {len(classes)} local records; "
          "commuting classes and boundary returns verified")


if __name__ == "__main__":
    main()
