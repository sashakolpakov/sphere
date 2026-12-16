"""Check the two peripheral polygons in the (2,2,2,3) coset model."""
from collections import Counter
from itertools import permutations
from math import factorial

from regina import engine as regina
from sympy import ZZ, Matrix
from sympy.matrices.normalforms import smith_normal_form
from verify_full_wreath_native_doubling import (
    compose,
    cycles,
    inverse,
    marginal_profiles,
)
from verify_triangle_cactus_transfer import flag_rotations


def flag_matchings(tri):
    rows, opposite = flag_rotations(tri)
    black = sorted(v for v, row in rows.items() if row[1] % 4 == 1)
    white = {v: i for i, v in enumerate(sorted(set(rows) - set(black)))}
    f = [tuple(white[opposite[4*v+k]//4] for v in black) for k in range(4)]
    return (compose(inverse(f[0]), f[2]), compose(inverse(f[0]), f[3]),
            compose(inverse(f[3]), f[1]))


def surface_group(r, m, v):
    size = len(m)
    rows = (r, m, v)
    tree = set()
    visited = {0}
    frontier = [0]
    for i in frontier:
        for colour, row in enumerate(rows):
            j = row[i]
            if j not in visited:
                visited.add(j)
                frontier.append(j)
                tree.add((colour, min(i, j)))
    assert len(visited) == size
    gen = {(k, i): index for index, (k, i) in enumerate(
        (k, i) for k, row in enumerate(rows) for i, j in enumerate(row)
        if i < j and (k, i) not in tree)}
    group = regina.GroupPresentation(len(gen))

    def attach(start, colours, length):
        current = start
        word = regina.GroupExpression()
        for step in range(length):
            colour = colours[step % len(colours)]
            nxt = rows[colour][current]
            edge = (colour, min(current, nxt))
            if edge in gen:
                word.addTermLast(gen[edge], 1 if current < nxt else -1)
            current = nxt
        assert current == start
        group.addRelation(word)

    for face in cycles(compose(r, compose(m, v))):
        assert len(face) == 3
        attach(face[0], [2, 1, 0], 9)
    assert group.abelianisation().rank() == 2 + size // 6
    for k in (0, 2):
        seen = set()
        for i in range(size):
            if i in seen:
                continue
            run = []
            j = i
            while j not in seen:
                seen.add(j)
                run.append(j)
                j = rows[k if len(run) % 2 else 1][j]
            assert j == i
            attach(i, [k, 1], len(run))
    group.simplify()
    return group


def intersection_matrix(r, m, v):
    def polygon_signs(second):
        signs = {}
        for start in range(len(m)):
            if start in signs:
                continue
            i = start
            while i not in signs:
                j = m[i]
                signs[i], signs[j] = (start, 1), (start, -1)
                i = second[j]
        return signs

    red, blue = polygon_signs(r), polygon_signs(v)
    row_names = sorted({x for x, _ in red.values()})
    col_names = sorted({x for x, _ in blue.values()})
    matrix = Matrix.zeros(len(row_names), len(col_names))
    for i, j in enumerate(m):
        if i < j:
            a, epsilon = red[i]
            b, delta = blue[i]
            matrix[row_names.index(a), col_names.index(b)] += epsilon*delta
    return matrix


def check_surface(tri):
    r, m, v = flag_matchings(tri)
    size = len(r)
    identity = tuple(range(size))
    assert all(compose(g, g) == identity and all(i != j for i, j in enumerate(g))
               for g in (r, m, v))
    groups = list(marginal_profiles((identity, m, r, compose(m, v))))
    assert all(chi == 2 for triple in groups[:2] for _, chi in triple)
    group = surface_group(r, m, v)
    assert group.abelianisation() == tri.homology()
    matrix = intersection_matrix(r, m, v)
    genus = 1 + size // 12
    assert (matrix.rank() == genus) == (group.abelianisation().rank() == 0)
    if matrix.rank() == genus:
        diagonal = smith_normal_form(matrix, domain=ZZ).diagonal()
        order = group.abelianisation()
        assert [abs(entry) for entry in diagonal if abs(entry) > 1] == [
            int(str(order.invariantFactor(i))) for i in range(order.countInvariantFactors())
        ]
    if tri.isSphere():
        assert group.countGenerators() == 0
    elif tri.homology().isTrivial():
        assert len(group.enumerateCovers(5)) == len(tri.group().enumerateCovers(5)) > 0
    print(size, 'sheets, reduced group H1', group.abelianisation())


def check_counts(degree):
    perms = tuple(permutations(range(degree)))
    inv = {x: inverse(x) for x in perms}
    counts = Counter(compose(compose(a, b), compose(inv[a], inv[b]))
                     for a in perms if len(list(cycles(a))) == 1 for b in perms)
    labelled = sum(k*k for k in counts.values())
    assert sum(counts.values()) == factorial(degree) * factorial(degree-1)
    assert labelled * degree**2 >= factorial(degree)**3
    print(degree, 'cover sheets, equal-commutator actions', labelled)


if __name__ == '__main__':
    for example in (regina.Example3.threeSphere(), regina.Example3.lens(5, 2),
                    regina.Example3.poincare()):
        check_surface(example)
    for degree in range(1, 6):
        check_counts(degree)
