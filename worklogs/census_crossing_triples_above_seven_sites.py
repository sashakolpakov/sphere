"""Census all crossing three-cycles and their disjoint pairs on a doubled seven-edge tree."""

from collections import Counter
from itertools import combinations, permutations

from census_rigid_prime_tree_registrations import (
    masks,
    rank_mod_two,
    short_tietze,
    surviving_letters,
)
from verify_tree_shore_positive_cycles import compose, cycles, inverse, native_table

R = (0, 2, 1, 6, 5, 4, 3)
V = (1, 3, 2, 0, 6, 5, 4)


def sphere(r, v, t):
    """Use the black-tree presentation. Send undecided presentations to Regina."""
    ri = inverse(r)
    words = (t, compose(t, v), compose(t, ri), compose(t, compose(v, ri)))
    rows = tuple(mask for word in words for mask in masks(word))
    n = len(t)
    if surviving_letters(rows, n) == 0:
        return True
    if rank_mod_two(rows) < n:
        return False
    if short_tietze(n, words):
        return True
    return native_table(r, v, t).isSphere()


def defect(b, d):
    return (len(b) + len(cycles(d)) - len(cycles(b)) - len(cycles(compose(b, d)))) // 2


def crossing_triples(c):
    n = len(c)
    crossing = {}
    for support in combinations(range(n), 3):
        x, y, z = support
        for i, j, k in ((x, y, z), (x, z, y)):
            b = list(range(n))
            b[i], b[j], b[k] = j, k, i
            if defect(b, c):
                assert support not in crossing
                crossing[support] = tuple(b)
    return crossing


def run():
    n = len(R)
    ri = inverse(R)
    c = compose(ri, V)
    new = tuple(range(n, 2 * n))
    rd = R + new
    vd = new + V
    singles = crossing_triples(c)
    assert len(singles) == 35
    doubles = {
        (s, t): compose(singles[s], singles[t])
        for s, t in combinations(singles, 2)
        if set(s).isdisjoint(t)
    }
    assert len(doubles) == 70
    white_trees = 0
    hits = {}
    both_hits = {}
    by_support = Counter()
    by_defect = Counter()
    pair_stats = Counter()
    for a in permutations(range(n)):
        av = compose(a, V)
        white = compose(av, inverse(a))
        if len(cycles(compose(R, inverse(white)))) != 1:
            continue
        white_trees += 1
        if not sphere(R, V, a):
            continue
        d2 = compose(ri, av)
        wins = []
        twice = []
        for s, b in singles.items():
            t = a + tuple(n + x for x in b)
            if sphere(rd, vd, t):
                wins.append(s)
                by_support[s] += 1
                defects = defect(b, av), defect(b, d2)
                by_defect[defects] += 1
                if min(defects) > 0:
                    twice.append(s)
        hits[a] = wins
        both_hits[a] = twice
        for (left, right), b in doubles.items():
            t = a + tuple(n + x for x in b)
            crossed = min(defect(b, av), defect(b, d2)) > 0
            admissible_factors = (left in wins) + (right in wins)
            pair_stats[crossed, defect(b, c), admissible_factors, sphere(rd, vd, t)] += 1

    print("White trees, sphere parents:", white_trees, len(hits))
    print("Single winners per support:", sorted(by_support.items()))
    print("Shifted defects of winners:", sorted(by_defect.items()))
    for kind, families in (("crossing", hits), ("crossing in both shifted orders", both_hits)):
        hist = Counter(map(len, families.values()))
        print(kind, "histogram:", sorted(hist.items()))
        for a, wins in families.items():
            if len(wins) != max(hist):
                continue
            signatures = set()
            for s, b in singles.items():
                t = a + tuple(n + x for x in b)
                table = native_table(rd, vd, t)
                assert table.isSphere() == (s in hits[a])
                if s in wins:
                    signatures.add(table.isoSig())
            print(kind, "maximum:", a, wins, "distinct signatures:", len(signatures))
    print("Disjoint pairs (both defects positive, genus, successful factors, sphere):",
          sorted(pair_stats.items()))
    assert white_trees == 1728 and len(hits) == 526
    assert sum(by_defect.values()) == 824 and by_defect[1, 1] == 346
    assert max(map(len, hits.values())) == 15 and max(map(len, both_hits.values())) == 12
    assert sum(pair_stats.values()) == 36820 and all(not key[-1] for key in pair_stats)


if __name__ == "__main__":
    run()
