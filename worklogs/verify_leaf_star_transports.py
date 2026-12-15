"""Check leaf transports against Regina and the full-cycle commuting formula."""

from collections import Counter
from itertools import permutations
from math import comb, prod

from verify_triangular_partition_sphere_transfer import sphere_table


def compose(first, second):
    return tuple(first[i] for i in second)


def inverse(word):
    result = [0] * len(word)
    for i, j in enumerate(word):
        result[j] = i
    return tuple(result)


def cycles(word):
    remaining = set(range(len(word)))
    answer = []
    while remaining:
        current = next(iter(remaining))
        orbit = []
        while current in remaining:
            remaining.remove(current)
            orbit.append(current)
            current = word[current]
        answer.append(orbit)
    return answer


def connected(r, v):
    reached = {0}
    frontier = [0]
    while frontier:
        point = frontier.pop()
        for new in (r[point], v[point]):
            if new not in reached:
                reached.add(new)
                frontier.append(new)
    return len(reached) == len(r)


def planar(r, v):
    faces = cycles(compose(r, inverse(v)))
    return len(cycles(r)) + len(cycles(v)) + len(faces) == len(r) + 2


def face_product(r, v):
    counts = [sum(v[i] == i for i in face) for face in cycles(compose(r, inverse(v)))]
    return prod(comb(2 * k, k) // (k + 1) for k in counts)


def check_leaf_case():
    n_trials = n_maps = 0
    for n in range(1, 5):
        all_words = list(permutations(range(n)))
        for r in all_words:
            for v in all_words:
                if not connected(r, v) or not planar(r, v):
                    continue
                successes = 0
                for t in all_words:
                    if any(t[i] != i and v[i] != i for i in range(n)):
                        continue
                    tv = compose(t, v)
                    # Reorder the colours so the fixed matching is last.
                    answer = sphere_table((r, tv, t)).isSphere()
                    assert answer == planar(r, tv)
                    successes += answer
                    n_trials += 1
                assert successes == face_product(r, v)
                n_maps += 1
    print(f"{n_trials} leaf transports on {n_maps} labelled connected plane maps agree with Regina")


def check_all_commuting():
    n_maps = 0
    for n in range(1, 8):
        r = tuple((i + 1) % n for i in range(n))
        noncrossing = {v for v in permutations(range(n)) if planar(r, v)}
        for v in noncrossing:
            successes = sum(
                compose(t, v) in noncrossing and compose(t, v) == compose(v, t)
                for t in noncrossing
            )
            profile = Counter(len(star) for star in cycles(v))
            assert successes == (2 ** profile[2]) * face_product(r, v)
            n_maps += 1
    print(f"{n_maps} noncrossing permutations give the commuting count")


if __name__ == "__main__":
    check_leaf_case()
    check_all_commuting()
