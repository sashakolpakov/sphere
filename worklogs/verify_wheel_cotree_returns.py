"""Compare every tested wheel cotree with its original group and determinant."""

from itertools import combinations, permutations, product
from math import prod
from random import Random

from regina import engine as regina

from verify_complementary_positive_systems import below
from verify_fixed_paired_prefix_transfer import native_positive
from verify_four_phase_quartet_transfer import quartet
from verify_paired_polygon_hulls import determinant
from verify_planar_edge_fold_gate_criterion import classes
from verify_tree_shore_positive_cycles import compose, cycles, inverse
from verify_wheel_peripheral_quotient import wheel_group


def chart_orbits(rows):
    base = inverse(rows[0])
    blocks = [block for row in rows[1:] for block in cycles(compose(base, row))]
    return classes(blocks, len(base))


def planar(rows):
    m = len(rows[0])
    faces = sum(len(cycles(compose(inverse(a), b)))
                for a, b in zip(rows, rows[1:] + rows[:1]))
    return (2 - len(rows)) * m + faces == 2 * len(set(chart_orbits(rows)))


def retained_rows(clock, a, d, c):
    """Orient centre edges black-to-white, alternating them with D backwards."""
    known = chart_orbits([clock, a, c])
    rim = chart_orbits([clock, a, d, c])
    roots = {min(known[i] for i in range(len(rim)) if rim[i] == part)
             for part in set(rim)}
    names = {v: i+1 for i, v in enumerate(sorted(set(known) - roots))}
    back = inverse(clock)
    words = []
    ends = []
    left = chart_orbits([tuple(range(len(a))), a, d])
    right = chart_orbits([tuple(range(len(a))), c, d])
    for block in cycles(inverse(d)):
        word = []
        for i in block:
            if known[i] in names:
                word.append(-names[known[i]])
            if known[back[i]] in names:
                word.append(names[known[back[i]]])
        words.append(word)
        ends.append((left[block[0]], right[block[0]] + len(a)))
    return len(names), words, ends


def cotrees(ends, n):
    partition = classes(ends, 2*n)
    forest_size = 2*n - len(set(partition))
    for chosen in combinations(range(len(ends)), forest_size):
        mask = set(chosen)
        forest = classes([ends[i] for i in chosen], 2*n)
        if len(set(forest)) == len(set(partition)):
            yield [i for i in range(len(ends)) if i not in mask]


def presentation(rank, words):
    group = regina.GroupPresentation(rank)
    for word in words:
        row = regina.GroupExpression()
        for letter in word:
            row.addTermLast(abs(letter)-1, 1 if letter > 0 else -1)
        group.addRelation(row)
    group.simplify()
    return group


def check_partial_returns(rank, words, ends, n):
    tested = 0
    for size in range(len(words) + 1):
        for chosen in combinations(range(len(words)), size):
            keep = set(chosen)
            remaining = [edge for i, edge in enumerate(ends) if i not in keep]
            expected = len(remaining) - 2*n + len(set(classes(remaining, 2*n)))
            ab = presentation(rank, [words[i] for i in chosen]).abelianisation()
            assert ab.countInvariantFactors() == 0 and ab.rank() == expected
            tested += 1
    return tested


def cyclic_length(word):
    reduced = []
    for x in word:
        if reduced and reduced[-1] == -x:
            reduced.pop()
        else:
            reduced.append(x)
    left, right = 0, len(reduced)
    while right - left > 1 and reduced[left] == -reduced[right - 1]:
        left += 1
        right -= 1
    return right - left


def check(clock, a, d, c):
    n = len(clock)
    one = tuple(range(n))
    if not all(planar(rows) for rows in ([one, a, d], [one, c, d],
                                         [clock, a, d, c])):
        return 0, 0, 0, 0, 0
    rank, words, ends = retained_rows(clock, a, d, c)
    group = wheel_group(clock, a, inverse(d), c)
    ab = group.abelianisation()
    r, t, q = quartet(inverse(clock), a, inverse(d), c)
    sphere = native_positive(r, t, q).isSphere()
    assert presentation(rank, words).abelianisation() == ab
    old = len(set(chart_orbits([one, a, c])))
    enlarged = len(set(chart_orbits([one, a, c, d])))
    partial = check_partial_returns(rank, words, ends, n) if sphere else 0
    tested = squares = torsion = short = 0
    for complement in cotrees(ends, n):
        selected = [words[i] for i in complement]
        assert len(selected) == rank - old + enlarged
        smaller = presentation(rank, selected)
        assert smaller.abelianisation() == ab
        assert (smaller.countGenerators() == 0) == sphere
        tested += 1
        if len(selected) == rank:
            matrix = [[w.count(i)-w.count(-i) for i in range(1, rank+1)] for w in selected]
            det = abs(determinant(matrix)) if rank else 1
            order = prod(int(str(ab.invariantFactor(i)))
                         for i in range(ab.countInvariantFactors()))
            assert det == (0 if ab.rank() else order)
            assert not sphere or det == 1
            squares += bool(rank)
            torsion += det > 1
            if rank and all(cyclic_length(word) <= 2 for word in selected):
                assert sphere == (det == 1)
                short += 1
    return tested, squares, torsion, partial, short


def verify():
    rng = Random(2301)
    forests = balanced = nonunits = wheels = partials = short = 0
    for n in range(1, 8):
        clock = tuple((i + 1) % n for i in range(n))
        named = list(permutations(range(n)))
        prefixes = [row for row in named if below(clock, row)]
        if n <= 4:
            cases = product(prefixes, named, prefixes)
        else:
            cases = ((rng.choice(prefixes), rng.choice(named), rng.choice(prefixes))
                     for _ in range(350))
        for a, d, c in cases:
            count, square, nonunit, partial, brief = check(clock, a, d, c)
            wheels += bool(count)
            forests += count
            balanced += square
            nonunits += nonunit
            partials += partial
            short += brief
    assert balanced > 0 and nonunits > 0 and partials > 0 and short > 0
    print(f"{wheels} planar wheels, {forests} spanning forests, "
          f"{balanced} positive-size square matrices, {nonunits} torsion determinants, "
          f"{partials} partial fillings, {short} short-word matrices.")


if __name__ == "__main__":
    verify()
