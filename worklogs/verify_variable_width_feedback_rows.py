"""Check maximal interval inventories and both variable-width packet transposes."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial


def canonical(sigma):
    cuts = [0, *(i for i in range(1, len(sigma)) if sigma[i] != sigma[i - 1] + 1),
            len(sigma)]
    widths = tuple(b - a for a, b in zip(cuts, cuts[1:]))
    target_order = tuple(sorted(range(len(widths)), key=lambda i: sigma[cuts[i]]))
    return widths, target_order


def coarse_orders(r):
    return sum((-1)**j * comb(r - 1, j) * factorial(r - j) for j in range(r))


def route(widths, orders):
    """List the actual source lane names at the target of each row."""
    groups = {}
    for u, order in enumerate(orders):
        groups.setdefault(order, []).append(u)
    output = [[] for _ in widths]
    for order, rows in groups.items():
        columns = [[] for _ in order]
        for u in rows:
            pos = 0
            for i, size in enumerate(widths[u]):
                columns[i].append((u, list(range(pos, pos + size))))
                pos += size
        for i in order:
            for u, packet in columns[i]:
                output[u].extend(packet)
    return [tuple(row.index(i) for i in range(len(row))) for row in output]


def main():
    for b in range(1, 9):
        inventory = Counter(len(canonical(s)[0]) for s in permutations(range(b)))
        assert all(inventory[r] == comb(b - 1, r - 1) * coarse_orders(r)
                   for r in range(1, b + 1))

    b, r, u = 4, 3, 3
    widths = [tuple(y - x for x, y in zip((0, *cut), (*cut, b)))
              for cut in combinations(range(1, b), r - 1)]
    possible = [p for p in permutations(range(r))
                if all(v != w + 1 for w, v in zip(p, p[1:]))]
    seen = set()
    for orders in product(possible, repeat=u):
        if len(set(orders)) != 2:
            continue
        for choice in product(widths, repeat=u):
            result = tuple(route(choice, orders))
            assert tuple(canonical(s) for s in result) == tuple(zip(choice, orders))
            seen.add(result)
    d = coarse_orders(r)
    assert len(seen) == d * (d - 1) * 3 * comb(b - 1, r - 1)**u
    print(f"Exact strip counts through width 8; recovered all {len(seen)} "
          "variable-width arrays with two distinct coarse orders.")


if __name__ == "__main__":
    main()
