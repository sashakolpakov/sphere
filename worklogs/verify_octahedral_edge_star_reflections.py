"""Native checks for the four-chamber octahedral reflection fold.

No census is used.  The sphere fixture is the flag subdivision of the boundary
of a 4-simplex, followed by the listed, individually checked proper 1-dipoles.
Regina is optional; the complete coloured link checks always run.
"""

from collections import Counter
from itertools import combinations, permutations
import sys


CONTRACTIONS = [
    (72, 3), (80, 1), (54, 3), (112, 1), (10, 0), (32, 1),
    (85, 2), (79, 2), (31, 2), (96, 1), (98, 2), (21, 2),
    (35, 1), (76, 3), (43, 0), (4, 1), (63, 0), (106, 3),
    (41, 0), (46, 2), (64, 1), (111, 2), (97, 2), (8, 1),
    (16, 1), (33, 2),
]


def components(rows, colours):
    labels, groups = {}, []
    for start in rows:
        if start in labels:
            continue
        labels[start] = len(groups)
        todo, group = [start], []
        while todo:
            a = todo.pop()
            group.append(a)
            for colour in colours:
                b = rows[a][colour]
                if b not in labels:
                    labels[b] = labels[start]
                    todo.append(b)
        groups.append(group)
    return labels, groups


def boundary_simplex_flags():
    flags = list(permutations(range(5)))
    index = {p: i for i, p in enumerate(flags)}
    rows = {}
    for a, p in enumerate(flags):
        rows[a] = []
        for colour in range(4):
            q = list(p)
            q[colour], q[colour + 1] = q[colour + 1], q[colour]
            rows[a].append(index[tuple(q)])
    return rows


def cancel(rows, a, colours):
    b = rows[a][colours[0]]
    assert all(rows[a][c] == b for c in colours)
    result = {v: row[:] for v, row in rows.items() if v not in (a, b)}
    for c in range(4):
        if c in colours:
            continue
        x, y = rows[a][c], rows[b][c]
        assert x in result and y in result
        result[x][c], result[y][c] = y, x
    return result


def sphere_fixture():
    rows = boundary_simplex_flags()
    for a, c in CONTRACTIONS:
        labels, _ = components(rows, [d for d in range(4) if d != c])
        assert labels[a] != labels[rows[a][c]]
        rows = cancel(rows, a, [c])
    assert len(rows) == 68
    assert all(len(components(rows, [d for d in range(4) if d != c])[1]) == 1
               for c in range(4))
    return rows


def primitive_sphere_fixture():
    from verify_cyclic_seed_integral_cut_certificate import seed_constants
    base, voltages = seed_constants()
    degree, n = 2, 2 * len(base[0])
    matchings = [[degree * base[c][i] + (s + voltages[c][i]) % degree
                  for i in range(len(base[0])) for s in range(degree)]
                 for c in range(4)]
    rows = {i: [n + matchings[c][i] for c in range(4)] for i in range(n)}
    for i in range(n):
        rows[n + i] = [matchings[c].index(i) for c in range(4)]
    assert len(rows) == 40 and all(len(set(row)) == 4 for row in rows.values())
    assert link_eulers(rows) == ((2,),) * 4
    return rows


def link_eulers(rows):
    answer = []
    for omitted in range(4):
        colours = [c for c in range(4) if c != omitted]
        labels, groups = components(rows, colours)
        counts = [0] * len(groups)
        for pair in combinations(colours, 2):
            for cycle in components(rows, pair)[1]:
                counts[labels[cycle[0]]] += 1
        answer.append(tuple(counts[i] - len(group) // 2
                            for i, group in enumerate(groups)))
    return tuple(answer)


def bipartition(rows):
    labels = {next(iter(rows)): 0}
    todo = list(labels)
    while todo:
        a = todo.pop()
        for b in rows[a]:
            if b not in labels:
                labels[b] = 1 - labels[a]
                todo.append(b)
            assert labels[b] != labels[a]
    assert len(labels) == len(rows)
    return labels


def reflected_fold(rows, c, d, square, h):
    """Pair boundary faces along the square's h-matching, h in {c,d}."""
    assert h in (c, d)
    outside_colours = [k for k in range(4) if k not in (c, d)]
    assert all(rows[x][k] not in square for x in square for k in outside_colours)
    result = {x: row[:] for x, row in rows.items() if x not in square}
    for x in square:
        y = rows[x][h]
        if x > y:
            continue
        for k in outside_colours:
            a, b = rows[x][k], rows[y][k]
            result[a][k], result[b][k] = b, a
    return result


