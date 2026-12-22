"""Five returns compared with positive cycles and every permitted tree deletion."""

from collections import Counter
from itertools import combinations, permutations, product
from random import Random

from verify_four_occurrence_square import ret
from verify_klein_loop_contractions import index
from verify_three_bank_positive_conjugator import MUL, pure
from verify_three_letter_square_root import c, inv, mul, orbits, rank2


def plane(p, q):
    return c(p) + c(q) + c(mul(p, inv(q))) == len(p) + 2 and len(orbits(p, q)) == 1


def check(p, q, e, stats, rng):
    n = len(p)
    if not plane(p, mul(e, q, inv(e))):
        return
    I = range(n)
    j = p + tuple(n + i for i in inv(q))
    A = tuple(range(n, 2 * n)) + tuple(I)
    D = tuple(n + i for i in inv(e)) + e
    u, w = mul(j, A), mul(j, D)
    parts = orbits(u, w)
    ids = index(parts)
    rows = orbits(p) + orbits(q)
    cycles = orbits(e)
    a, r, v = len(parts), len(cycles), len(rows)
    assert c(u) == c(w) == n + 2 - v and c(mul(inv(u), w)) == 2 * r
    assert a >= r - v + 2
    colors = index(cycles)
    pairs = [(ids[b[0]], ids[b[0] + n]) for b in cycles]
    assert all(pairs[colors[i]] == (ids[i], ids[i + n]) for i in I)
    words = [[colors[i] + 1 for i in row] for row in rows]
    b = rank2(r, words)
    assert b >= a - 1
    stats["ranks"] += 1
    if b != r - v + 1:
        return
    assert a == r - v + 2
    stats["full ranks"] += 1
    count = None
    sample = n <= 3 or rng.randrange(43) == 0
    if sample:
        # Independently read t_i = p_i v_(E i) in the directed walk quotient.
        pin = index(orbits(p))
        pos = index(orbits(q))
        count = 0
        for vals in product(range(6), repeat=v - 1):
            h = (0, *vals)
            t = tuple(MUL[h[c(p) + pos[i]]][h[pin[e[i]]]] for i in I)
            if pure(t, cycles):
                count += 1
        allvals = []
        for vals in product(range(6), repeat=r):
            if pure(tuple(vals[colors[i]] for i in I), rows):
                allvals.append(vals)
        assert len(allvals) == count * 6 ** (a - 1)
        stats["S3 comparisons"] += 1
    for deleted in combinations(range(r), a - 1):
        tree = rank2(a, [[1 + i for i in pairs[t]] for t in deleted]) == 1
        good = rank2(r, words + [[i + 1] for i in deleted]) == 0
        assert good == tree
        if not good:
            continue
        keep = [i for i in I if colors[i] not in deleted]
        h, k, bx = (ret(z, keep) for z in (p, q, e))
        assert c(h) + c(k) == v and c(bx) == v - 1
        assert plane(h, k) and plane(h, mul(bx, k, inv(bx)))
        if sample:
            assert sum(all(w[i] == 0 for i in deleted) for w in allvals) == count
        stats["trees"] += 1
        if deleted:
            stats["proper erasures"] += 1


def main():
    stats = Counter()
    rng = Random(782)
    for n in range(1, 5):
        ps = list(permutations(range(n)))
        for p, q in product(ps, repeat=2):
            if plane(p, q):
                for e in ps:
                    check(p, q, e, stats, rng)
    assert stats["proper erasures"]
    print(dict(stats))


if __name__ == "__main__":
    main()
