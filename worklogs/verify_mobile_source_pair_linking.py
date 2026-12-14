"""Evaluate mobile chronological paths closed at their true numerical source slots."""

import argparse
from itertools import pairwise

from verify_causal_ear_spine import construct, inner_guard
from verify_mirrored_clock_disks import cochain
from verify_mobile_ear_spine import expose, mobile_sites
from verify_split_guard_ear_sequence import true_edges


def evaluate(width, seed):
    before, names, history, _ = construct(
        width, seed, sites_pivots_jobs=mobile_sites(width, seed)
    )
    tri, names, _ = expose(before, names, history)
    red_petals = [
        cochain(tri, {names["t"], names[f"time{i}"]}) for i in range(len(history))
    ]
    result = []
    for i in range(1, len(history) - 2):
        path = [
            "v",
            inner_guard(history, i),
            f"blue{i}",
            f"d{i}",
            f"blue{i+1}",
            inner_guard(history, i + 1),
            "v",
        ]
        edges = []
        for a, b in pairwise(path):
            (edge,) = true_edges(tri, names[a], names[b])
            edges.append(edge.index())
        result.append([
            j for j, cocycle in enumerate(red_petals)
            if sum(edge in cocycle for edge in edges) % 2
        ])
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=3)
    parser.add_argument("--seed", type=int, default=3)
    options = parser.parse_args()
    pairings = evaluate(options.width, options.seed)
    if (options.width, options.seed) == (3, 3):
        assert pairings == [[2], [3], []], pairings
    for i, petals in enumerate(pairings, start=1):
        print(f"Source rows {i} and {i+1}, odd red petal indices {petals}")
