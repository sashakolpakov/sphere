"""Check the simultaneous repair certificates for the two-block square path."""

import argparse
from itertools import combinations

from verify_tree_shore_positive_cycles import compose, cycles, native_table


def path(darts):
    red = tuple(i ^ 1 for i in range(darts))
    blue = list(range(darts))
    for i in range(1, darts - 1, 2):
        blue[i], blue[i + 1] = i + 1, i
    return red, tuple(blue)


def check(pairs):
    n = 4 * pairs
    sites = tuple(range(n))
    red, blue = path(n)
    first = tuple((i + 2 * pairs) % n for i in sites)
    alternating = compose(first, blue)
    if pairs % 2:
        required = []
        optional = list(range(1, 2 * pairs - 1, 2))
        protected = {2 * i for i in range(0, 2 * pairs, 2)}
    else:
        required = [0]
        optional = list(range(2, pairs, 2)) + list(range(pairs + 1, 2 * pairs - 1, 2))
        protected = {0, 1}
        protected.update(2 * i for i in range(pairs, 2 * pairs, 2))
        protected.update(2 * i for i in range(1, pairs, 2))

    rd = red + tuple(n + i for i in sites)
    vd = tuple(n + i for i in sites) + blue
    count = 0
    for length in range(len(optional) + 1):
        for additions in combinations(optional, length):
            second = list(sites)
            for i in (*required, *additions):
                u, v = 2 * i + 1, 2 * ((i + pairs + 1) % (2 * pairs))
                assert alternating[u] == v and alternating[v] == u
                second[u], second[v] = v, u
            opposite = compose(alternating, compose(second, red))
            assert any(set(orbit) == protected for orbit in cycles(opposite))
            total = sum(1 if i < 2 * pairs else -1 for i in protected
                        if second[red[i]] == red[i])
            assert total == 1
            transport = first + tuple(n + i for i in second)
            assert native_table(rd, vd, transport).isSphere()
            count += 1
    assert count == 2 ** (pairs - (1 if pairs % 2 else 2))
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sizes", nargs="*", type=int, default=list(range(1, 8)))
    args = parser.parse_args()
    for j in args.sizes:
        print(j, check(j), flush=True)
