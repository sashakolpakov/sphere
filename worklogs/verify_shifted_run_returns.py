#!/usr/bin/env python3
"""Verify stable LF maps for shifted equal runs and their sentinel repair.

Dependencies: Python standard library only.  No files are written.

Maps act on the left: (f o g)(x) = f(g(x)).  Stable LF sends a last-column
position to its rank after stable sorting.  If C = rho tensor id_d and
S(x) = x+1 modulo pd, the UNMODIFIED shifted row has LF = D_a^-1 C S,
where a=rho(0) and D_a rotates just the d output lanes of letter a.

Renaming the final moved occurrence to a fresh symbol immediately before
a makes LF = C S exactly.  Its lane-zero d-return is rho c rho^(d-1),
conjugate to c rho^d.  Forward LF reads the usual BWT text backwards.

For d=2, the merged unlabelled unoriented word has exactly the dihedral
conjugacy fibre of rho, except that all cycle reflections form one fibre.
Every fibre has size at most 2p.  On fixed-point-free involutions the
exception disappears: the fibres are precisely unoriented chord diagrams.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from itertools import permutations, product
from time import perf_counter


def compose(first: tuple[int, ...], second: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(first[second[index]] for index in range(len(first)))


def power(permutation: tuple[int, ...], exponent: int) -> tuple[int, ...]:
    result = tuple(range(len(permutation)))
    for _ in range(exponent):
        result = compose(permutation, result)
    return result


def inverse(permutation: tuple[int, ...]) -> tuple[int, ...]:
    result = [0] * len(permutation)
    for source, target in enumerate(permutation):
        result[target] = source
    return tuple(result)


def cycle_count(permutation: tuple[int, ...]) -> int:
    unseen = set(range(len(permutation)))
    count = 0
    while unseen:
        current = next(iter(unseen))
        count += 1
        while current in unseen:
            unseen.remove(current)
            current = permutation[current]
    return count


def stable_lf(last_column: tuple[int, ...]) -> tuple[int, ...]:
    # Python's stable sort retains the original order of equal letters.
    sorted_positions = sorted(range(len(last_column)), key=last_column.__getitem__)
    result = [0] * len(last_column)
    for rank, old_position in enumerate(sorted_positions):
        result[old_position] = rank
    return tuple(result)


def shifted_columns(rho: tuple[int, ...], width: int):
    ordinary = tuple(letter for letter in rho for _ in range(width))
    raw = ordinary[1:] + ordinary[:1]
    # Ordinary letters are even; the new odd symbol is immediately before rho(0).
    sentinel = 2 * rho[0] - 1
    repaired = tuple(2 * letter for letter in raw[:-1]) + (sentinel,)
    return raw, repaired, sentinel


def check_shifted_formula(rho: tuple[int, ...], width: int):
    alphabet_size = len(rho)
    size = alphabet_size * width
    raw, repaired, sentinel = shifted_columns(rho, width)
    shift = tuple((index + 1) % size for index in range(size))
    cable = tuple(width * rho[index // width] + index % width for index in range(size))
    correction = tuple(
        width * rho[0] + (index % width - 1) % width
        if index // width == rho[0]
        else index
        for index in range(size)
    )
    repaired_expected = compose(cable, shift)
    assert stable_lf(raw) == compose(correction, repaired_expected)
    repaired_lf = stable_lf(repaired)
    assert repaired_lf == repaired_expected

    full_return = power(repaired_lf, width)
    assert all(full_return[width * index] % width == 0 for index in range(alphabet_size))
    return_map = tuple(full_return[width * index] // width for index in range(alphabet_size))
    cycle = tuple((index + 1) % alphabet_size for index in range(alphabet_size))
    expected_return = compose(rho, compose(cycle, power(rho, width - 1)))
    assert return_map == expected_return
    assert compose(inverse(rho), compose(return_map, rho)) == compose(
        cycle, power(rho, width)
    )
    assert cycle_count(repaired_lf) == cycle_count(return_map)
    return repaired, sentinel, repaired_lf


def bwt_from_rotations(text: tuple[int, ...]):
    starts = tuple(sorted(range(len(text)), key=lambda start: text[start:] + text[:start]))
    last = tuple(text[(start - 1) % len(text)] for start in starts)
    return last, starts


def inverse_bwt(last_column: tuple[int, ...], sentinel: int) -> tuple[int, ...]:
    assert last_column.count(sentinel) == 1
    lf = stable_lf(last_column)
    assert cycle_count(lf) == 1
    current = last_column.index(sentinel)
    backwards = []
    for _ in last_column:
        backwards.append(last_column[current])
        current = lf[current]
    return tuple(reversed(backwards))


def check_generic_bwt(alphabet_size: int, max_length: int) -> int:
    cases = 0
    for length in range(max_length + 1):
        for word in product(range(alphabet_size), repeat=length):
            for sentinel in (-1, 1, 2 * alphabet_size + 1):
                text = tuple(2 * letter for letter in word) + (sentinel,)
                for offset in (0, len(text) // 2):
                    rotated = text[offset:] + text[:offset]
                    last, starts = bwt_from_rotations(rotated)
                    row_of_start = inverse(starts)
                    expected = tuple(
                        row_of_start[(start - 1) % len(text)] for start in starts
                    )
                    assert stable_lf(last) == expected
                    assert cycle_count(expected) == 1
                    assert inverse_bwt(last, sentinel) == text
                    cases += 1
    return cases


def involutions(size: int):
    current = list(range(size))

    def generate(unused: tuple[int, ...]):
        if not unused:
            yield tuple(current)
            return
        first = unused[0]
        current[first] = first
        yield from generate(unused[1:])
        for partner in unused[1:]:
            current[first] = partner
            current[partner] = first
            yield from generate(tuple(site for site in unused[1:] if site != partner))
            current[partner] = partner
        current[first] = first

    yield from generate(tuple(range(size)))


def rotations(word: tuple[int, ...]):
    for start in range(len(word)):
        yield word[start:] + word[:start]


def first_occurrence_names(word: tuple[int, ...]) -> tuple[int, ...]:
    names = {}
    result = []
    for letter in word:
        if letter not in names:
            names[letter] = len(names)
        result.append(names[letter])
    return tuple(result)


def unlabelled_dihedral_code(word: tuple[int, ...]) -> tuple[int, ...]:
    return min(
        first_occurrence_names(rotated)
        for direction in (word, tuple(reversed(word)))
        for rotated in rotations(direction)
    )


def decoded_involutions(word: tuple[int, ...]) -> set[tuple[int, ...]]:
    alphabet_size = len(word) // 2
    candidates = set()
    for direction in (word, tuple(reversed(word))):
        for rotated in rotations(direction):
            even, odd = rotated[::2], rotated[1::2]
            if len(set(even)) != alphabet_size or set(odd) != set(even):
                continue
            names = {letter: index for index, letter in enumerate(even)}
            rho = [0] * alphabet_size
            for index, letter in enumerate(odd):
                rho[(index + 1) % alphabet_size] = names[letter]
            candidate = tuple(rho)
            if power(candidate, 2) == tuple(range(alphabet_size)):
                candidates.add(candidate)
    assert len(candidates) <= 2 * alphabet_size
    return candidates


def reflections(size: int) -> set[tuple[int, ...]]:
    return {tuple((axis - index) % size for index in range(size)) for axis in range(size)}


def dihedral_conjugates(rho: tuple[int, ...]) -> set[tuple[int, ...]]:
    size = len(rho)
    result = set()
    for offset in range(size):
        for sign in (-1, 1):
            change = tuple((offset + sign * index) % size for index in range(size))
            result.add(compose(change, compose(rho, inverse(change))))
    return result


def predicted_fibre(rho: tuple[int, ...]) -> set[tuple[int, ...]]:
    cycle_reflections = reflections(len(rho))
    return cycle_reflections if rho in cycle_reflections else dihedral_conjugates(rho)


def fixed_point_free(rho: tuple[int, ...]) -> bool:
    return all(source != target for source, target in enumerate(rho))


def check_involution_fibres(alphabet_size: int):
    fibres = defaultdict(set)
    total = 0
    for rho in involutions(alphabet_size):
        last, sentinel, lf = check_shifted_formula(rho, 2)
        assert cycle_count(lf) == 1
        text = inverse_bwt(last, sentinel)
        assert bwt_from_rotations(text)[0] == last

        first_column = tuple(sorted(last))
        current = 1  # Lane one of block zero.
        forward_word = []
        for _ in last:
            symbol = first_column[current]
            forward_word.append(rho[0] if symbol == sentinel else symbol // 2)
            current = lf[current]
        forward_word = tuple(forward_word)
        predicted = tuple(
            letter
            for index in range(alphabet_size)
            for letter in (index, rho[(index + 1) % alphabet_size])
        )
        assert forward_word == predicted
        merged_text = tuple(rho[0] if symbol == sentinel else symbol // 2 for symbol in text)
        assert min(rotations(merged_text)) == min(rotations(tuple(reversed(forward_word))))
        code = unlabelled_dihedral_code(forward_word)
        assert rho in decoded_involutions(code)
        fibres[code].add(rho)
        total += 1
    fpf_fibres = []
    cycle_reflections = reflections(alphabet_size)
    for code, actual_fibre in fibres.items():
        assert decoded_involutions(code) == actual_fibre
        assert len(actual_fibre) <= 2 * alphabet_size
        for rho in actual_fibre:
            assert predicted_fibre(rho) == actual_fibre
        fpf_fibre = {rho for rho in actual_fibre if fixed_point_free(rho)}
        if fpf_fibre:
            fpf_fibres.append(fpf_fibre)
            for rho in fpf_fibre:
                assert dihedral_conjugates(rho) == fpf_fibre

    # Even-p vertex-axis reflections have two fixed points; edge-axis
    # reflections have none and already form one dihedral conjugacy class.
    if alphabet_size % 2 == 0:
        edge_reflections = set()
        for axis in range(alphabet_size):
            reflection = tuple(
                (axis - index) % alphabet_size for index in range(alphabet_size)
            )
            fixed = sum(source == target for source, target in enumerate(reflection))
            assert fixed == (2 if axis % 2 == 0 else 0)
            if axis % 2:
                edge_reflections.add(reflection)
        assert len(edge_reflections) == alphabet_size // 2
        assert edge_reflections in fpf_fibres
        assert {rho for rho in cycle_reflections if fixed_point_free(rho)} == edge_reflections
    else:
        assert not fpf_fibres
        assert all(
            sum(source == target for source, target in enumerate(rho)) == 1
            for rho in cycle_reflections
        )

    # The cyclic dihedral actions degenerate at p=1,2; keep these explicit.
    if alphabet_size == 1:
        assert list(fibres.values()) == [{(0,)}]
    if alphabet_size == 2:
        assert list(fibres.values()) == [{(0, 1), (1, 0)}]
        assert fpf_fibres == [{(1, 0)}]
    return (
        total,
        len(fibres),
        max(map(len, fibres.values())),
        sum(map(len, fpf_fibres)),
        len(fpf_fibres),
        max(map(len, fpf_fibres), default=0),
    )


def check_single_return_fraction(max_length: int) -> tuple[int, int]:
    """Count all last columns over three letters and one distinct sentinel."""
    columns = profiles = 0
    for length in range(1, max_length + 1):
        totals = defaultdict(int)
        successful = defaultdict(int)
        for ordinary in product(range(3), repeat=length - 1):
            counts = tuple(ordinary.count(letter) for letter in range(3))
            for cut in range(length):
                column = ordinary[:cut] + (-1,) + ordinary[cut:]
                totals[counts] += 1
                if cycle_count(stable_lf(column)) == 1:
                    successful[counts] += 1
        for counts, total in totals.items():
            assert length * successful[counts] == total
        columns += sum(totals.values())
        profiles += len(totals)
    return columns, profiles


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-permutation-size", type=int, default=6)
    parser.add_argument("--max-width", type=int, default=4)
    parser.add_argument("--max-involution-size", type=int, default=8)
    args = parser.parse_args()
    assert min(args.max_permutation_size, args.max_width, args.max_involution_size) >= 1
    started = perf_counter()
    formula_cases = 0
    for size in range(1, args.max_permutation_size + 1):
        for rho in permutations(range(size)):
            for width in range(1, args.max_width + 1):
                check_shifted_formula(rho, width)
                formula_cases += 1
    print(f"shifted-run and repaired-return formulas: {formula_cases} cases PASS")
    raw, _, _ = shifted_columns((0, 1), 2)
    assert stable_lf(raw) == (0, 2, 3, 1)
    print("raw rho=id, p=d=2: LF=(0,2,3,1), not the naive full shift")
    bwt_cases = sum(check_generic_bwt(size, 5) for size in range(1, 4))
    print(f"generic distinct-sentinel BWT and inverse: {bwt_cases} cases PASS")
    columns, profiles = check_single_return_fraction(7)
    print(f"exact single-return fraction: {columns} columns in {profiles} profiles PASS")
    for size in range(1, args.max_involution_size + 1):
        total, classes, largest, fpf_total, fpf_classes, fpf_largest = (
            check_involution_fibres(size)
        )
        print(
            f"p={size}: involutions={total}, unlabelled dihedral words={classes}, "
            f"largest exact fibre={largest} <= {2 * size}; "
            f"fixed-point-free={fpf_total}, chord diagrams={fpf_classes}, "
            f"largest restricted fibre={fpf_largest}"
        )
    print(
        "PASS: formulas, full cycles, orientation, exact dihedral/reflection fibres "
        "and fixed-point-free injectivity; "
        f"{perf_counter() - started:.3f}s"
    )


if __name__ == "__main__":
    main()
