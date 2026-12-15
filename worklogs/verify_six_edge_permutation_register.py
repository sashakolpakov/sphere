"""Write page pairings in spheres and decode them from one ordered tetrahedron."""

from argparse import ArgumentParser
from collections import Counter, deque
from itertools import permutations

from verify_batch_stars_in_a_vertex_link import link_table
from verify_four_join_splits_and_mergers import facet, merge_page_balls
from verify_native_permutation_path_fillings import cap, ends
from verify_synchronized_temporal_writes import R, insert_cone, seed
from verify_two_sweep_lens_collision import unique_face, vertex


def rear_path(table, columns, selected):
    """Join the two matched boundary points in the old spherical link of L."""
    left, right = selected
    mouths = [table.tetrahedron(columns[2, site]) for site in selected]
    pole = mouths[0].vertex(1).index()
    terminals = [mouths[0].edge(1, 2).index(), mouths[1].edge(1, 3).index()]
    forbidden = {cell.edge(0, 1).index() for cell in mouths}
    forbidden.update((mouths[0].edge(1, 3).index(), mouths[1].edge(1, 2).index()))

    direct = [facet(columns[3, left], (0, 2, 1)), facet(columns[3, right+1], (0, 1, 2))]
    first, second = [ends(table, flag) for flag in direct]
    if [first[0], second[1]] == terminals and first[1] == second[0]:
        return direct

    graph, _ = link_table(table, pole)
    by_edge = {}
    for direction, neighbours in graph.items():
        by_edge[ends(table, neighbours[0][1])[0]] = direction
    start, finish = (by_edge[e] for e in terminals)
    excluded = {by_edge[e] for e in forbidden}
    queue = deque([start])
    parent = {start: None}
    while queue and finish not in parent:
        here = queue.popleft()
        for there, flag in graph[here]:
            if there in parent or there in excluded:
                continue
            parent[there] = here, flag
            queue.append(there)
    assert finish in parent
    path = []
    position = finish
    while position != start:
        position, flag = parent[position]
        path.append(flag)
    return path[::-1]


def register_flags(table, frame, count):
    """Walk once around the numerical edge, starting with an ordered tetrahedron."""
    cell, corners = frame
    for _ in range(count):
        v, w, a, b = corners
        tet = table.tetrahedron(cell)
        yield tet, corners
        gluing = tet.adjacentGluing(a)
        cell = tet.adjacentTetrahedron(a).index()
        corners = tuple(gluing[i] for i in (v, w, b, a))
    assert (cell, corners) == frame


def register_corners(table, frame, count):
    for tet, (v, _, a, _) in register_flags(table, frame, count):
        yield tet, v, a


def decode_edges(table, frame, k):
    edges = [tet.edge(a, b).index()
             for tet, (_, _, a, b) in register_flags(table, frame, 8*k+2)]
    right = {edges[4*k+4*j+3]: j for j in range(k)}
    assert len(right) == k
    return tuple(right[edges[4*i+2]] for i in range(k))


def register_word(table, frame, count):
    return [tet.vertex(a).index() for tet, _, a in register_corners(table, frame, count)]


def decode(table, frame, k):
    word = register_word(table, frame, 8*k+2)
    right = {(word[4*k+4*j+4], word[4*k+4*j+3]): j for j in range(k)}
    assert len(right) == k
    return tuple(right[word[4*i+2], word[4*i+3]] for i in range(k))


def check_digon_homology(table, frame, order):
    """Verify that either endpoint at each job gives a basis over the two-element field."""
    k = len(order)
    spokes = [tet.edge(v, a) for tet, v, a in register_corners(table, frame, 8*k+2)]
    pivots = {}

    def remainder(row):
        while row:
            leading = row.bit_length() - 1
            if leading not in pivots:
                break
            row ^= pivots[leading]
        return row

    for triangle in table.triangles():
        boundary = 0
        for side in range(3):
            boundary ^= 1 << triangle.edge(side).index()
        row = remainder(boundary)
        if row:
            pivots[row.bit_length()-1] = row
    generators = []
    for i, j in enumerate(order):
        left, right = 4*i+2, 4*k+4*j+3
        loops = []
        for a, b in ((left, right+1), (left+1, right)):
            e, f = spokes[a], spokes[b]
            assert e != f and e.isBoundary() and f.isBoundary()
            assert {e.vertex(v).index() for v in (0, 1)} == {f.vertex(v).index() for v in (0, 1)}
            loops.append((1 << e.index()) ^ (1 << f.index()))
        assert remainder(loops[0] ^ loops[1]) == 0
        generators.append(loops[0])
    for generator in generators:
        new = remainder(generator)
        assert new
        pivots[new.bit_length()-1] = new


