"""Recover the three perfect matchings and their exact based group on native flag tables."""

from collections import Counter

from verify_flag_origami_realization import flag_matchings, regina
from verify_wheel_registration_counts import compose, inverse


def get_matchings(tri):
    x, y, z = flag_matchings(tri)
    a = compose(inverse(x), compose(y, x))
    rows = (y, z, compose(a, compose(z, a)))
    sites = [0]
    indices = {0: 0}
    for i in sites:
        for row in rows:
            if row[i] not in indices:
                indices[row[i]] = len(sites)
                sites.append(row[i])
    assert len(sites) == 2*tri.size()
    sub = [tuple(indices[p[i]] for i in sites) for p in rows]
    assert all(p[i] != i and p[p[i]] == i for p in sub for i in range(len(sites)))
    return sub


def verify(tri):
    old = regina.Triangulation3(tri)
    tri.subdivide()
    rows = get_matchings(tri)
    size = len(rows[0])
    # The Bass-Serre graph for three free involutions is the undirected cubic graph.
    tree = set()
    seen = {0}
    queue = [0]
    for i in queue:
        for colour, row in enumerate(rows):
            j = row[i]
            if j not in seen:
                tree.add((colour, min(i, j)))
                seen.add(j)
                queue.append(j)
    non_tree = {(c, i) for c, p in enumerate(rows) for i in range(size) if i < p[i]}-tree
    names = {edge: j+1 for j, edge in enumerate(sorted(non_tree))}
    relations = []
    profile = Counter()
    for steps, factor in [((1, 0), 1), ((2, 0), 1), ((1, 0, 2), 2)]:
        consumed = set()
        for initial in range(size):
            if initial in consumed:
                continue
            word = regina.GroupExpression()
            i, length = initial, 0
            while i not in consumed:
                consumed.add(i)
                length += 1
                for colour in steps:
                    j = rows[colour][i]
                    edge = (colour, min(i, j))
                    if edge in names:
                        word.addTermLast(names[edge]-1, 1 if i < j else -1)
                    i = j
            assert i == initial
            relations.append(word)
            # Accumulate twice the number of physical edges.
            profile[factor*length] += factor
    assert profile == Counter({i: 2*n for i,n in Counter(e.degree() for e in tri.edges()).items()})
    group = regina.GroupPresentation(len(names))
    for word in relations:
        group.addRelation(word)
    group.simplify()
    assert group.abelianisation() == old.homology()
    if old.isSphere():
        assert group.countGenerators() == 0
    print('Input tetrahedra', old.size(), 'sites', size, 'filled presentation', group)


if __name__ == '__main__':
    verify(regina.Example3.threeSphere())
    verify(regina.Example3.lens(5, 2))
    verify(regina.Example3.threeTorus())
