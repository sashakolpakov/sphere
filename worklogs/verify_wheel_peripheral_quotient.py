"""Read the wheel words from the parent and test their coset presentations."""

from collections import Counter
from itertools import permutations, product
from random import Random

from regina import engine as regina

from verify_complementary_positive_systems import below
from verify_fixed_paired_prefix_transfer import native_positive
from verify_four_phase_quartet_transfer import quartet
from verify_tree_shore_positive_cycles import inverse


# Words are written with the rightmost letter acting first.
WHEEL = ((1,), (2,), (3,), (4,), (2, -1), (4, -1), (2, 3), (4, 3))


def inverse_word(word):
    return tuple(-i for i in reversed(word))


def cyclic_class(word):
    reduced = []
    for letter in word:
        if reduced and reduced[-1] == -letter:
            reduced.pop()
        else:
            reduced.append(letter)
    while len(reduced) > 1 and reduced[0] == -reduced[-1]:
        reduced = reduced[1:-1]
    word = tuple(reduced)
    if not word:
        return ()
    return min(w[i:] + w[:i] for w in (word, inverse_word(word))
               for i in range(len(w)))


def parent_words():
    # The free quotient kills all pure transports except the v-arrow at l.
    u = ((1, ()), (0, ()), (3, ()), (2, ()))
    v = ((3, (-1,)), (2, ()), (1, ()), (0, ()))
    z = ((0, ()), (1, (3,)), (2, (4,)), (3, (2,)))
    identity = tuple((i, ()) for i in range(4))

    def compose(left, right):
        return tuple((left[j][0], left[j][1] + first) for j, first in right)

    def invert(row):
        result = [None] * len(row)
        for i, (j, word) in enumerate(row):
            result[j] = (i, inverse_word(word))
        return tuple(result)

    rows = (identity, u, v, compose(v, z))
    observed = Counter()
    for j, row in enumerate(rows):
        for earlier in rows[:j]:
            difference = compose(invert(earlier), row)
            remaining = set(range(4))
            while remaining:
                site = min(remaining)
                word = ()
                while site in remaining:
                    remaining.remove(site)
                    site, step = difference[site]
                    word = step + word
                observed[cyclic_class(word)] += 1
    expected = Counter(map(cyclic_class, WHEEL))
    expected[()] += 5
    expected[cyclic_class((1,))] += 1
    assert observed == expected, observed


def wheel_group(clock, a, b, c):
    # Collapse the L path and fill its single return. The other arrows are free.
    size = len(clock)
    rows = (clock, a, b, c)
    backwards = tuple(map(inverse, rows))
    group = regina.GroupPresentation(3 * size)
    for word in WHEEL[1:]:
        unseen = set(range(size))
        while unseen:
            site = min(unseen)
            relation = regina.GroupExpression()
            while site in unseen:
                unseen.remove(site)
                for letter in reversed(word):
                    index = abs(letter) - 1
                    target = rows[index][site] if letter > 0 else backwards[index][site]
                    if index:
                        tail = site if letter > 0 else target
                        relation.addTermLast((index - 1) * size + tail,
                                             1 if letter > 0 else -1)
                    site = target
            group.addRelation(relation)
    group.simplify()
    return group


def verify():
    parent_words()
    rng = Random(50124)
    checked = trivial = 0
    for size in range(1, 8):
        clock = tuple((i + 1) % size for i in range(size))
        rows = list(permutations(range(size)))
        triples = product(rows, repeat=3) if size <= 3 else (
            tuple(rng.choice(rows) for _ in range(3)) for _ in range(36))
        for a, b, c in triples:
            group = wheel_group(clock, a, b, c)
            r, t, q = quartet(inverse(clock), a, b, c)
            native = native_positive(r, t, q)
            assert group.abelianisation() == native.homology()
            if a == clock:
                assert native.isSphere() == (below(clock, c) and below(clock, inverse(b)))
            if group.countGenerators() == 0:
                assert native.isSphere()
                trivial += 1
            elif not group.abelianisation().isTrivial():
                assert not native.isSphere()
            checked += 1
    assert 0 < trivial < checked
    print(f"14 symbolic returns; {checked} wheel groups agree with native abelianizations; "
          f"{trivial} trivial presentations confirmed as spheres.")


if __name__ == "__main__":
    verify()
