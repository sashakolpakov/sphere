"""Check the rooted contact inventory by counting labelled slot matchings."""

from functools import cache
from fractions import Fraction
from itertools import groupby, permutations
from math import comb, factorial


from verify_positive_genus_hyperbolic_plat import check_monodromy, check_plat

if not __debug__:
    raise RuntimeError("Run without -O to enable the regression checks.")


def sheet_involutions(sources, sinks, contacts):
    """Each contact is (source, source slot, sink, sink slot); both shores index from 0.

    Slots are in BA order on each shore. The first contact is distinguished.
    """
    m = sources + sinks
    assert contacts
    assert len({(s, a) for s, a, t, b in contacts}) == len(contacts)
    assert len({(t, b) for s, a, t, b in contacts}) == len(contacts)
    tripod = 27 * m
    representatives = list(range(tripod + 4))
    for s, a, t, b in contacts:
        assert 0 <= s < sources and 0 <= t < sinks and 0 <= a < 9 and 0 <= b < 9
        representatives[27 * (sources + t) + 9 + (-b) % 9] = 27 * s + 18 + a
    _, _, t, b = contacts[0]
    private_sink_leaf = 27 * (sources + t) + 18 + (1 - b) % 9
    representatives[tripod + 2] = private_sink_leaf
    numbering = {site: i for i, site in enumerate(sorted(set(representatives)))}
    cells = [numbering[site] for site in representatives]
    rows = [list(range(len(numbering))) for _ in range(3)]

    def edge(colour, first, second):
        a, b = cells[first], cells[second]
        assert a != b and rows[colour][a] == a and rows[colour][b] == b
        rows[colour][a], rows[colour][b] = b, a

    for module in range(m):
        start = 27 * module
        for site in range(9):
            edge(0, start + site, start + 9 + site)
            edge(1, start + 9 + site, start + (site + 1) % 9)
            edge(2, start + site, start + 18 + site)
    for colour in range(3):
        edge(colour, tripod, tripod + 1 + colour)
    return tuple(map(tuple, rows))


def check_high_degree():
    stars = [(0, i, i, i) for i in range(9)]
    repeated = [(s, i, t, i) for s, t in [(0, 0), (1, 1)] for i in range(8)]
    repeated.extend([(0, 8, 1, 8), (1, 8, 0, 8)])
    for sources, sinks, contacts in [(1, 9, stars), (2, 2, repeated)]:
        rows = sheet_involutions(sources, sinks, contacts)
        m = sources + sinks
        check_monodromy(rows, m, len(contacts) + 1 - m)
        check_plat(rows)


def matchings(a, b, e):
    if e < 0 or e > min(9 * a, 9 * b):
        return 0
    return comb(9 * a, e) * comb(9 * b, e) * factorial(e)


@cache
def connected(a, b, e):
    if a == 0:
        return int(b == 1 and e == 0)
    if e < a + b - 1:
        return 0
    total = matchings(a, b, e)
    for p in range(1, a + 1):
        for q in range(b + 1):
            if (p, q) == (a, b):
                continue
            choose_nodes = comb(a - 1, p - 1) * comb(b, q)
            for v in range(p + q - 1, min(9 * p, 9 * q, e) + 1):
                total -= choose_nodes * connected(p, q, v) * matchings(
                    a - p, b - q, e - v
                )
    return total


def rooted(m, j):
    edges = m - 1 + j
    return sum(
        Fraction(edges * connected(a, m - a, edges),
                 9**m * factorial(a) * factorial(m - a))
        for a in range(1, m)
    )


def check_shared_prefixes():
    total = 0
    for r in range(1, 9):
        depth = (r - 1).bit_length()
        for addresses in permutations(range(r)):
            runs = [(0, r, 0)]
            nodes = 1
            for position in reversed(range(depth)):
                children = []
                for start, stop, prefix in runs:
                    cursor = start
                    for bit, group in groupby(addresses[start:stop], lambda a: (a >> position) & 1):
                        length = sum(1 for _ in group)
                        children.append((cursor, cursor + length, 2 * prefix + bit))
                        cursor += length
                runs = children
                nodes += len(runs)
            assert tuple(prefix for start, stop, prefix in runs) == addresses
            assert all(stop == start + 1 for start, stop, prefix in runs)
            prediction = 1 + depth + sum(
                (a ^ b).bit_length() for a, b in zip(addresses, addresses[1:])
            )
            assert nodes == prediction
            total += 1
    return total


def main():
    cases = check_shared_prefixes()
    print(f"All {cases} prefix trees through eight contacts decode and have the predicted node count.")
    check_high_degree()
    for m in range(2, 19):
        tree_count = Fraction(2 * comb(8 * m, m - 2), m)
        one_handle = sum(
            8**k * comb(8 * m - k - 1, m - k) for k in range(2, m + 1, 2)
        )
        assert rooted(m, 0) == tree_count
        assert rooted(m, 1) == one_handle
        for j in range(2, 5):
            assert rooted(m, j).denominator == 1
    print("Two complete 13-row braid and monodromy checks passed at degree-nine modules, including parallel contacts.")
    print("Labelled component subtraction agrees for trees and all one-handle "
          "cycle sums at 2 through 18 modules. Surpluses 2 through 4 are integral.")


if __name__ == "__main__":
    main()
