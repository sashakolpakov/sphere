"""Verify the actual green circles, terminal cut halves, and forest quotient ranks."""
from collections import Counter
from itertools import permutations, product
from random import Random

from verify_single_use_donor_prefixes import donor_words
from verify_telescoping_donor_band_lanes import check as telescoping_chart
from verify_two_face_portal_word_certificates import partition_curves


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            pivot = x.bit_length()
            if pivot not in pivots:
                pivots[pivot] = x
                break
            x ^= pivots[pivot]
    return len(pivots)


def check(p, rng):
    n = len(p)
    _, slots, chords = telescoping_chart(p)
    circles = partition_curves(slots, chords)
    outer, original, names, _ = donor_words(n, p)
    active = {w[0]: b for b, w in original.items() if b % 2 and len(w) == 1}
    assert len(set(circles.values())) == len(outer)
    tails = [active[z+1]-1 for z in names]
    lowers = [[s for s in range(t) if p[s] < p[t]] for t in range(n)]
    zcurves = [circles[slots[b][len(lower)]] for b, lower in zip(tails, lowers)]
    assert len(set(zcurves)) == n
    for t, (b, lower) in enumerate(zip(tails, lowers)):
        occurrences = [circles[s] for s in slots[b]]
        assert Counter(occurrences[:len(lower)]) == Counter(zcurves[s] for s in lower)
        assert Counter(occurrences[len(lower)+1:]) == Counter(zcurves[s] for s in lower)
        assert occurrences[len(lower)] == zcurves[t]

    for _ in range(5):
        # A component with the outside vertex represents the cheap rim root.
        labels = [rng.randrange(n+1) for _ in range(n)]
        groups = [[i for i,v in enumerate(labels) if v == lab] for lab in sorted(set(labels))]
        grounded = next((g for g in groups if labels[g[0]] == 0), [])
        ungrounded = [g for g in groups if g is not grounded]
        core = [1 << t for t in grounded]
        for g in ungrounded:
            core.extend((1 << g[0]) ^ (1 << t) for t in g[1:])
        red = [rng.choice(g) for g in ungrounded]
        green = [rng.choice(g) for g in ungrounded]
        for reps in (red, green):
            assert rank(core + [1 << t for t in reps]) == n
        expected = sum(s < t and p[s] < p[t] for s, t in product(green, red))
        selected = {zcurves[s] for s in green}
        actual = sum(circles[q] in selected for t in red for q in slots[tails[t]][:len(lowers[t])])
        assert actual == expected


if __name__ == '__main__':
    rng = Random(8349)
    cases = 0
    for n in range(1, 6):
        for p in permutations(range(n)):
            check(p, rng)
            cases += 1
    print(f'{cases} complete charts and {cases*5} independent two-sided forest choices checked')
