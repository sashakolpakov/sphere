"""Build shared anonymous pair-test libraries and read their indices from native covers."""

from itertools import combinations, product
from random import Random

from verify_burst_marks_in_sheet_actions import pack, rename, unpack, unweld
from verify_forward_path_cuts_in_knot_covers import native_path, old_forward_cuts, read_comb


def words(sites, colours, prefix=()):
    if len(prefix) == sites:
        yield prefix
        return
    for value in range(min(colours, max(prefix, default=-1)+2)):
        yield from words(sites, colours, (*prefix, value))


def pairings(sites):
    if not sites:
        yield ()
        return
    for i in range(1, len(sites)):
        for rest in pairings(sites[1:i] + sites[i+1:]):
            yield ((sites[0], sites[i]), *rest)


def all_tests(windows, quotas):
    local = []
    for window, count in zip(windows, quotas, strict=True):
        local.append([pairs for tips in combinations(window, 2*count) for pairs in pairings(tips)])
    return [sum(selection, ()) for selection in product(*local)]


def passes(test, colouring):
    return all(colouring[u] == colouring[v] for u, v in test)


def library(windows, quotas, colours):
    colourings = list(words(sum(map(len, windows)), colours))
    tests = all_tests(windows, quotas)
    cover = [sum(1 << i for i, word in enumerate(colourings) if passes(test, word)) for test in tests]
    missing = (1 << len(colourings))-1
    result = []
    while missing:
        i = max(range(len(tests)), key=lambda i: (cover[i] & missing).bit_count())
        assert cover[i] & missing
        result.append(tests[i])
        missing &= ~cover[i]
    for word in colourings:
        assert any(passes(test, word) for test in result)
    return result, len(colourings)


def native(library, j, g, rng):
    states = [(a, f, r) for a in range(1, 9) for f in range(1, 8) for r in range(f+1, 9)]
    moduli = [len(states)]*j
    b, m = j//g, 4*j+4
    for _ in range(12):
        permutation = rng.sample(range(j), j)
        word = [None]*j
        for i, p in enumerate(permutation):
            word[p] = i//b
        index = next(i for i, test in enumerate(library) if passes(test, word))
        digits = unpack(index, moduli)
        slots = [states[digits[p]] for p in permutation]
        original = rename(native_path(m, permutation, slots, True), rng)
        cuts, _, _ = old_forward_cuts(original, m, j, True)
        repaired = rename(unweld(original, cuts), rng)
        special, names, colours = read_comb(repaired)
        assert special == permutation[0] and not names and len(repaired[0]) == 26*m+4
        restored = pack([states.index(c) for c in colours], moduli)
        assert restored == index and passes(library[restored], word)


def main():
    rng = Random(36021)
    for windows, quotas, g in [([range(8)], [2], 4), ([range(4), range(4, 8)], [1, 1], 2)]:
        tests, colours = library(windows, quotas, g)
        native(tests, 8, g, rng)
        print(f'{g} classes: {len(tests)} shared tests cover all {colours} anonymous words; '
              '12 relabelled forward-cut native round trips')


if __name__ == '__main__':
    main()
