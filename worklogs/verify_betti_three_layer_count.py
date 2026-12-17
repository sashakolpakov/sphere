"""Test the surface and forest bounds, including disconnected and cyclic inputs."""

import argparse
from itertools import permutations

from verify_cotree_relations_in_the_three_layer_braid import (
    cycle_labels,
    forest,
    involutions,
    planar_comparison,
)
from verify_full_wreath_native_doubling import compose, inverse
from verify_separate_shore_cactus_bound import binary_rank, orbit_partition


def restrict_cycles(action, kept):
    restricted = {}
    for i in kept:
        j = action[i]
        while j not in kept:
            j = action[j]
        restricted[i] = j
    return restricted


def check(pi, mu, k, r):
    m = len(pi)
    back = inverse(pi)
    f = compose(k, inverse(r))
    tau = compose(r, compose(pi, inverse(r)))
    v = len(cycle_labels(f)[0])
    t = len(orbit_partition(f, mu, tau)[0])
    edges = [(i, j) for i, j in enumerate(mu) if i < j]
    euler_genus = 2*t + len(edges) - v
    _, vertices = cycle_labels(k)
    extra, components = forest(vertices, mu)
    legs = {}
    removed = {j for edge in extra for j in edge}
    for i in range(m):
        if mu[i] == i:
            if components[i] in legs:
                removed.add(i)
            else:
                legs[components[i]] = i
    legless = len(set(components)) - len(legs)
    defect = len(extra) + sum(mu[i] == i for i in range(m)) - len(legs)
    assert defect == v - 1 - len(edges) + legless
    assert len(removed) <= 2*defect
    _, vertex = cycle_labels(f)
    boundaries = [
        [vertex[s]+1 for s in (i, k[i], j, k[j])] for i, j in edges
    ]
    assert len(edges) - binary_rank(boundaries) == legless

    native = [(r[pi[i]]+1, i+1, k[back[i]]+1, back[i]+1) for i in range(m)]
    b = m - binary_rank(native)
    unused = v - t - len(edges) + legless
    assert 0 <= unused <= b and t <= b
    assert 0 <= euler_genus <= 2*(b-unused)
    assert defect <= b+t-1

    kept = set(range(m)) - removed
    eta = compose(k, compose(mu, inverse(k)))
    small = restrict_cycles(k, kept)
    small_inverse = {j: i for i, j in small.items()}
    corrected = {i: small[mu[small_inverse[i]]] for i in kept}
    cropped = restrict_cycles(eta, kept)
    assert sum(cropped[i] != corrected[i] for i in kept) <= 3*len(removed)
    remaining = set(kept)
    while remaining:
        i = next(iter(remaining))
        support = {s for s in kept if components[s] == components[i]}
        seen = {i}
        stack = [i]
        while stack:
            j = stack.pop()
            for nxt in (mu[j], corrected[j]):
                if nxt not in seen:
                    stack.append(nxt)
                    seen.add(nxt)
        assert seen == support
        remaining -= seen
    return int(t > 1), int(defect > 0), euler_genus, defect


def main(largest):
    for m in range(1, largest+1):
        r = tuple((i+1) % m for i in range(m))
        matchings = [tuple(a[i] for i in range(m)) for a in involutions(list(range(m)))]
        total = disconnected = defective = genus = defects = 0
        for pi in permutations(range(m)):
            back = inverse(pi)
            for mu in matchings:
                k = tuple(mu[r[pi[pi[i]]]] for i in range(m))
                rho = tuple(pi[mu[j]] for j in back)
                if planar_comparison(k, rho):
                    dc, df, eg, u = check(pi, mu, k, r)
                    total += 1
                    disconnected += dc
                    defective += df
                    genus = max(genus, eg)
                    defects = max(defects, u)
        print(m, total, disconnected, defective, genus, defects)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-sites", type=int, default=6)
    main(parser.parse_args().max_sites)
