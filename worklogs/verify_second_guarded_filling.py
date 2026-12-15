"""Check a two-stage guarded sphere filling in its prefix-word and native presentations."""

from collections import defaultdict
from itertools import combinations

from regina import engine as regina
from verify_fixed_boundary_guarded_fillings import filling_data
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def truncate_template(cuts):
    """Pulling triangulation of a tetrahedron truncated at the indicated corners."""
    original = range(4)
    vertices = [(i, j) for i in original for j in original
                if (i in cuts and i != j) or (i not in cuts and i == j)]
    facets = {i: frozenset(v for v in vertices if i not in v) for i in original}
    facets.update({4+i: frozenset(v for v in vertices if v[0] == i) for i in cuts})
    poly_root = min(vertices)
    cells = []
    for face, contents in facets.items():
        if poly_root in contents:
            continue
        root = min(contents)
        for u, v in combinations(sorted(contents-{root}), 2):
            if any({u, v} <= outside for label, outside in facets.items() if label != face):
                cells.append(tuple(sorted((poly_root, root, u, v))))
    faces = defaultdict(list)
    for i, cell in enumerate(cells):
        for j in original:
            faces[frozenset(cell[:j]+cell[j+1:])].append((i, j))
    internal = []
    boundary = defaultdict(dict)
    for signature, incidents in faces.items():
        if len(incidents) == 2:
            internal.append(incidents)
        else:
            label, = (f for f, contents in facets.items() if signature <= contents)
            boundary[label][signature], = incidents
    return cells, internal, boundary


def native_union(rows, first, second):
    n = len(first)
    configs = (({2}, (rows[0], rows[1], tuple(range(n)), rows[2])),
               ({2, 3}, (rows[0], rows[1], first, rows[2])),
               ({3}, (rows[0], rows[1], first, second)))
    tri = regina.Triangulation3()
    pieces = []
    for cuts, sides in configs:
        cells, internal, boundary = truncate_template(cuts)
        tets = tri.newTetrahedra(len(cells)*2*n)
        pieces.append((cells, boundary, tets))

        def join(left, i, f, right, j, h):
            matching = [h if x == f else cells[j].index(v) for x, v in enumerate(cells[i])]
            tets[len(cells)*left+i].join(f, tets[len(cells)*right+j], regina.Perm4(*matching))

        for x in range(2*n):
            for (i, f), (j, h) in internal:
                join(x, i, f, x, j, h)
        for side, row in enumerate(sides):
            for i, f in boundary[side].values():
                for x, y in enumerate(row):
                    join(x, i, f, n+y, i, f)
    for p, label in enumerate((6, 7)):
        left, lb, lt = pieces[p]
        right, rb, rt = pieces[p+1]
        assert lb[label].keys() == rb[label].keys()
        for face, (i, f) in lb[label].items():
            j, h = rb[label][face]
            matching = [h if x == f else right[j].index(v) for x, v in enumerate(left[i])]
            for x in range(2*n):
                lt[len(left)*x+i].join(f, rt[len(right)*x+j], regina.Perm4(*matching))
    return tri


def multiply(left, right):
    word = list(left)
    for x in right:
        if word and word[-1] == -x:
            word.pop()
        else:
            word.append(x)
    return word


def invert(word):
    return [-v for v in reversed(word)]


def presentation(pi, chosen, pivot=1):
    g = len(pi)
    rows, labels, first = filling_data(pi)
    p = len(first)//2
    word1 = labels[1]
    word2 = (0,)*p + word1[p:]
    long_step = compose(rows[pivot], inverse(first))
    zero_step = compose(rows[1-pivot], inverse(first))
    pivot_letters = labels[pivot]
    other_letters = labels[1-pivot]
    phase = tuple(chosen(long_step, word1, word2))
    assert sorted(phase) == list(range(2*p))
    assert len(cycles(phase)) + len(cycles(compose(long_step, inverse(phase)))) == 2*p + len(cycles(long_step))
    chord = tuple(g+j for j in pi) + inverse(pi)
    face = tuple(chord[(i-1) % (2*g)] for i in range(2*g))
    group = regina.GroupPresentation(g)

    def add(word):
        expr = regina.GroupExpression()
        for v in word:
            expr.addTermLast(abs(v)-1, 1 if v > 0 else -1)
        group.addRelation(expr)

    back = inverse(pi)
    for orbit in cycles(face):
        if 0 not in orbit:
            add([-x-1 if x < g else back[x-g]+1 for x in orbit])
    potentials = {}
    for orbit in cycles(long_step):
        prefix = []
        for i in orbit:
            potentials[i] = prefix
            j = long_step[i]
            prefix = multiply(prefix, [v for v in (-word2[i], pivot_letters[j]) if v])
    for orbit in cycles(compose(inverse(phase), zero_step)):
        word = []
        for i in orbit:
            word = multiply(word, potentials[i])
            word = multiply(word, [-word2[i]] if word2[i] else [])
            j = zero_step[i]
            word = multiply(word, [other_letters[j]] if other_letters[j] else [])
            word = multiply(word, invert(potentials[j]))
        add(word)
    group.simplify()
    return group, rows, first, compose(phase, first)


def rainbow(rotation, retain_zero):
    def choose(step, word1, _):
        face = max(cycles(step), key=len)
        start = face.index(min(face))
        face = face[start:] + face[:start]
        if retain_zero:
            face = [i for i in face if not word1[i]]
        result = list(range(len(step)))
        for i, v in enumerate(face):
            result[v] = face[(rotation-i) % len(face)]
        return result
    return choose


if __name__ == "__main__":
    import argparse
    cmd = argparse.ArgumentParser(description=__doc__)
    cmd.add_argument("--native", action="store_true")
    args = cmd.parse_args()
    for pi, shift, only_zero in (((0, 1), 6, False),
                                 ((0, 1, 2, 3), 14, False),
                                 ((0, 2, 3, 1), 26, False),
                                 ((4, 1, 2, 7, 0, 5, 6, 3), 47, True)):
        group, rows, first, second = presentation(pi, rainbow(shift, only_zero))
        assert group.countGenerators() == 0
        if args.native:
            tri = native_union(rows, first, second)
            assert tri.isValid() and tri.isClosed()
            tri.simplifyToLocalMinimum()
            tri.simplify()
            assert tri.homology().isTrivial()
            assert tri.isSphere()
        print("two-stage sphere", pi, flush=True)
