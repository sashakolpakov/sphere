"""Check the coloured-path substitution and both chart tests for tree pins."""

from collections import defaultdict

from regina import engine as regina
from verify_flag_origami_realization import flag_matchings
from verify_positive_tree_branch_extension import cycles, inverse, product


def transports(rows):
    m = len(rows[0])
    rotation = defaultdict(list)
    darts = []

    def path(x, y, length):
        interior = [("inside", len(darts), t) for t in range(1, length)]
        vertices = [x, *interior, y]
        for a, b in zip(vertices, vertices[1:]):
            rotation[a].append(len(darts))
            rotation[b].append(len(darts) + 1)
            darts.extend((a, b))

    for colour, row in enumerate(rows):
        left = 0 if colour < 2 else 2
        for i, j in enumerate(row):
            path((left, i), (left + 1, j), 3)
    for i in range(m):
        path((0, i), (2, i), 1)
        path((1, i), (3, i), 2)

    b = tuple(i ^ 1 for i in range(len(darts)))
    c = list(b)
    for vertex, arms in rotation.items():
        if vertex[0] in (1, 3):
            arms = arms[::-1]
        for i, j in zip(arms, arms[1:] + arms[:1]):
            c[i] = j
    return b, tuple(c)


def orbit_labels(*generators):
    n = len(generators[0])
    labels = [-1] * n
    count = 0
    for i in range(n):
        if labels[i] != -1:
            continue
        todo = [i]
        labels[i] = count
        for v in todo:
            for p in generators:
                w = p[v]
                if labels[w] == -1:
                    labels[w] = count
                    todo.append(w)
        count += 1
    return labels, count


def pins(b, c):
    d = product(c, b)
    y, z = product(d, inverse(c)), product(inverse(b), d)
    n = len(b)
    labels, o = orbit_labels(y, z)
    assert sum(len(cycles(s)) for s in (y, z, product(inverse(y), z))) == n + 2 * o
    parent = list(range(o))

    def root(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    selected = []
    for i in range(n):
        a, v = root(labels[i]), root(labels[c[i]])
        if a != v:
            selected.append(i)
            parent[a] = v
    assert len(selected) == o - 1
    fixed = tuple(range(n, n + len(selected)))
    r = list(range(n + len(selected)))
    for i, j in zip(selected, fixed):
        r[i], r[j] = j, i
    cc = c + fixed
    yy = product(y + fixed, product(cc, product(r, inverse(cc))))
    zz = product(z + fixed, r)
    assert orbit_labels(yy, zz)[1] == 1
    assert sum(len(cycles(s)) for s in (yy, zz, product(inverse(yy), zz))) == len(r) + 2
    return d, z, selected


def check(rows, expected):
    b, c = transports(rows)
    d, z, selected = pins(b, c)
    group = regina.GroupPresentation(len(b))
    for i in range(len(b)):
        word = regina.GroupExpression()
        for j, e in ((i, 1), (d[i], 1), (z[i], -1)):
            word.addTermLast(j, e)
        group.addRelation(word)
    for i in selected:
        word = regina.GroupExpression()
        word.addTermLast(i, 1)
        group.addRelation(word)
    group.simplify()
    assert group.abelianisation() == expected
    return len(selected), group


if __name__ == "__main__":
    n, g = check(((0,),) * 4, regina.AbelianGroup())
    assert n == 4 and g.countGenerators() == 0
    for m in (regina.Example3.threeSphere(), regina.Example3.lens(5, 2),
              regina.Example3.sphereBundle(), regina.Example3.threeTorus()):
        rows = flag_matchings(m)
        n, g = check((tuple(range(len(rows[0]))), *rows), m.homology())
        if m.isSphere():
            assert g.countGenerators() == 0
        print(m.isoSig(), len(rows[0]) * 30, n, g.abelianisation())
