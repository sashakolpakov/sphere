"""Check component gauges and the local pin in the paired-triple permutations."""

from itertools import permutations
from itertools import product as assignments

from verify_mixed_cubic_substitution import diagram
from verify_three_phase_planar_interpolations import (
    cycles,
    inverse,
    orbits,
    perm,
    product,
)


def brick(turns):
    return (
        perm(6, (0, 1, 2), (3, 4, 5)),
        perm(6, (0, 4), (1, 3), (2, 5)),
        perm(6, *turns),
        {0, 1, 5},
    )


PIN = brick(((2, 0), (3, 5), (4, 1)))
PARALLEL = brick(((0, 4), (1, 3), (2, 5)))
LOOPS = brick(((2, 0), (4, 5), (3, 1)))


def splice(left, right, a, next_a):
    assert a in left[3] and next_a in right[3]
    size = len(left[0])
    rows = [x + tuple(size + i for i in y) for x, y in zip(left[:3], right[:3])]
    anchor = list(rows[2])
    c = next_a + size
    b, d = anchor[a], anchor[c]
    anchor[a], anchor[b], anchor[c], anchor[d] = d, c, b, a
    return rows[0], rows[1], tuple(anchor), left[3] | {i + size for i in right[3]}


def presentations(frame):
    w, j, turn, marked = frame
    n = len(w)
    g = n // 6
    triples = cycles(w)
    assert len(orbits([w, turn])) == 1
    assert len(triples) - n // 2 + len(cycles(product(w, turn))) == 2
    q = product(j, turn)
    words = [orbit for orbit in cycles(q) if orbit[0] in marked]
    name = {x: i for i, orbit in enumerate(words, 1) for x in orbit}
    assert set(name) == marked
    generator = {}
    triangle = []
    for face in triples:
        if len(marked.intersection(face)) != 2:
            continue
        (i,) = [x for x in face if x in marked and w[x] in marked]
        last = w[w[i]]
        triangle.append([name[i], name[w[i]], -name[j[last]]])
        for x in face:
            generator[x], generator[j[x]] = len(triangle), -len(triangle)
    first = [[generator[i] for i in orbit] for orbit in words]
    assert len(triangle) == g and len(generator) == n

    t, r = product(j, w), product(inverse(w), turn)
    components = orbits([t, r])
    tr = cycles(product(t, r))
    for block in components:
        assert (
            sum(c[0] in block for p in (t, r) for c in cycles(p))
            + sum(c[0] in block for c in tr)
            == len(block) + 2
        )
    assert len(components) - 1 == len(words) - g
    where = {x: i for i, block in enumerate(components) for x in block}
    tree = []
    connected = list(range(len(components)))
    for orbit in words:
        i = orbit[0]
        u, v = where[i], where[turn[i]]
        assert all((where[z], where[turn[z]]) == (u, v) for z in orbit)
        if connected[u] != connected[v]:
            old, new = connected[v], connected[u]
            connected = [new if part == old else part for part in connected]
            tree.append(i)
    assert len(tree) == len(components) - 1
    return triangle, first, words, tree


def hom_count(rank, rows):
    group = list(permutations(range(3)))
    identity = group[0]
    total = 0
    for values in assignments(group, repeat=rank):
        signed = {i: x for i, x in enumerate(values, 1)}
        signed.update({-i: inverse(x) for i, x in enumerate(values, 1)})
        total += all(product(*(signed[i] for i in row)) == identity for row in rows)
    return total


def check(frame, expected):
    triangle, first, words, tree = presentations(frame)
    size = len(words)
    assert hom_count(len(triangle), first) == expected
    assert hom_count(size, triangle) == 6 ** len(tree) * expected
    for step, branch in enumerate(tree, 1):
        prior = {frozenset(orbit) for orbit in words}
        old_size = len(frame[0])
        frame = splice(frame, PIN, branch, 0)
        triangle, first, words, remainder = presentations(frame)
        assert {frozenset(x for x in orbit if x < old_size) for orbit in words} == prior
        assert len(words) == size and len(remainder) == len(tree) - step
        assert hom_count(size, triangle) == 6 ** len(remainder) * expected
    assert hom_count(size, triangle) == expected


def main():
    # The transversal edge of LOOPS is a bridge. All its three old turns are legal.
    for a in LOOPS[3]:
        w, j, turns, _ = splice(LOOPS, PIN, a, 0)
        assert len(orbits([w, turns])) == 1
        assert len(cycles(product(w, turns))) == 4
        assert len(cycles(product(j, turns))) == 4
    check(PIN, 1)
    check(LOOPS, 1)
    check(PARALLEL, 1)
    # x^2=y, y^2=x gives C3. Adding the parallel pair gives its free product with Z.
    w, j, turn, active, _, _, _ = diagram(
        [[1, 1, -2], [-1, 2, 2]], [(0, 1, 3), (2, 4, 5)]
    )
    lens = w, j, turn, {i for word in active for i in word}
    check(splice(lens, PARALLEL, 0, 0), 3)
    print(
        "Verified bridge and nonbridge splices, surplus two, and noncommutative assignments for C3 * Z before and after pinning."
    )


if __name__ == "__main__":
    main()
