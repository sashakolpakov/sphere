"""Check cheap-component pruning and cuff connectivity in inflated donor spheres."""
from collections import Counter, defaultdict
from itertools import accumulate, permutations, product
from random import Random

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_multiband_green_paths import ordered_slots
from verify_portal_cuff_tree import cuff_graph
from verify_portal_disk_exchanges import Components, check_group
from verify_single_use_donor_prefixes import donor_words
from verify_two_face_portal_word_certificates import complement, fill_faces, partition_curves


def independent(pivots, v):
    while v:
        i = v.bit_length() - 1
        if i not in pivots:
            pivots[i] = v
            return True
        v ^= pivots[i]
    return False


def inflated(order, sizes, swap_bits):
    first = list(accumulate(sizes, initial=0))
    starts = dict(zip(order, accumulate((sizes[j] for j in order), initial=0)))
    p = []
    for j, length in enumerate(sizes):
        local = list(range(length))
        for k in range(0, length - 2, 2):
            if swap_bits >> (first[j] + k) & 1:
                local[k], local[k + 1] = local[k + 1], local[k]
        p.extend(starts[j] + x for x in local)
    return p


def check(p, sizes, contiguous):
    first = list(accumulate(sizes, initial=0))[:-1]
    n = sum(sizes)
    outer, original, donors, _ = donor_words(n, p)
    h = len(outer)
    names = {i: (i,) for i in range(1, h + 1)}
    tickets = [donors[i + s - 1] for i, s in zip(first, sizes)]
    for j, (i, s) in enumerate(zip(first, sizes)):
        for t in range(i, i + s):
            curr = (donors[t],)
            # A nontrivial outer ticket basis, still with bounded active length.
            if t == i + s - 1 and j:
                curr = (-tickets[j - 1], *curr)
            prev = () if t == i else (donors[t - 1],)
            names[donors[t]] = multiply(inverse(prev), curr)
    words = {b: evaluate(w, names) for b, w in original.items()}
    perm = tuple(i + 1 for i in outer)
    natural = tuple(range(1, h + 1))
    orders = ordered_slots(natural, perm)
    rows, chords = fill_faces(orders, words)
    labels = {p: abs(w) for b, row in rows.items() for p, w in zip(row, words[b])}
    neutral = Counter(labels[p] for b, row in rows.items() if b % 2 == 0 for p in row)
    for i, size in zip(first, sizes):
        for k in range(i, i + size - 1):
            lo, hi = sorted(p[k:k + 2])
            between = sum(lo < rank < hi for rank in p[k + 2:])
            assert neutral[donors[k]] == 6 + 2 * between
    if contiguous:
        assert all(length <= 16 for x, length in neutral.items() if x not in tickets)
    circle = partition_curves(rows, chords)
    owner = {}
    for p, c in circle.items():
        assert owner.setdefault(c, labels[p]) == labels[p]
    vectors = defaultdict(int)
    for b, row in rows.items():
        if b % 2:
            for p in row:
                vectors[circle[p]] ^= 1 << (b // 2)
    pivots = {}
    kept = set()
    for c in sorted(owner, key=lambda c: (owner[c] in tickets, neutral[owner[c]], c)):
        if independent(pivots, vectors[c]):
            kept.add(c)
    assert len(kept) == h
    kept_rows = {b: [p for p in row if circle[p] in kept] for b, row in rows.items()}
    kept_chords = [[(p, q) for p, q in side if circle[p] in kept] for side in chords]
    assert len(complement(orders, kept_rows, kept_chords)[2]) == 1
    check_group(natural, kept_rows, kept_chords)
    _, edges = cuff_graph(kept_rows, kept_chords)
    donor_cuffs = [next(i for i in natural if original[2 * i - 1] == (y,)) for y in donors]
    by_weight = sorted((w, a, b) for w, a, b, colour in edges if colour == "green")
    cheap = Components(range(h + 1))
    cursor = 0
    for threshold in sorted({2, *(1 + neutral[x] for x in donors if x not in tickets)}):
        while cursor < len(by_weight) and by_weight[cursor][0] <= threshold:
            _, a, b = by_weight[cursor]
            cheap.join(a, b)
            cursor += 1
        if threshold >= 2:
            assert all(cheap.root(i) == cheap.root(0) for i in natural if i not in donor_cuffs)
        for i, length in zip(first, sizes):
            for k in range(i, i + length - 1):
                if neutral[donors[k]] < threshold:
                    assert cheap.root(donor_cuffs[k]) == cheap.root(donor_cuffs[k + 1])


if __name__ == '__main__':
    count = 0
    for m in range(1, 4):
        for perm in permutations(range(m)):
            for sizes in product((1, 3), repeat=m):
                check(inflated(perm, sizes, 42), sizes, True)
                count += 1
    rng = Random(10021)
    for _ in range(18):
        m = rng.randrange(2, 7)
        perm = rng.sample(range(m), m)
        sizes = tuple(rng.randrange(1, 7) for _ in range(m))
        check(inflated(perm, sizes, rng.getrandbits(sum(sizes))), sizes, True)
        count += 1
    for _ in range(12):
        sizes = (3, 4, 2)
        p = rng.sample(range(sum(sizes)), sum(sizes))
        check(p, sizes, False)
    print(f"{count} unequal inflations and 12 interleaved charts verified at all proxy thresholds")
