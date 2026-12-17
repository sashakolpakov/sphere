"""Compare the induced two-bank tables against recognition and permutation groups."""
from collections import Counter, deque
from itertools import permutations, product
from math import factorial

from verify_clock_cycle_substitution import cycles, inverse, six_word_nullity, transitive
from verify_simultaneous_cube_insertions import material
from verify_three_partition_sphere_fibres import planar_pair


def compose(left, right):
    return tuple(left[i] for i in right)


def banks(left, right):
    return (*left, *(len(left) + i for i in right))


def induced(s, u, v, crossing=None):
    m = len(s)
    crossing = tuple(range(m)) if crossing is None else crossing
    a = (*(m + i for i in crossing), *inverse(crossing))
    return a, banks(s, inverse(s)), banks(u, inverse(v))


def group_size(generators):
    identity = tuple(range(len(generators[0])))
    seen = {identity}
    todo = deque([identity])
    while todo:
        current = todo.popleft()
        for generator in generators:
            other = compose(generator, current)
            if other not in seen:
                seen.add(other)
                todo.append(other)
    return len(seen)


def check_triples(m):
    counts = Counter()
    for rows in product(permutations(range(m)), repeat=3):
        if not transitive(rows):
            continue
        doubled = induced(*rows)
        assert transitive(doubled)
        assert six_word_nullity(rows) == six_word_nullity(doubled)
        sphere = material(rows).isSphere()
        assert sphere == material(doubled).isSphere()
        counts[sphere] += 1
    return counts


def check_rigidity(m):
    identity = tuple(range(m))
    s = (*range(1, m), 0)
    a, _, _ = induced(s, identity, identity)
    trials = 0
    for candidate in permutations(identity):
        if len(cycles(candidate)) == 1:
            assert planar_pair(a, banks(candidate, inverse(s))) == (candidate == s)
            trials += 1
    return trials


def check_alignments():
    s = (1, 0, 3, 2, 5, 4)
    u = (1, 2, 3, 4, 5, 0)
    t = (0, 3, 2, 1, 5, 4)
    counts = Counter()
    for p in permutations(range(6)):
        if compose(p, s) != compose(s, p):
            continue
        v = compose(inverse(p), compose(t, p))
        rows = (s, u, v)
        doubled = induced(s, u, t, p)
        sphere = material(rows).isSphere()
        assert sphere == material(doubled).isSphere()
        assert six_word_nullity(rows) == six_word_nullity(doubled)
        counts[sphere] += 1
    return counts


if __name__ == "__main__":
    for degree in range(1, 5):
        print(degree, "source and target recognition", check_triples(degree), flush=True)
    print("individual cycle orders", sum(map(check_rigidity, range(2, 9))), flush=True)
    print("alignment sphere tests", check_alignments(), flush=True)
    s = (0, 1, 2, 3, 4)
    u = (1, 2, 3, 4, 0)
    v = (1, 0, 2, 3, 4)
    assert material(induced(s, u, v)).isSphere()
    order = group_size(induced(s, u, v))
    assert order == 2 * factorial(5) ** 2
    print("induced group order", order)