def check_factorization(rows, c, d, square, h):
    j = d if h == c else c
    outside = [k for k in range(4) if k not in (c, d)]
    parity = bipartition(rows)
    x, y = [v for v in square if parity[v] == 0]
    switched = {v: row[:] for v, row in rows.items()}
    a, b = rows[x][j], rows[y][j]
    switched[x][j], switched[b][j] = b, x
    switched[y][j], switched[a][j] = a, y
    r = sum(components(rows, [j, k])[0][x] ==
            components(rows, [j, k])[0][y] for k in outside)
    labels, old_cycles = components(rows, outside)
    # This literal two-edge multigraph is a forest precisely when both
    # cancellations below are proper, in either order.
    parent = list(range(len(old_cycles)))
    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v
    forest = True
    for v in (x, y):
        p, q = find(labels[v]), find(labels[rows[v][h]])
        if p == q:
            forest = False
        else:
            parent[p] = q
    proper = []
    reduced = switched
    for v in (x, y):
        labels, _ = components(reduced, outside)
        proper.append(labels[v] != labels[reduced[v][h]])
        reduced = cancel(reduced, v, [c, d])
    assert forest == all(proper)
    assert reduced == reflected_fold(rows, c, d, square, h)
    delta = len(components(reduced, outside)[1]) - len(old_cycles)
    old_links, new_links = link_eulers(rows), link_eulers(reduced)
    assert sum(new_links[h]) == sum(old_links[h]) + 2 * r + delta
    if forest:
        assert delta == -2
    return r, forest, new_links, reduced


def regina_triangulation(rows, regina):
    triangulation = regina.Triangulation3()
    cells = {v: triangulation.newTetrahedron() for v in rows}
    for a, row in rows.items():
        for c, b in enumerate(row):
            if a < b:
                cells[a].join(c, cells[b], regina.Perm4())
    return triangulation


def main():
    rows = sphere_fixture()
    assert link_eulers(rows) == ((2,),) * 4
    tally = Counter()
    for c, d in combinations(range(4), 2):
        for square in components(rows, [c, d])[1]:
            if len(square) != 4:
                continue
            if any(rows[x][k] in square for x in square for k in range(4)
                   if k not in (c, d)):
                continue
            for h in (c, d):
                r, forest, links, _ = check_factorization(rows, c, d, square, h)
                tally[(r, forest, tuple(sorted(sum(links, ())))) ] += 1
    assert sum(tally.values()) == 32
    bad_square = [0, 2, 26, 24]
    bad_outputs = []
    for h in (0, 2):
        r, forest, links, output = check_factorization(rows, 0, 2, bad_square, h)
        assert r == 0 and forest
        assert links[h] == (0,)
        assert all(links[k] == (2,) for k in range(4) if k != h)
        bad_outputs.append(output)
    r, forest, links, good = check_factorization(rows, 0, 2, [93, 95, 119, 117], 2)
    assert r == 1 and forest
    assert links == ((2,), (2,), (2,), (2, 2))
    print('contracted source: 68 tetrahedra; locally induced reflections:', sum(tally.values()))
    print('rho/shared-count, forest, link Euler multiset:', dict(tally))
    print('both reflections at [0,2,26,24] have one torus link')
    print('certified reflection at [93,95,119,117] has five sphere links')
    primitive = primitive_sphere_fixture()
    primitive_bad = []
    for h in (0, 1):
        r, forest, links, output = check_factorization(
            primitive, 0, 1, [2, 36, 16, 22], h)
        assert r == 0 and forest and links[h] == (0,)
        assert all(links[k] == (2,) for k in range(4) if k != h)
        primitive_bad.append(output)
    r, forest, links, primitive_good = check_factorization(
        primitive, 0, 1, [10, 39, 19, 30], 0)
    assert r == 1 and forest and links == ((2,), (2,), (2, 2), (2,))
    primitive_tally = Counter()
    for c, d in combinations(range(4), 2):
        for square in components(primitive, [c, d])[1]:
            if len(square) != 4:
                continue
            for h in (c, d):
                r, forest, _, _ = check_factorization(primitive, c, d, square, h)
                primitive_tally[(r, forest)] += 1
    assert primitive_tally == {(0, True): 53, (1, True): 5, (0, False): 2}
    print('primitive 40-tetrahedron sphere reflections:', dict(primitive_tally))
    print('primitive square [2,36,16,22]: BOTH reflections have one torus link')
    try:
        sys.path.insert(0, '/tmp/tetra-regina-runtime')
        import regina.engine as regina
    except ImportError:
        print('Regina unavailable; complete coloured surface-link checks passed')
        return
    source = regina_triangulation(rows, regina)
    assert source.isValid() and source.isClosed() and source.isSphere()
    for output in bad_outputs:
        result = regina_triangulation(output, regina)
        assert result.isValid() and result.isIdeal() and not result.isSphere()
    result = regina_triangulation(good, regina)
    assert result.isValid() and result.isClosed() and result.isSphere()
    source = regina_triangulation(primitive, regina)
    assert source.isValid() and source.isClosed() and source.isSphere()
    for output in primitive_bad:
        result = regina_triangulation(output, regina)
        assert result.isValid() and result.isIdeal() and not result.isSphere()
    result = regina_triangulation(primitive_good, regina)
    assert result.isValid() and result.isClosed() and result.isSphere()
    print('Regina: source and certified fold are S^3; both bad folds are ideal and nonspherical')


if __name__ == '__main__':
    main()
