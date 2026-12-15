"""Recognise all 7! registrations on each second-block slice and check the crossing by words."""

from collections import Counter
from itertools import permutations

from verify_tree_shore_positive_cycles import compose, cycles, inverse, native_table


R = (0, 2, 1, 6, 5, 4, 3)
V = (1, 3, 2, 0, 6, 5, 4)
ACTIVE = (3, 2, 5, 4, 0, 6, 1)
CROSSING = (6, 1, 2, 3, 4, 0, 5)


def doubled_rows(a, b):
    e = len(a)
    return (*R, *range(e, 2 * e)), (*range(e, 2 * e), *V), (*a, *(e + x for x in b))


def check_word_certificate():
    r, v, t = doubled_rows(ACTIVE, CROSSING)
    ri = inverse(r)
    words = [word for f in (t, compose(t, v), compose(t, ri), compose(t, compose(v, ri)))
             for word in cycles(f)]
    killed = set()

    def reduced_words():
        return {tuple(i for i in word if i not in killed) for word in words}

    def kill_singletons(order):
        for i in order:
            assert (i,) in reduced_words()
            killed.add(i)

    kill_singletons((8, 9, 10, 11, 3, 2))
    assert {(1, 5), (0, 1, 5)} <= reduced_words()
    killed.add(0)
    kill_singletons((4, 13, 1, 5, 7, 6, 12))
    assert killed == set(range(14))


def check_slice(a, expected):
    e = len(a)
    c = compose(inverse(R), V)
    shifted_face = compose(inverse(R), compose(a, V))
    tally = Counter()
    survivors = []
    signatures = set()
    # Both fixed templates have a connected old 013 submap.
    u = compose(inverse(a), R)
    reached = {0}
    while True:
        expanded = reached | {p[x] for p in (u, V) for x in reached}
        if reached == expanded:
            break
        reached = expanded
    assert len(reached) == e

    for b in permutations(range(e)):
        twice_genus = e + 1 - len(cycles(b)) - len(cycles(compose(b, c)))
        assert twice_genus >= 0 and twice_genus % 2 == 0
        genus = twice_genus // 2
        table = native_table(*doubled_rows(a, b))
        sphere = table.isSphere()
        tally[genus, sphere] += 1
        if sphere:
            assert len(cycles(b)) + len(cycles(compose(b, shifted_face))) == e + len(cycles(shifted_face))
            signatures.add(table.isoSig())
            survivors.append((genus, b))

    total = [tally[g, False] + tally[g, True] for g in range(4)]
    spheres = [tally[g, True] for g in range(4)]
    assert total == [429, 2310, 2121, 180]
    assert spheres == expected
    print(f"A={a}: candidates {total}, spheres {spheres}, distinct signatures {len(signatures)}")
    if a == ACTIVE:
        assert len(signatures) == len(survivors) == 5
        assert [b for genus, b in survivors if genus > 0] == [CROSSING]


if __name__ == "__main__":
    check_word_certificate()
    check_slice(tuple(range(7)), [429, 0, 0, 0])
    check_slice(ACTIVE, [4, 1, 0, 0])
