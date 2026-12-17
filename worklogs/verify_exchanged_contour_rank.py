"""Check the surface rank inequalities against the original binary permutation rows."""

from collections import Counter
from itertools import permutations

from verify_cotree_relations_in_the_three_layer_braid import (
    cycle_labels,
    forest,
    involutions,
)
from verify_full_wreath_native_doubling import compose, inverse
from verify_separate_shore_cactus_bound import binary_rank, orbit_partition
from verify_three_layer_braid_inverses import comparison


def check(pi, mu):
    k, _, pair = comparison(pi, mu)
    if pair is None:
        return None
    m = len(pi)
    r = tuple((i + 1) % m for i in range(m))
    back = inverse(pi)
    rows = [(r[pi[i]] + 1, i + 1, k[back[i]] + 1, back[i] + 1) for i in range(m)]
    dimension = m - binary_rank(rows)
    f = compose(k, inverse(r))
    tau = compose(r, compose(pi, inverse(r)))
    orbits = orbit_partition(f, mu, tau)[0]
    assert dimension >= len(orbits)
    if len(orbits) != 1:
        return "disconnected"

    # Follow the sign along the lifted transitions and see whether an odd loop closes.
    def double(p, charge):
        return tuple(m * ((i // m) ^ charge) + p[i % m] for i in range(2 * m))

    if len(orbit_partition(double(f, 0), double(mu, 0), double(tau, 1))[0]) != 1:
        return "even charge"
    _, nodes = cycle_labels(k)
    extra, joined = forest(nodes, mu)
    fixed = [joined[i] for i, j in enumerate(mu) if i == j]
    polygon_rank = len(extra) + len(fixed) - len(set(fixed))
    assert dimension >= 1 + polygon_rank
    if polygon_rank:
        return "nontrivial polygon quotient"
    sides = sum(i < j for i, j in enumerate(mu))
    euler_genus = 2 + sides - len(cycle_labels(f)[0])
    assert euler_genus >= 1 and 2 * dimension >= euler_genus
    return "rank inequality"


def main():
    for m in range(1, 7):
        matches = [tuple(p[i] for i in range(m)) for p in involutions(list(range(m)))]
        results = Counter()
        for pi in permutations(range(m)):
            for mu in matches:
                result = check(pi, mu)
                if result is not None:
                    results[result] += 1
        print(m, dict(results))


if __name__ == "__main__":
    main()
