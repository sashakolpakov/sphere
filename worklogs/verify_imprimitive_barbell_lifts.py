"""Test the actual lifted six-edge tables and the isolated-support height equations."""

import argparse
from collections import Counter
from itertools import combinations
from math import comb

from verify_four_comparisons_for_paired_doublets import (
    components,
    compose,
    cycles,
    from_cycles,
    inverse,
    nc_partitions,
)

P = (1, 2, 0, 4, 5, 3)
B = (1, 0, 3, 2, 5, 4)
MATE = (3, 5, 4, 0, 2, 1)


def catalan(n):
    return comb(2 * n, n) // (n + 1)


def samples(m):
    for blocks in nc_partitions(m):
        eta = inverse(from_cycles(m, blocks))
        y = list(range(2 * m))
        for i, j in enumerate(eta):
            y[2*i] = 2*j
        gaps = [6*r + 1 for r in range(m//3)
                if all(eta[3*r+j] == 3*r+j for j in range(3))]
        for n in range(len(gaps) + 1):
            for swaps in combinations(gaps, n):
                sample = y.copy()
                for i in swaps:
                    sample[i], sample[i+2] = sample[i+2], sample[i]
                yield sample, len(swaps)


def lifted_table(y):
    d = len(y)
    x = [(i+1) % d for i in range(d)]
    identity = list(range(d))
    turns = [x, identity, y, x, y, identity]
    backwards = list(map(inverse, turns))
    p, b, mate = [], [], []
    for e in range(6):
        for i in range(d):
            p.append(P[e]*d + i)
            b.append(B[e]*d + backwards[B[e]][turns[e][i]])
            mate.append(MATE[e]*d + i)
    return p, b, mate


def check(y, p, b, mate):
    d = len(y)
    x = [(i+1) % d for i in range(d)]
    xinv, yinv = inverse(x), inverse(y)
    moved = {i for i in range(d) if y[i] != i}
    assert not moved.intersection(x[i] for i in moved)
    assert all((i-y[i]) % 2 == 0 for i in range(d))
    # Traverse y x^-1 y x y^-1 in that order. A backwards y step
    # has the inverse height at its end sheet.
    z = []
    for i in range(d):
        a = y[i]
        b0 = xinv[a]
        c = y[b0]
        e = yinv[x[c]]
        z.append(e)
        if xinv[i] in moved:
            remaining = [v for v in ((i, 1), (b0, 1), (e, -1)) if v[0] in moved]
            assert remaining == [(xinv[i], 1)]
    assert z == [x[y[xinv[i]]] for i in range(d)]
    assert len(cycles(y)) + len(cycles(compose(z, x))) == d + 1
    assert len(set(components(p, b))) == 1
    assert len(cycles(p)) + len(cycles(b)) + len(cycles(compose(p, inverse(b)))) == 6*d + 2
    for rotation in (p, b):
        assert len(set(components(rotation, mate))) == d
        assert (len(cycles(rotation)) + len(cycles(mate))
                + len(cycles(compose(rotation, mate))) == 6*d + 2*d)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-m', type=int, default=7)
    parser.add_argument('--regina-m', type=int, default=0)
    args = parser.parse_args()
    if args.regina_m:
        from verify_native_auxiliary_fold_spheres import native

    assert cycles(compose(P, inverse(B))) == [[0, 2, 4, 3], [1], [5]]
    for m in range(1, args.max_m+1):
        counts = Counter()
        signatures = set()
        for y, n in samples(m):
            p, b, mate = lifted_table(y)
            check(y, p, b, mate)
            counts[n] += 1
            if m <= args.regina_m:
                tri = native(p, b, mate)
                assert tri.size() == 24*m and tri.isValid() and tri.isClosed()
                signature = tri.isoSig()
                if signature not in signatures:
                    assert tri.isSphere()
                    signatures.add(signature)
        assert counts == {s: comb(m//3, s)*catalan(m-3*s) for s in range(m//3+1)}
        print(f"m={m} base={counts[0]} enriched={sum(counts.values())}"
              + (f" unmarked spheres={len(signatures)}" if m <= args.regina_m else ""),
              flush=True)


if __name__ == "__main__":
    main()
