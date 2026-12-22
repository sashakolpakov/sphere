"""Erase a tree of involution pairs, including nontrivial choices of the tree."""

from itertools import combinations
from random import Random

from verify_free_cubic_trees import first, orbit_word
from verify_residue_complements import from_cycles, inv, mul
from verify_three_letter_square_root import c, orbits


def plane(a, b):
    assert len(orbits(a, b)) == 1
    assert c(a) + c(b) + c(mul(a, inv(b))) == len(a) + 2


def check(a, b, x, rng):
    for left, right in combinations((a, b, x), 2):
        plane(left, right)
    p = len(x) // 2
    q = c(a) + c(b) - 2
    assert 0 < q <= p
    oo = orbits(mul(inv(a), b), mul(inv(a), x))
    assert len(oo) == p - q + 1
    for orbit in oo:
        orbit_word(a, b, x, orbit)
    label = {i: j for j, orbit in enumerate(oo) for i in orbit}
    tree = []
    order = rng.sample(range(2 * p), 2 * p)
    for i in order:
        u, v = label[i], label[x[i]]
        if u != v:
            tree.append((i, x[i]))
            label = {j: u if t == v else t for j, t in label.items()}
    assert len(tree) == p - q
    deleted = {i for pair in tree for i in pair}
    keep = sorted(set(range(2 * p)) - deleted)

    def restrict(g):
        ret = first(g, keep)
        return tuple(keep.index(ret[i]) for i in keep)

    left, right, match = map(restrict, (a, b, x))
    assert c(left) == c(a) and c(right) == c(b)
    for g, h in combinations((left, right, match), 2):
        plane(g, h)
    start = tuple(i if i in deleted else x[i] for i in range(len(x)))
    for g in (a, b):
        cycles = orbits(mul(g, start))
        pos = {i: (t, j) for t, row in enumerate(cycles) for j, i in enumerate(row)}
        for i, j in tree:
            assert pos[i][0] == pos[j][0]
        for (i, j), (k, l) in combinations(tree, 2):
            left, right = sorted((pos[i], pos[j]))
            assert (left < pos[k] < right) == (left < pos[l] < right)
        cur = list(start)
        rng.shuffle(tree)
        for i, j in tree:
            before = c(mul(g, cur))
            cur[i], cur[j] = j, i
            assert c(mul(g, cur)) == before + 1
        assert tuple(cur) == x
    return len(tree)


def tests():
    rng = Random(2322)
    deleted = 0
    for p in range(2, 26):
        for _ in range(5):
            chords = []
            for k in range(p):
                i = rng.randrange(2 * k + 1)
                chords = [
                    tuple(v + 2 if v >= i else v for v in row) for row in chords
                ] + [(i, i + 1)]
            # Each chosen pair kills one private letter after the two common letters are pinned.
            special = [set(), set()]
            for row in rng.sample(chords, rng.randrange(1, p)):
                rng.choice(special).add(rng.choice(row))

            def rotation(singletons, n=2 * p):
                return from_cycles(
                    [tuple(i for i in range(n) if i not in singletons)]
                    + [(i,) for i in singletons]
                )

            a, b = map(rotation, special)
            x = from_cycles(chords)
            deleted += check(a, b, x, rng)
    print(f"Checked 120 matching restrictions, recovering {deleted} erased pairs")


if __name__ == "__main__":
    tests()
