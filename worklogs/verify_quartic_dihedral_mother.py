"""Check the quartic coset construction and its two return families on rank-flag inputs."""
from collections import Counter

from verify_fixed_reflection_wreath_sphere_reduction import WALK, comparison, long_clock
from verify_flag_origami_realization import flag_matchings, regina
from verify_prime_symmetric_path_padding import remove
from verify_two_colour_tree_fibre_clock import circuit_visits, make_patches, recover, splice
from verify_two_rail_involution_path import after, cycles, inverse, product
from verify_universal_involutive_comparison import first_betti_mod_two


def lengths(permutation):
    return Counter(map(len, cycles(permutation)))


def quotient_betti(a, b, c):
    # Read the cycles in the full edge space without choosing a spanning tree.
    pivots = {}
    for involution in (b, c):
        for orbit in cycles(product(inverse(a), involution)):
            row = 0
            for site in orbit:
                row ^= (1 << site) ^ (1 << involution[site])
            while row:
                index = row.bit_length()
                if index not in pivots:
                    pivots[index] = row
                    break
                row ^= pivots[index]
    hexagons = lengths(product(b, c))[3] // 2
    rank = len(a) // 4 + 2 * hexagons + 1
    return rank, rank - len(pivots)


def shortcut(row, kept):
    names = {i: j for j, i in enumerate(kept)}
    result = []
    for site in kept:
        target = row[site]
        while target not in names:
            target = row[target]
        result.append(names[target])
    return tuple(result)


def integral_presentation(a, b, c):
    # Collapse a spanning tree of the bipartite graph of the two finite factors.
    offset = len(a)
    parent = list(range(2 * offset))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def join(i, j):
        i, j = root(i), root(j)
        if i == j:
            return False
        parent[j] = i
        return True

    for i in range(offset):
        join(i, a[i])
        join(offset + i, offset + b[i])
        join(offset + i, offset + c[i])
    letters = {}
    for i in range(offset):
        if not join(i, offset + i):
            letters[i] = len(letters)
    assert len({root(i) for i in range(2 * offset)}) == 1
    group = regina.GroupPresentation(len(letters))
    for move in (b, c):
        for orbit in cycles(product(inverse(a), move)):
            word = regina.GroupExpression()
            for i in orbit:
                if i in letters:
                    word.addTermLast(letters[i], 1)
                if move[i] in letters:
                    word.addTermLast(letters[move[i]], -1)
            group.addRelation(word)
    group.simplify()
    return group


def check(tri):
    n = tri.size()
    degree = max(edge.degree() for edge in tri.edges())
    size = 12 * n
    ident = tuple(range(size))
    f1, f2, f3 = flag_matchings(tri)
    table = tuple(product(inverse(f1), row) for row in (f1, f2, ident, f3))
    assert lengths(table[1]) == {3: 4*n}
    assert lengths(comparison(table)) == {2: 6*n}
    patches = make_patches(table, WALK)
    assert patches is not None
    patches = {chamber: (0, 0, 1, 1) for chamber in patches}
    j = len(patches)
    assert j == len(cycles(long_clock(table))) - 1 and j % 2
    expanded = splice(table, patches)
    assert recover(expanded, size, patches) == table
    assert circuit_visits(expanded, WALK)[0] == 1
    repaired = tuple(product(inverse(expanded[0]), row) for row in expanded)
    assert lengths(repaired[1]) == {3: 4*n, 1: j}
    assert lengths(comparison(repaired)) == {2: 6*n, 1: j}

    k = 18*n - 1
    common = k - 6*n - j
    assert common >= 0 and common % 2 == 0
    middle = repaired
    for target in range(common // 2):
        for _ in range(2):
            middle = splice(middle, {(1, target): (0, 0, 1, 1)})
    old_size, middle_size = len(repaired[0]), len(middle[0])
    assert tuple(shortcut(row, range(old_size)) for row in middle) == repaired
    assert len(cycles(long_clock(middle))) == 1
    assert len(cycles(comparison(middle))) == k

    # Subdivide disjoint outgoing arrows simultaneously.
    fixed = [i for i, image in enumerate(comparison(middle)) if i == image]
    h = middle_size + len(fixed)
    changed = [list(row) + list(range(middle_size, h)) for row in middle]
    for fresh, tail in enumerate(fixed, middle_size):
        changed[2][fresh], changed[2][tail] = changed[2][tail], fresh
    padded = tuple(map(tuple, changed))
    assert remove(padded, 2, set(range(middle_size, h))) == middle
    assert h == 2*k and lengths(comparison(padded)) == {2: k}
    assert lengths(long_clock(padded)) == {h: 1}
    ident, order, first, second = padded
    flip = tuple(range(h, 2*h)) + ident
    vertical_order = order + tuple(h + j for j in inverse(order))
    vertical_rows = first + tuple(h + j for j in inverse(second))
    a, b, c = product(flip, vertical_rows), flip, product(flip, vertical_order)
    q = after(inverse(a), b, a)
    assert lengths(a) == {4: k}
    assert lengths(c) == lengths(q) == {2: 2*k}
    assert lengths(product(b, c)) == {3: 8*n, 1: 4*k - 24*n}
    assert product(c, q)[:h] == long_clock(padded)
    assert lengths(product(c, q)) == {h: 2}
    assert max(lengths(product(inverse(a), b))) <= 54
    assert max(lengths(product(inverse(a), c))) <= max(36, 9*degree)
    names = [0]
    for i in range(4*k - 1):
        names.append((q if i % 2 else c)[names[-1]])
    assert len(set(names)) == 4*k and q[names[-1]] == names[0]
    rank, betti = quotient_betti(a, b, c)
    assert rank == 26*n and betti == first_betti_mod_two(table)
    group = integral_presentation(a, b, c)
    assert group.abelianisation() == tri.homology()
    assert group.countGenerators() <= 1  # All five test inputs have cyclic fundamental group.
    return n, rank, str(group.abelianisation())


if __name__ == "__main__":
    samples = [regina.Example3.threeSphere(), regina.Example3.simplicialSphere(),
               regina.Example3.s2xs1(), regina.Example3.lens(2, 1),
               regina.Example3.lens(5, 2)]
    for tri in samples:
        n, rank, group = check(tri)
        print(f"{tri.isoSig()}  N={n}, free rank={rank}, quotient={group}")
