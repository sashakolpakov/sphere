"""Price the final chart for the variable-order helper cohorts without intermediate cuts."""

from bisect import bisect_left
from collections import Counter, defaultdict
from itertools import combinations, pairwise

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_localized_clock_guard import read_partitions, seed
from verify_stable_portal_word_shuffles import make_words, price
from verify_two_bank_portal_cohorts import assemble
from verify_two_face_portal_word_certificates import compile_certificate


def check_play(natural, outer):
    sizes = tuple(map(len, natural))
    assert sizes == tuple(map(len, outer)) and all(sizes)
    r, m = sum(sizes), len(sizes)
    n = r + 2 * m
    order, initial, _, _ = seed(n)
    h = len(order)
    active = [initial[2 * j - 1] for j in range(1, h + 1)]
    suffix = [()] * h
    nr = list(range(h + 1))
    op = list(range(h + 1))
    d = [() for _ in range(h + 1)]
    natural_at = {i: t for t, row in enumerate(natural, 1) for i in row}
    outer_at = {i: t for t, row in enumerate(outer, 1) for i in row}
    assert set(natural_at) == set(outer_at) == set(range(1, r + 1))
    for t, (us, osites) in enumerate(zip(natural, outer), 1):
        k = len(us)
        rank = len(order)

        def letter(s):
            return (rank + s,) if s else ()

        ns0 = [*us, r + t, *([r + m + t] * k)]
        os0 = [*([0] * k), n + t, *(n + m + i for i in osites)]
        assert ns0 == sorted(ns0) and os0 == sorted(os0)
        ns = [nr[j] for j in ns0]
        os = [op[j] if j else 0 for j in os0]
        local = [multiply(letter(i - 1), inverse(letter(i))) for i in range(1, 2 * k + 2)]
        _, order, (active, suffix) = assemble(
            (active, suffix), [i - 1 for i in order], (local, [()] * len(local)),
            range(len(local)), ns, os, {rank + i + 1: () for i in range(len(local))},
        )
        nr = [g + bisect_left(ns, g) for g in nr]
        op = [g + bisect_left(os, g) for g in op]

        for g in range(1, h + 1):
            if g <= r:
                stop = natural_at[g]
            elif g <= n:
                stop = (g - r - 1) % m + 1
            elif g <= n + m:
                stop = g - n
            elif g <= n + m + r:
                stop = outer_at[g - n - m]
            else:
                stop = m + 1
            if t < stop:
                count = bisect_left(ns0 if g <= n else os0, g)
                d[g] += letter(count)

    words = make_words(active, suffix)
    total = multiply(*(active[i - 1] for i in order))
    words[0] = multiply(inverse(total), inverse(suffix[0]))
    assert words[0] == (h, *d[h])
    images = {i: multiply((i,), inverse(d[i])) for i in range(1, h + 1)}
    images.update({i: (i,) for i in range(h + 1, len(order) + 1)})
    terminal = {b: evaluate(w, images) for b, w in words.items()}
    assert terminal[0] == (h,)
    diffs = [multiply(inverse(a), b) for a, b in pairwise(d)]
    assert price(terminal) == 4 * h - 1 + 16 * r + 12 * m + 2 * sum(map(len, diffs))
    compile_certificate(order, terminal)
    assert read_partitions(order, sizes) == (tuple(natural), tuple(outer))

    for bank, start in ((natural_at, 1), (outer_at, n + m + 1)):
        for i in range(1, r):
            assert len(diffs[start + i - 1]) <= abs(bank[i] - bank[i + 1])
    runs = set(range(1, r)) | set(range(n + m + 1, n + m + r))
    fixed = sum(len(w) for i, w in enumerate(diffs) if i not in runs)
    assert fixed <= 8 * m

    # In either orientation every normalized path reads strictly increasing
    # chronological letter IDs (possibly skipping rounds with empty prefix).
    paths = [inverse(w) if w and w[0] < 0 else w for w in diffs]
    traffic = defaultdict(Counter)
    for path in paths:
        assert tuple(sorted(set(path))) == path and all(i > h for i in path)
        for a, b in pairwise(path):
            traffic[b][a] += 1
    parent = {b: max(load, key=load.get) for b, load in traffic.items()}
    chart = {i: (i,) for i in range(1, len(order) + 1)}
    chart.update({b: (-a, b) for b, a in parent.items()})
    # Read the inverse back in increasing time, independently checking the basis.
    undo = {i: (i,) for i in chart}
    for b in sorted(parent):
        undo[b] = (*undo[parent[b]], b)
    assert all(evaluate(chart[i], undo) == (i,) for i in chart)
    omitted = sum(sum(load.values()) - max(load.values()) for load in traffic.values())
    changed = {b: evaluate(w, chart) for b, w in terminal.items()}
    length = sum(len(evaluate(w, chart)) for w in diffs)
    assert length <= 2 * sum(bool(w) for w in diffs) + 2 * omitted
    # The 2k+1 low actives have 4k+1 letters before weighting. Each
    # occurrence can acquire one more letter in the temporal chart.
    assert price(changed) <= 4 * h - 1 + 24 * r + 14 * m + 2 * length
    compile_certificate(order, changed)


def main():
    index = (1, 2, 3)
    splits = [(e, tuple(i for i in index if i not in e)) for e in combinations(index, 1)]
    for a in splits:
        for b in splits:
            check_play(a, b)
    check_play(((2, 4), (1,), (3, 5)), ((1, 5), (4,), (2, 3)))
    check_play(((3,), (2, 5), (4,), (1,)), ((5,), (1, 4), (3,), (2,)))
    print('11 plays: literal unsheared assemblies, exact terminal costs, signed time paths and rebased physical certificates checked')


if __name__ == '__main__':
    main()