def construct(order, rear_filling=None):
    k = len(order)
    assert sorted(order) == list(range(k))
    count = 8*k+2
    table = seed(6, count)
    columns = {(p, i): p*count+i for p in range(6) for i in range(count)}
    guards = (0, 4*k+1)
    lengths = []
    rear_size = 0
    for job, partner in enumerate(order):
        first, second = guards
        polygon, faces = [], []
        for row in range(3):
            for site, (x, y) in ((first, (0, 1)), (second, (1, 0))):
                polygon.append((row+x, row+y, ('station', site)))
                faces.append(facet(columns[row, site], (x, y, 2)))
        for row in (0, 1, 2, 5):
            assert len({table.tetrahedron(columns[row, s]).edge(0, 1).index() for s in guards}) == 1
        centre = vertex(table, insert_cone(table, polygon, faces))
        a, b = (vertex(table, (columns[5, site], 2)) for site in guards)
        pole = vertex(table, (columns[5, first], 1))
        front = [unique_face(table, (pole, a, centre)), unique_face(table, (pole, centre, b)),
                 facet(columns[5, second], (1, 2, 0)), facet(columns[5, first], (1, 0, 2))]
        left, right = 4*job+2, 4*k+4*partner+3
        rear = rear_path(table, columns, (left, right))
        working = [table.tetrahedron(columns[2, s]).edge(0, 1) for s in (left, right)]
        assert working[0] != working[1]
        assert sum(edge.degree() for edge in working) == 8*k+6+2*job
        assert len(rear) <= sum(edge.degree() for edge in working)
        lengths.append(len(rear))
        columns, transport = merge_page_balls(table, columns, (left, right))
        front = [(transport(c), f, corners) for c, f, corners in front]
        cap(table, front, False, False)
        curve = [(transport(c), f, corners) for c, f, corners in rear]
        assert all(ends(table, p)[1] == ends(table, q)[0]
                   for p, q in zip(curve, curve[1:]+curve[:1], strict=True))
        before = table.size()
        if rear_filling is None:
            cap(table, curve, False, False)
            assert table.size() == before + 6*len(curve)
        else:
            rear_filling(table, curve, columns, job, order)
        rear_size += table.size() - before
        assert table.isClosed() and table.isValid() and table.isOrientable()
        for row in (0, 1, 2, 4):
            assert len({table.tetrahedron(c).edge(0, 1).index()
                        for (p, _), c in columns.items() if p == row}) == 1
        guards = left-1, left+2
    assert table.size() == 78*k+12+rear_size
    frame = (columns[4, 0], (0, 1, 2, 3))
    return table, frame, lengths


def check(order):
    table, (cell, corners), lengths = construct(order)
    assert table.isSphere()
    signature, iso = table.isoSigDetail()
    fresh = R.Triangulation3.fromIsoSig(signature)
    frame = iso.simpImage(cell), tuple(iso.facetPerm(cell)[i] for i in corners)
    assert decode(fresh, frame, len(order)) == order
    return signature, table.size(), lengths


def exterior_certificate(order):
    table, (cell, corners), _ = construct(order)
    first = table.tetrahedron(cell)
    neighbour = first.adjacentTetrahedron(1)
    pole = neighbour.vertex(first.adjacentGluing(1)[1]).index()
    removed = [tet.index() for tet in table.tetrahedra()
               if any(tet.vertex(i).index() == pole for i in range(4))]
    for index in reversed(removed):
        table.removeSimplexAt(index)
    frame = cell - sum(index < cell for index in removed), corners
    k = len(order)
    assert table.size() == 60*k+8 and table.isValid() and table.isConnected()
    assert decode(table, frame, k) == order
    check_digon_homology(table, frame, order)
    assert table.countBoundaryComponents() == 1
    boundary = table.boundaryComponent(0)
    assert boundary.countTriangles() == 18*k+4 and boundary.eulerChar() == 2-2*k
    assert table.recogniseHandlebody() == k
    return boundary.build().isoSig()


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--order', type=int, nargs='+')
    parser.add_argument('--exteriors', action='store_true')
    args = parser.parse_args()
    if args.exteriors:
        orders = [tuple(args.order)] if args.order else list(permutations(range(4)))
        boundaries = {exterior_certificate(order) for order in orders}
        if not args.order:
            assert len(boundaries) == 24
        print(f'{len(orders)} handlebodies checked, {len(boundaries)} boundary isomorphism classes.')
    elif args.order:
        _, size, lengths = check(tuple(args.order))
        print(f'{size} tetrahedra, rear path lengths {lengths}.')
    else:
        outputs = [check(order) for order in permutations(range(4))]
        assert len({sig for sig, _, _ in outputs}) == 24
        sizes = Counter(size for _, size, _ in outputs)
        print(f'24 unmarked spheres. Tetrahedron counts and multiplicities: {sorted(sizes.items())}.')
