"""Exact dense-batch tests on the two-indexed-bank matching source.

m=2tr sites: first bank has t consecutive r-site colour blocks; second
bank is a uniform balanced t-colour word.  One batch per colour pairs
its first-bank block to its second-bank positions in reverse order.
Each batch is noncrossing and the final matching recovers the whole word.
"""
import argparse
import hashlib
import json
import math
import random
import time
from pathlib import Path

from measure_unrooted_pair_path_writes import PlaneTree, self_test


def run(m, colours, seed):
    assert m % (2*colours) == 0
    r, half = m//(2*colours), m//2
    word = [c for c in range(colours) for _ in range(r)]
    random.Random(seed).shuffle(word)
    positions = [[] for _ in range(colours)]
    for j, c in enumerate(word):
        positions[c].append(half+j)
    tree = PlaneTree(m)
    start = time.perf_counter()
    for c in range(colours):
        pairs = list(zip(range(c*r, (c+1)*r), reversed(positions[c])))
        tree.write_batch(pairs)
        tree.check()
    result = tree.result()
    return dict(seed=seed, colours=colours, pairs_per_batch=r,
                seconds=time.perf_counter()-start,
                source_log_count=math.lgamma(half+1)-colours*math.lgamma(r+1),
                word_sha256=hashlib.sha256(json.dumps(word).encode()).hexdigest(),
                branching_over_m_log2colours=(result['branching_visits'] /
                                              (m*math.log2(colours))) if colours > 1 else 0,
                steps=tree.steps, **result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sites', nargs='+', type=int, default=[2048, 8192])
    parser.add_argument('--colours', nargs='+', type=int,
                        default=[2, 4, 8, 16, 32, 64, 128, 256])
    parser.add_argument('--seeds', type=int, default=8)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--resume', action='store_true')
    args = parser.parse_args()
    tests = self_test()
    records = (json.loads(args.output.read_text())['records']
               if args.resume and args.output.exists() else [])
    completed = {(r['m'], r['colours'], r['seed']) for r in records}
    for m in args.sites:
        for colours in args.colours:
            if m % (2*colours):
                continue
            for seed in range(args.seeds):
                if (m, colours, seed) in completed:
                    continue
                row = run(m, colours, seed)
                records.append(row)
                print(json.dumps({key: row[key] for key in
                      ('m', 'colours', 'seed', 'branching_visits', 'branching_per_site',
                       'path_edges', 'path_per_site', 'seconds')}), flush=True)
                temporary = args.output.with_suffix(args.output.suffix+'.tmp')
                temporary.write_text(json.dumps(dict(self_tests=tests, records=records),
                                                indent=2)+'\n')
                temporary.replace(args.output)


if __name__ == '__main__':
    main()
