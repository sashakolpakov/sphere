"""Check the split relations in the numbered positive cycle-word presentation."""

import argparse
from itertools import permutations
from math import factorial


def cycles(permutation):
    seen = set()
    for start in range(len(permutation)):
        if start in seen:
            continue
        orbit = []
        current = start
        while current not in seen:
            orbit.append(current)
            seen.add(current)
            current = permutation[current]
        yield orbit


def cyclically_reduce(word):
    reduced = []
    for letter in word:
        if reduced and reduced[-1] == -letter:
            reduced.pop()
        else:
            reduced.append(letter)
    left, right = 0, len(reduced)
    while right - left >= 2 and reduced[left] == -reduced[right - 1]:
        left += 1
        right -= 1
    return tuple(reduced[left:right])


def check(order):
    m = len(order)
    n = 4 * m + 1
    partner = list(range(n))
    guard = list(range(n))
    letters = [0] * n
    for i, left in enumerate(order, start=1):
        before, middle, after = range(m + 3 * i - 2, m + 3 * i + 1)
        partner[left], partner[middle] = middle, left
        partner[before], partner[after] = after, before
        guard[before], guard[after] = after, before
        letters[left], letters[middle] = i, -i

    guard_return = [guard[mate] for mate in partner]
    for site, mate in enumerate(guard):
        if site != mate:
            assert guard_return[site] == site
    assert tuple(partner[m + 3 * i - 1] for i in range(1, m + 1)) == order

    for i in range(1, m + 1):
        middle = m + 3 * i - 1
        prefix_return = [(mate + 1) % (middle + 1) if mate <= middle else mate
                         for mate in partner]
        words = []
        for orbit in cycles(prefix_return):
            word = cyclically_reduce(letters[s] for s in orbit if abs(letters[s]) >= i)
            if word:
                words.append(word)
        assert sorted(words) == [(-i,), (i,)], (order, i, words)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=7)
    args = parser.parse_args()
    for size in range(1, args.through + 1):
        for order in permutations(range(1, size + 1)):
            check(order)
        print(f"{size} pairs: all {factorial(size)} orders passed", flush=True)
