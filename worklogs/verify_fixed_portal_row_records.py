"""Erase all target labels and round-trip the fixed-order two-disk row record."""

from itertools import permutations, product
from math import comb

from verify_final_matching_words import matching_data
from verify_matching_chronology_kernels import comparison_mask, from_green_curves
from verify_multiband_green_paths import ordered_slots
from verify_two_face_portal_word_certificates import compile_certificate


def boundaries(order, rows):
    for side, bands in enumerate(ordered_slots(range(1, len(order) + 1), order)):
        yield [p for b in bands for p in (reversed(rows[b]) if side else rows[b])]


def encode(order, rows, chords):
    paragraphs = []
    for points, pairs in zip(boundaries(order, rows), chords):
        partner = {v: w for pair in pairs for v, w in (pair, pair[::-1])}
        index = {p: i for i, p in enumerate(points)}
        paragraphs.append("".join("(" if i < index[partner[p]] else ")"
                                  for i, p in enumerate(points)))
    return tuple(len(rows[b]) for b in range(2 * len(order) + 1)), tuple(paragraphs)


def decode(order, record):
    lengths, paragraphs = record
    rows = {}
    start = 0
    for b, n in enumerate(lengths):
        rows[b] = list(range(start, start + n))
        start += n
    chords = []
    for points, paragraph in zip(boundaries(order, rows), paragraphs):
        pairs, stack = [], []
        for p, symbol in zip(points, paragraph, strict=True):
            if symbol == "(":
                stack.append(p)
            else:
                assert symbol == ")" and stack
                pairs.append((stack.pop(), p))
        assert not stack
        chords.append(pairs)
    return rows, chords


def formal_count(h, d):
    def pairs(s):
        if s % 2:
            return 0
        return (comb(s, s // 2) // (s // 2 + 1)) ** 2

    def all_rows(b, remaining, s):
        if b == 2 * h + 1:
            return pairs(s)
        weight = 1 + b % 2
        return sum(all_rows(b + 1, remaining - n * weight, s + n)
                   for n in range(remaining // weight + 1))

    actual = all_rows(0, d, 0)
    grouped = sum(comb(u + h, h) * comb(v + h - 1, h - 1) * pairs(u + v)
                  for v in range(d // 2 + 1) for u in range(d - 2 * v + 1))
    assert actual == grouped <= 4 ** d * comb(d + 2 * h + 1, 2 * h + 1)


def check_system(destinations, schedule):
    _, order, words, _ = matching_data(destinations, schedule)
    rows, chords, cost, _ = compile_certificate(order, words)
    record = encode(order, rows, chords)
    new_rows, new_chords = decode(order, record)
    assert encode(order, new_rows, new_chords) == record
    renumber = {p: q for b in rows for p, q in zip(rows[b], new_rows[b], strict=True)}
    for original, rebuilt in zip(chords, new_chords, strict=True):
        assert {frozenset((renumber[p], renumber[q])) for p, q in original} == {
            frozenset(pair) for pair in rebuilt}
    assert sum((1 + b % 2) * n for b, n in enumerate(record[0])) == cost
    assert from_green_curves(destinations, new_rows, new_chords) == comparison_mask(destinations, schedule)
    return record


def main():
    for h in range(1, 4):
        for d in range(11):
            formal_count(h, d)
    sites = (1, 2, 3)
    for destinations in permutations(sites):
        for schedule in permutations(sites):
            check_system(destinations, schedule)
    r, m = 4, 2
    destinations = (*range(m + 1, m + r + 1), *range(1, m + 1))
    distinct = set()
    for bins in product(range(m + 1), repeat=r):
        schedule = []
        for j in range(m + 1):
            schedule.extend(i for i, c in enumerate(bins, 1) if c == j)
            if j < m:
                schedule.append(r + j + 1)
        distinct.add(check_system(destinations, schedule))
    assert len(distinct) == (m + 1) ** r
    print("33 formal record counts checked; 36 matching histories and "
          "81 distinct clock fillings recovered after erasing all word labels")


if __name__ == "__main__":
    main()
