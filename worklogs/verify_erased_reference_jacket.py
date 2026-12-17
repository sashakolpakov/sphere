"""Check the genus bound against independent spanning-tree cone homology."""

from collections import Counter
from itertools import permutations, product
from verify_clock_cycle_substitution import cycles, inverse
from verify_planar_edge_fold_gate_criterion import classes, cone_homology, rank


def components(rows):
    return len(set(classes([part for row in rows for part in cycles(row)], len(rows[0]))))


def main():
    for m in (2, 3, 4):
        sample = list(permutations(range(m)))
        inv = {p: tuple(inverse(p)) for p in sample}
        lengths = {p: len(cycles(p)) for p in sample}
        comps = {(p, q): components((p, q)) for p in sample for q in sample}
        relative = {(p, q): tuple(inv[p][j] for j in q) for p in sample for q in sample}
        planar = {(p, q) for p in sample for q in sample if
                  lengths[p] + lengths[q] + lengths[relative[p, q]] == m + 2 * comps[p, q]}
        # Simultaneous conjugacy allows one representative cycle order for A.
        first = {}
        for row in sample:
            first.setdefault(tuple(sorted(map(len, cycles(row)))), row)
        rho = list(range(m, 2 * m)) + list(range(m))
        counts = Counter()
        for a, b, c, d in product(first.values(), sample, sample, sample):
            pairs = ((a, b), (b, c), (c, d), (d, a))
            if not all(pair in planar for pair in pairs) or comps[a, b] + comps[c, d] != 2:
                continue
            k = components([relative[a, p] for p in (b, c, d)])
            f = sum(lengths[relative[pair]] for pair in pairs)
            genus = (2 * k + 2 * m - f) // 2
            u = m - rank([sum(1 << i for i in part) for p in (a, b, c, d) for part in cycles(p)])
            left = list(a) + [m + j for j in inv[d]]
            right = list(b) + [m + j for j in inv[c]]
            # The external helper joins the two cone apices, adding one free letter.
            betti = cone_homology(left, right, rho, m) - 1
            assert genus >= 0 and u >= k - 1 and betti == genus + u - k + 1
            counts[betti, genus] += 1
        print(m, dict(sorted(counts.items())), flush=True)


if __name__ == '__main__':
    main()
