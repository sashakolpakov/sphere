"""Check the C5 outer splice against its ten actual neighbouring fine faces."""
from verify_open_pair_bridge import (
    disk_inflate, initial, join_named, mate, occurrence, pass_pillow, physical_edge, switch,
)
from verify_doubled_fan_pair_merger import replace_patch


def check(widths):
    tri, names, paths = initial(widths)
    initial_size = tri.size()
    x, y = paths[1][0], paths[1][-1]
    ends = pass_pillow(tri, names, x, y)
    for apex, other, sign in [('A', 'C', '+'), ('C', 'A', '-')]:
        switch(tri, names, occurrence(tri, names, [apex, x, y], 'U' + sign),
               (ends[0], names[ends[0]].index(other)), apex, x)
    ids = disk_inflate(tri, names, ['B0', x, y, 'B2'])
    tri.tetrahedron(ids[0]).unjoin(3)
    tri.tetrahedron(ids[3]).unjoin(3)
    join_named(tri, names, (ids[0], 3), (ids[2], 2), {'B0': 'B2'})
    join_named(tri, names, (ids[3], 3), (ids[-1], 2), {'B2': 'B0'})

    labels = [[tri.tetrahedron(i).vertex(j).index() for j in range(4)]
              for i in range(tri.size())]
    def vertex(i, name):
        return labels[i][names[i].index(name)]
    out, gap = ids[1], ids[4]
    xy = physical_edge(tri, names, out, x, y)
    axis = physical_edge(tri, names, out, 'U+', 'U-')
    assert xy.degree() == 4 and axis.degree() == 3
    assert physical_edge(tri, names, gap, x, y).degree() == 6
    support = {emb.tetrahedron().index() for e in (xy, axis) for emb in e.embeddings()}
    assert len(support) == 6
    j = mate(tri, (out, names[out].index('U-')))[0]
    k = mate(tri, (out, names[out].index('U+')))[0]
    cycle = [vertex(j, 'A'), vertex(out, 'U+'), vertex(ids[0], 'B0'),
             vertex(out, 'U-'), vertex(k, 'C')]
    outer_x, outer_y = vertex(out, x), vertex(out, y)
    assert outer_x != vertex(gap, x) and outer_y != vertex(gap, y)
    assert len(set([*cycle, outer_x, outer_y])) == 7
    fringe = []
    for name in [paths[0][-2], paths[2][1]]:
        tips = {vertex(i, name) for i, row in enumerate(names) if name in row}
        assert len(tips) == 1
        fringe.append(tips.pop())
    guard = tri.countVertices()
    pairs = list(zip(cycle, cycle[1:] + cycle[:1]))
    cells = [[a, b, guard, tip] for tip in (outer_x, outer_y) for a, b in pairs]
    tri, labels, created = replace_patch(tri, labels, support, cells)
    assert tri.isSphere() and tri.size() == initial_size + 12
    for group, tip in enumerate((outer_x, outer_y)):
        for j, (a, b) in enumerate(pairs):
            i = created[5 * group + j]
            assert physical_edge(tri, labels, i, tip, guard).degree() == 5
            nxt = created[5 * group + (j + 1) % 5]
            assert mate(tri, (i, labels[i].index(a)))[0] == nxt
            ext, g = mate(tri, (i, labels[i].index(guard)))
            assert labels[ext][g] == fringe[group], (tip, a, b, labels[ext])
    return dict(original=initial_size, final=tri.size(), checked_fringe_faces=10)


if __name__ == '__main__':
    for widths in ([3, 7, 4, 5, 11, 8, 5, 9], [12, 22, 15, 31]):
        print(check(widths))
