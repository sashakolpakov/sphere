"""Verify the fold as cyclic signed words and the interval containment rule."""

from itertools import permutations, product


def compose(a, b):
    return tuple(a[i] for i in b)


def invert(a):
    result = [0] * len(a)
    for i, j in enumerate(a):
        result[j] = i
    return tuple(result)


def cycles(a):
    seen = set()
    for i in range(len(a)):
        if i in seen:
            continue
        orbit = []
        while i not in seen:
            seen.add(i)
            orbit.append(i)
            i = a[i]
        yield tuple(orbit)


def rank(a):
    return len(a) - sum(1 for _ in cycles(a))


def below(a, b):
    return rank(a) + rank(compose(invert(a), b)) == rank(b)


def lift(b, a):
    doubled = [0] * (2 * len(a))
    for i, j in enumerate(b):
        doubled[2 * j] = 2 * i + 1
    for i, j in enumerate(a):
        doubled[2 * i + 1] = 2 * j
    return tuple(doubled)


def normalize(word):
    reverse = tuple(-v for v in reversed(word))
    return min(w[j:] + w[:j] for w in (word, reverse) for j in range(len(w)))


def check(n):
    all_perms = list(permutations(range(n)))
    k = tuple(range(1, n)) + (0,)
    k2 = tuple(range(1, 2 * n)) + (0,)
    intervals = []
    for b, a in product(all_perms, repeat=2):
        folded = lift(b, a)
        assert below(folded, k2) == (below(b, a) and below(a, k))
        if below(folded, k2):
            intervals.append((b, a, folded))

    for b, a, first in intervals:
        for c, d, second in intervals:
            assert below(first, second) == (below(c, b) and below(a, d))
        for t in all_perms:
            doubled_t = lift(invert(t), invert(t))
            letters = [0] * (2 * n)
            for i, j in enumerate(t):
                letters[2 * i] = i + 1
                letters[2 * j + 1] = -i - 1
            actual = sorted(
                normalize(tuple(letters[i] for i in orbit))
                for orbit in cycles(compose(first, doubled_t))
            )
            expected = sorted(
                normalize(tuple(i + 1 for i in orbit))
                for multiplier in (a, b)
                for orbit in cycles(compose(multiplier, t))
            )
            assert actual == expected
    return len(intervals)


if __name__ == "__main__":
    for n in range(1, 6):
        print(f"n={n} intervals={check(n)}")
