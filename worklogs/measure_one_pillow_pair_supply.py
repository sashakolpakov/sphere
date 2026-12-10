"""Count distinct fresh site pairs visible on individual Regina edges after each write."""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import random

from route_permutations_on_all_physical_edges import endpoints
from verify_interleaved_two_hub_reset import point
from verify_material_chord_reset import cycle_join


def measure(n, seed, cross_only):
    rng = random.Random(seed)
    t = cycle_join(n)
    sites = {point(t, j, 2): j for j in range(2*n)}
    edges = {endpoints(e) for e in t.edges()}
    starting = set(edges)
    supply, material = [], []
    for _ in range(n):
        witnesses = {}
        for e in t.edges():
            available = {}
            for i, emb in enumerate(e.embeddings()):
                tip = emb.simplex().vertex(emb.vertices()[2]).index()
                if tip in sites:
                    available[tip] = i
            rank = sum(v in sites for v in endpoints(e))
            for a, b in combinations(sorted(available), 2):
                if (a, b) in edges or (cross_only and (sites[a]-sites[b]) % 2 == 0):
                    continue
                old = witnesses.get((a, b))
                if old is None or rank > old[0]:
                    witnesses[a, b] = (rank, e.index(), available[a], available[b])
        origins = Counter(item[0] for item in witnesses.values())
        supply.append([origins[i] for i in range(3)])
        if not witnesses:
            break
        pair = rng.choice(sorted(witnesses))
        _, edge, i, j = witnesses[pair]
        assert t.zeroTwoMove(t.edge(edge), i, j)
        edges.add(pair)
        material.append(sorted(sites[v] for v in pair))
    assert t.size() == 8*n + 2*len(material)
    assert set(sites) == {point(t, j, 2) for j in range(2*n)}
    assert edges == {endpoints(e) for e in t.edges()}
    assert len(edges - starting) == len(material)
    if cross_only:
        assert all(s[1:] == [0, 0] for s in supply)
    return dict(n=n, seed=seed, cross_only=cross_only, supplies=supply, added=material)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sizes', type=int, nargs='+', default=[16, 32])
    parser.add_argument('--seeds', type=int, default=2)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    rows = []
    for n in args.sizes:
        for seed in range(args.seeds):
            for restriction in (True, False):
                row = measure(n, seed, restriction)
                supplies = row['supplies']
                print(n, seed, restriction,
                      [sum(supplies[i]) for i in (0, len(supplies)//2, -1)],
                      supplies[-1], flush=True)
                rows.append(row)
    if args.output:
        args.output.write_text(json.dumps(rows, indent=2)+'\n')


if __name__ == '__main__':
    main()
