"""Check the four-slot obstruction and the Euler-tour change of coordinates."""

from collections import Counter
from itertools import combinations, product
from random import Random

from verify_parallel_turns import rank


def obstruction(x):
    a, b, c, d = x
    step = a ^ b
    assert step == c ^ d
    return (
        all(i.bit_count() == 3 for i in x)
        and step.bit_count() == 4
        and a & b != c & d
        and {a & step, b & step} != {c & step, d & step}
    )


def forced(x):
    links = set()
    count = 0
    for i in range(6):
        ends = tuple(j for j in range(4) if x[j] >> i & 1)
        assert len(ends) % 2 == 0
        if not ends:
            continue
        count += 1
        if len(ends) == 4:
            return False
        links.add(ends)
    return len(links) == 6 and count == 6


def test_nodes():
    small = [a for a in range(64) if a.bit_count() <= 3]
    total = bad = 0
    for a, b, c in product(small, repeat=3):
        x = (a, b, c, a ^ b ^ c)
        if x[-1].bit_count() > 3:
            continue
        total += 1
        assert forced(x) == obstruction(x)
        if forced(x):
            bad += 1
            for digit in range(6):
                assert not forced(tuple(i & ~(1 << digit) for i in x))
    assert bad == 720
    return total, bad


def test_tour(word):
    n = len(word) // 2
    gaps = [1]
    for i in word:
        gaps.append(gaps[-1] ^ (2 << i))
    assert gaps[0] == gaps.pop()
    assert rank([[i for i in range(n + 1) if z >> i & 1] for z in gaps]) == n + 1
    direct = set()
    for selection in range(1 << (2 * n)):
        changes = Counter()
        for index, i in enumerate(word):
            if selection >> index & 1:
                changes[i] += 1
                changes[word[index - 1]] += 1
        if not any(v % 2 for v in changes.values()):
            direct.add(selection)
    coords = {
        sum(((mask & z).bit_count() % 2) << i for i, z in enumerate(gaps))
        for mask in range(1 << (n + 1))
    }
    assert direct == coords
    return sum(1 for i, j in combinations(range(2 * n), 2) if word[i] == word[j])


def main():
    print("Local cases and forced K4s", test_nodes())
    rng = Random(41003)
    for n in range(1, 7):
        for _ in range(10):
            w = list(range(n)) * 2
            rng.shuffle(w)
            assert test_tour(w) == n
    print("Euler coordinates match every binary circulation on each tested word.")


if __name__ == "__main__":
    main()
