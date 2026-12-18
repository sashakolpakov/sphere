"""Check the four-block comparison, projected words and native sphere quotient."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_complementary_packet_returns import component_count
from verify_permutation_cycle_splits import native_table
from verify_tree_shore_positive_cycles import compose, cycles, inverse
from verify_two_packet_clock_trees import preceding


def matchings(a, b, q):
    return native_table(b, compose(inverse(a), b), compose(inverse(b), q))


def normal_word(word):
    reduced = []
    for letter in word:
        if reduced and reduced[-1] == -letter:
            reduced.pop()
        else:
            reduced.append(letter)
    while len(reduced) > 1 and reduced[0] == -reduced[-1]:
        reduced = reduced[1:-1]
    if not reduced:
        return ()
    backwards = [-i for i in reversed(reduced)]
    return min(tuple(reading[i:] + reading[:i]) for reading in (reduced, backwards)
               for i in range(len(reading)))


def read_rows(row, letters):
    words = Counter(normal_word([letters[i] for i in block]) for block in cycles(row))
    words.pop((), None)
    return words


def check(a, b, pi):
    n = len(a)
    dart_count = 4*n
    d = tuple(4*(index//4) + (index+1) % 4 for index in range(dart_count))
    r = [None] * dart_count
    u = [None] * dart_count
    letters = [None] * dart_count
    for i in range(n):
        for outgoing, incoming, old in ((1, 0, a), (2, 3, b)):
            start = 4*i + outgoing
            old_mate = 4*old[i] + incoming
            new_mate = 4*pi[i] + incoming
            r[start], r[old_mate] = old_mate, start
            u[start], u[new_mate] = new_mate, start
            letters[start], letters[new_mate] = i+1, -i-1
    r, u = tuple(r), tuple(u)
    t = compose(r, d)
    q = compose(u, r)
    assert component_count(cycles(r) + cycles(d), dart_count) == 1
    assert len(cycles(r)) + len(cycles(d)) + len(cycles(t)) == dart_count+2
    roles = (1, 0, 3, 2)
    for i in range(dart_count):
        assert r[i] % 4 == u[i] % 4 == roles[i % 4]
        assert q[i] % 4 == i % 4
    assert tuple(r[4*i+1]//4 for i in range(n)) == a
    assert tuple(r[4*i+2]//4 for i in range(n)) == b
    assert tuple(u[4*i+1]//4 for i in range(n)) == pi

    conjugated = [compose(r, compose(row, r)) for row in (q, compose(r, q), compose(t, q))]
    ru, single, du = conjugated
    assert (ru, single, du) == (compose(r, u), u, compose(d, u))
    ordinary = list(range(1, n+1))
    pure = read_rows(pi, ordinary)
    others = read_rows(compose(inverse(a), pi), ordinary) + read_rows(compose(inverse(b), pi), ordinary)
    assert not read_rows(u, letters)
    assert read_rows(du, letters) == pure + pure
    assert read_rows(ru, letters) == others + others

    source = matchings(a, b, pi)
    result = matchings(r, inverse(t), q)
    assert result.size() == 8*n
    assert source.homology() == result.homology()
    assert source.isSphere() == result.isSphere()
    return source.isSphere()


if __name__ == "__main__":
    rng = Random(419330)
    passing = count = 0
    for n in range(1, 8):
        names = tuple(range(n))
        clock = names[1:] + names[:1]
        prefixes = [row for row in permutations(names) if preceding(row, clock)]
        for _ in range(40):
            a, b = rng.choice(prefixes), rng.choice(prefixes)
            if component_count(cycles(a) + cycles(b), n) == 1:
                passing += check(a, b, tuple(rng.sample(names, n)))
                count += 1
    print(f"Verified words and native quotients on {count} tables, including {passing} spheres.")
