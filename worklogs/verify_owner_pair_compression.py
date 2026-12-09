"""Replay the folded owner-path 3→1 in a closed sphere and decode its new edge."""

from itertools import combinations

import regina

from verify_closed_seed_pair_cleanup import build_clean_pair, named_edge


def compress_owner_path(triangulation, left_seed, right_seed):
    middle = None
    endpoints = []
    sides = []
    loop = named_edge(left_seed, 'R', '1', '2')
    for side, (cells, names) in enumerate((left_seed, right_seed)):
        owner_cell = cells['R']
        owner = names['R'].index('Z')
        tip = names['R'].index('X')
        neighbor = owner_cell.adjacentTetrahedron(owner)
        if middle is None:
            middle = neighbor
        assert middle == neighbor
        endpoints.append(owner_cell)

        local_loop = regina.Edge3.edgeNumber[names['R'].index('1')][names['R'].index('2')]
        assert owner_cell.edge(local_loop) == loop
        direction = owner_cell.edgeMapping(local_loop)
        # Both side maps use the same directed embedding of the physical loop.
        corners = [owner, tip] if side == 0 else [tip, owner]
        corners.extend((direction[0], direction[1]))
        attachment = owner_cell.adjacentGluing(tip) * regina.Perm4(*corners)
        sides.append((1 - side, owner_cell.adjacentTetrahedron(tip), attachment))

    assert len({cell.index() for cell in [*endpoints, middle]}) == 3
    for cell in [*endpoints, middle]:
        triangulation.removeTetrahedron(cell)
    new_rank = triangulation.newTetrahedron()
    new_rank.join(2, new_rank, regina.Perm4(2, 3))
    for opposite, other, gluing in sides:
        new_rank.join(opposite, other, gluing)
    return new_rank


def check_run(count, left, right):
    tri, seeds, sectors, stations = build_clean_pair(count, left, right)
    initial_size, initial_vertices = tri.size(), tri.countVertices()
    rank_cell = compress_owner_path(tri, seeds[left], seeds[right])
    assert tri.isValid() and tri.isOrientable() and tri.isSphere()
    assert (tri.size(), tri.countVertices()) == (initial_size - 2, initial_vertices - 2)

    # Read owner numbers from their positions on the surviving native reference path.
    owners = []
    for i in range(count):
        tet, names = sectors['a', 'H', stations.index(f'g{i}')]
        owners.append(tet.vertex(names.index(f'g{i}')).index())
    assert len(set(owners)) == count
    marked_edge = rank_cell.edge(regina.Edge3.edgeNumber[0][1])
    assert marked_edge.degree() == 1
    ends = {marked_edge.vertex(i).index() for i in (0, 1)}
    assert {owners.index(vertex) for vertex in ends} == {left, right}
    owner_number = {vertex: index for index, vertex in enumerate(owners)}
    decoded = []
    for edge in tri.edges():
        vertices = [edge.vertex(i).index() for i in (0, 1)]
        if edge.degree() == 1 and all(vertex in owner_number for vertex in vertices):
            decoded.append(tuple(sorted(owner_number[vertex] for vertex in vertices)))
    assert decoded == [(left, right)]
    for index, seed in enumerate(seeds):
        if index not in (left, right):
            assert named_edge(seed, 'R', 'Z', 'X').degree() == 1

    labels = {tet.vertex(k).index(): name for tet, names in sectors.values()
              for k, name in enumerate(names)}
    loop = rank_cell.edge(regina.Edge3.edgeNumber[2][3])
    link = [labels[emb.simplex().vertex(emb.vertices()[2]).index()] for emb in loop.embeddings()]
    expected = ['b', f'w{left}', 'a', f'g{left}', f'g{right}', 'a', f'w{right}']
    assert len(link) == 7
    assert any(link == cycle[k:] + cycle[:k] for cycle in (expected, expected[::-1])
               for k in range(7))

    if right == left + 1:
        tet, names = sectors['a', 'H', stations.index(f'g{left}')]
        reference = tet.edge(regina.Edge3.edgeNumber[names.index(f'g{left}')][names.index(f'g{right}')])
        assert reference != marked_edge and reference.degree() > 1


if __name__ == '__main__':
    for left, right in combinations(range(5), 2):
        check_run(5, left, right)
    print('Verified 10 owner-pair compressions, all seven-sector links and all four adjacent reference edges.')
