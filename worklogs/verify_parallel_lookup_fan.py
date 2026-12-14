"""Build a material-ordered lookup fan and decode it after relabelling."""

from argparse import ArgumentParser
from collections import defaultdict
from itertools import combinations

from verify_lune_midpoint_vertices import bisect
from verify_paired_targets_on_one_edge import R, make_table


def local_edge(tetra, a, b):
    i, = [j for j in range(4) if tetra.vertex(j).index() == a]
    k, = [j for j in range(4) if tetra.vertex(j).index() == b]
    return tetra.edge(i, k)


def rails_at_positions(edge, q, x):
    rails = {}
    for i, emb in enumerate(edge.embeddings()):
        tet, p = emb.simplex(), emb.vertices()
        if tet.vertex(p[2]).index() == x:
            corner = p[0] if tet.vertex(p[0]).index() == q else p[1]
            rails[i] = tet.edge(corner, p[2]).index()
    return rails


def loop_edges(table, x):
    return [e for e in table.edges() if e.vertex(0).index() == e.vertex(1).index() == x]


def construct(letters):
    cells = list(combinations(range(5), 4))
    table, boundary = make_table(cells)
    assert not boundary
    # The first original tetrahedron survives every move, with its corners fixed.
    def poles():
        return tuple(table.tetrahedron(0).vertex(j).index() for j in range(3))

    q, g, x = poles()
    qx = local_edge(table.tetrahedron(0), q, x)
    at_g = next(i for i, em in enumerate(qx.embeddings())
                if em.simplex().vertex(em.vertices()[2]).index() == g)
    assert table.move02(qx, at_g, (at_g + 1) % qx.degree())
    source = 0
    for _ in range(letters):
        q, g, x = poles()
        edge = local_edge(table.tetrahedron(source), q, g)
        rails = rails_at_positions(edge, q, x)
        i, j = next((i, j) for i, j in combinations(rails, 2) if rails[i] != rails[j])
        source = table.size()
        assert table.move02(edge, i, j)
    assert table.size() == 7 + 2 * letters

    # The interior daughters lie between two different new loops.
    for _ in range(letters - 1):
        q, g, x = poles()
        loops = {e.index() for e in loop_edges(table, x)}
        for e in table.edges():
            if e.degree() != 2 or {e.vertex(j).index() for j in (0, 1)} != {q, g}:
                continue
            opposite = {em.simplex().edge(em.vertices()[2], em.vertices()[3]).index()
                        for em in e.embeddings()}
            if len(opposite) == 2 and opposite <= loops:
                break
        else:
            raise AssertionError("Missing interior daughter")
        table, _ = bisect(table, e)

    q, g, x = poles()
    assert table.size() == 4 * letters + 5 and table.isSphere()
    loops = loop_edges(table, x)
    assert len(loops) == letters
    rail_pairs = set()
    marks = []
    for edge in loops:
        emb = edge.embedding(0)
        marks.append((emb.simplex().index(), emb.vertices()[0], emb.vertices()[1]))
        faces = []
        for em in edge.embeddings():
            tet, p = em.simplex(), em.vertices()
            if tet.vertex(p[2]).index() == q:
                faces.append(tuple(sorted(tet.edge(p[j], p[2]).index() for j in (0, 1))))
        assert faces
        rail_pairs.update(faces)
    assert len(rail_pairs) == 1 and len(set(next(iter(rail_pairs)))) == 2

    # The old five vertices occur in the original boundary-of-simplex cells.
    old = {table.tetrahedron(i).vertex(j).index() for i in range(5) for j in range(4)}
    tips = []
    for v in table.vertices():
        if v.index() not in old:
            em = v.embedding(0)
            tips.append((em.simplex().index(), em.vertices()[0]))
    return table, marks, tips


def read(table, marked_loops, marked_tips):
    loops = {table.tetrahedron(t).edge(a, b).index() for t, a, b in marked_loops}
    tips = {table.tetrahedron(t).vertex(a).index() for t, a in marked_tips}
    adjacency = defaultdict(set)
    for e in loops:
        for em in table.edge(e).embeddings():
            v = em.simplex().vertex(em.vertices()[2]).index()
            if v in tips:
                adjacency['loop', e].add(('tip', v))
                adjacency['tip', v].add(('loop', e))
    if len(loops) == 1:
        assert not tips
        return list(loops)
    assert all(len(adjacency['tip', v]) == 2 for v in tips)
    ends = [e for e in loops if len(adjacency['loop', e]) == 1]
    assert len(ends) == 2
    current, previous = ('loop', min(ends)), None
    order = []
    while current:
        if current[0] == 'loop':
            assert current[1] not in order
            order.append(current[1])
        following = adjacency[current] - {previous}
        assert len(following) <= 1
        previous, current = current, next(iter(following), None)
    assert len(order) == len(loops) == len(tips) + 1
    return order


def check(letters):
    table, marks, tips = construct(letters)
    order = read(table, marks, tips)
    # Relabel both tetrahedra and their corners, treating both sets of marks as unordered.
    iso = R.Isomorphism3.random(table.size())
    rebuilt = iso.apply(table)
    new_marks = [(iso.simpImage(t), iso.facetPerm(t)[a], iso.facetPerm(t)[b])
                 for t, a, b in reversed(marks)]
    new_tips = [(iso.simpImage(t), iso.facetPerm(t)[a]) for t, a in reversed(tips)]
    edge_image = {table.tetrahedron(t).edge(a, b).index():
                  rebuilt.tetrahedron(iso.simpImage(t)).edge(iso.facetPerm(t)[a], iso.facetPerm(t)[b]).index()
                  for t, a, b in marks}
    expected = [edge_image[e] for e in order]
    assert read(rebuilt, new_marks, new_tips) in (expected, expected[::-1])
    return table.size()


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('letters', type=int, nargs='*', default=[1, 2, 8, 32])
    for count in parser.parse_args().letters:
        if count < 1:
            parser.error("letter counts must be positive")
        print(f"{count} letters, {check(count)} tetrahedra")
