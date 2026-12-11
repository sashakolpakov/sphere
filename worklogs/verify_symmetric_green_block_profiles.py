"""Check the order-comparison profiles and the reverse class encoding."""

from collections import defaultdict
from itertools import permutations
from random import Random


def sign(value):
    return (value > 0) - (value < 0)


def fixture(size, profile_type, seed):
    rng = Random(seed)
    matched = list(range(size))
    rng.shuffle(matched)
    cross = [[rng.randrange(-2, 3) for _ in range(size)] for _ in range(size)]
    # Python's odd indices are the paper's even ranks.
    if profile_type == 'interval':
        cross = [[sign(matched[i] - j) for j in range(size)] for i in range(size)]
    elif profile_type == 'common':
        for red, green in enumerate(matched):
            if green % 2 == 1:
                for odd_green in range(0, size, 2):
                    cross[red][odd_green] = -sign(odd_green - green)
    red_skew = [
        [
            sign(matched[i] - matched[k])
            - cross[i][matched[k]]
            + cross[k][matched[i]]
            for k in range(size)
        ]
        for i in range(size)
    ]
    return red_skew, cross, tuple(matched)


def compatible(red_skew, cross, matching):
    for i, green in enumerate(matching):
        for k in range(i):
            other = matching[k]
            observed = red_skew[i][k] + cross[i][other] - cross[k][green]
            if observed != sign(green - other):
                return False
    return True


def check_assignment(red_skew, cross, matching):
    size = len(matching)
    odd = range(0, size, 2)
    even = range(1, size, 2)
    partners = {green: red for red, green in enumerate(matching)}
    classes = defaultdict(list)
    for green in odd:
        profile = tuple(
            sign(green - anchor) + cross[partners[anchor]][green] for anchor in even
        )
        red = partners[green]
        red_profile = tuple(
            red_skew[red][partners[anchor]] + cross[red][anchor] for anchor in even
        )
        assert red_profile == profile
        classes[profile].append(green)

    # Check every possible size cutoff, including the single broad class case.
    for cutoff in range(len(odd) + 1):
        large = [group for group in classes.values() if len(group) > cutoff]
        intervals = [(j, jp) for group in large for j, jp in zip(group, group[1:])]
        for rank in even:
            red = partners[rank]
            pool = {
                other for other in even
                if all(
                    cross[red][j] - cross[red][jp] == 2 * (j < other < jp)
                    for j, jp in intervals
                )
            }
            assert rank in pool
            for left, right in intervals:
                if rank == left + 1:
                    assert all(left < other < right for other in pool)
    return max(map(len, classes.values()))


def main():
    checked = 0
    found = 0
    for size in (4, 6, 8):
        for profile_type in ('random', 'common', 'interval'):
            for seed in range(3):
                red_skew, cross, chosen = fixture(size, profile_type, seed)
                chosen_seen = False
                fixture_matches = 0
                for matching in permutations(range(size)):
                    checked += 1
                    if not compatible(red_skew, cross, matching):
                        continue
                    found += 1
                    fixture_matches += 1
                    largest = check_assignment(red_skew, cross, matching)
                    if matching == chosen:
                        chosen_seen = True
                        if profile_type == 'common':
                            assert largest == size // 2
                assert chosen_seen
                if profile_type == 'interval':
                    assert fixture_matches >= 2 ** (size // 2)
    print(f"Checked {checked:,} candidate permutations and {found:,} compatible assignments.")


if __name__ == "__main__":
    main()
