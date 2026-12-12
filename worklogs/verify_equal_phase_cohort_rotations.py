"""Check cohort returns in the full phase tuple and the star rotation convention."""

from itertools import combinations, product
from random import Random

from verify_one_spare_unlink_phase_pages import cross, transposition


def band(first, second):
    left, right = sorted((first, second))
    transport = [(i, 1) for i in range(left, right - 1)]
    return transport + [(right - 1, 1)] + [(i, -1) for i, _ in reversed(transport)]


def star(sites, anchor):
    anchor_index = sites.index(anchor)
    word = []
    for offset in range(1, len(sites)):
        tip = sites[(anchor_index - offset) % len(sites)]
        word.extend(band(anchor, tip))
    return word


def hurwitz(entries, word):
    result = list(entries)
    for i, sign in word:
        cross(result, i, sign)
    return result


def check_phase_tuples():
    count = 0
    phases = [transposition(4, 3, a) for a in range(3)]
    for data in product(range(3), repeat=6):
        sequence = [0, 1, 2, *data]
        entries = [phases[a] for a in sequence]
        for phase in range(3):
            choices = [i for i, a in enumerate(sequence) if a == phase]
            for size in range(2, len(choices) + 1):
                for sites in combinations(choices, size):
                    for anchor in sites:
                        assert hurwitz(entries, star(sites, anchor)) == entries
                        count += 1
    return count


def check_braid_action():
    rng = Random(842)
    count = 0
    for n in range(3, 9):
        for _ in range(3):
            entries = []
            fibre = list(range(8))
            for _ in range(n):
                rng.shuffle(fibre)
                entries.append(tuple(fibre))
            for size in range(2, n + 1):
                for sites in combinations(range(n), size):
                    boundary = []
                    for left, right in zip(sites, sites[1:]):
                        boundary.extend(band(left, right))
                    expected = hurwitz(entries, boundary)
                    for anchor in sites:
                        assert hurwitz(entries, star(sites, anchor)) == expected
                        count += 1
    return count


if __name__ == "__main__":
    print(f"Checked {check_phase_tuples():,} anchored full-tuple phase returns.")
    print(f"Checked {check_braid_action():,} polygon actions on permutation tuples.")
