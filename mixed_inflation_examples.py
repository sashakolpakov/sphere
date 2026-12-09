"""Construct the 426-tetrahedron mixed examples with a common fully marked face."""
from collections import defaultdict

from dessin_census import rotate
from face_pairing_census import parity
from link_completion_sat import completion_models
from mixed_cyclic_links import D, lifted_link, recognize
from sphere_block_search import rooted_link
from sphere_link_chain import link
from verify_common_corner import build, finished_ball


def framed_tetrahedra(side, matching):
    """Recover each tetrahedron with the selected corner and dart as its positive frame."""
    raw = [(v, f) for v in range(4) for f in range(4) if v != f]
    # The induced corner orientation uses increasing opposite labels at an even
    # corner and their reverse cyclic order at an odd corner.
    from face_pairing_census import link_perms
    identity = tuple(range(4))
    rotation, _ = link_perms([(0, identity)] * 4)
    order = [v for i in range(0, 12, 3) for v in (i, rotation[i], rotation[rotation[i]])]
    vertices = [raw[i][0] for i in order]
    faces = [raw[i][1] for i in order]
    directed = [(vertices[i], faces[rotate(i, -1)]) for i in range(12)]
    reverse = [directed.index((y, x)) for x, y in directed]
    starts = [x for x in range(len(side)) if x % 36 in (0, 15, 24)]
    tetrahedron, local_dart = {}, {}
    for n, start in enumerate(starts):
        assert start not in tetrahedron
        tetrahedron[start], local_dart[start] = n, 0
        found = [start]
        for dart in found:
            r = local_dart[dart]
            for other, local in ((rotate(dart, 1), rotate(r, 1)),
                                 (matching[dart], reverse[r])):
                if other not in tetrahedron:
                    tetrahedron[other], local_dart[other] = n, local
                    found.append(other)
                assert tetrahedron[other] == n and local_dart[other] == local
        assert len(found) == 12
    result = defaultdict(dict)
    target = {}
    for x, y in enumerate(side):
        source, dest = tetrahedron[x], tetrahedron[y]
        a, b = local_dart[x], local_dart[y]
        f = faces[a]
        m = result[source, f]
        assert target.setdefault((source, f), dest) == dest
        assert m.setdefault(f, faces[b]) == faces[b]
        assert m.setdefault(vertices[a], vertices[b]) == vertices[b]
    return {key: (target[key], tuple(m[i] for i in range(4))) for key, m in result.items()}


def inflate(side, matching, template):
    """Replace every framed tetrahedron by the marked 71-tetrahedron ball."""
    interior, cells, at = template
    framed = framed_tetrahedra(side, matching)
    block_count = len(framed) // 4
    size = len(interior) // 4
    table = [None] * (len(interior) * block_count)
    for block in range(block_count):
        for r, pair in enumerate(interior):
            if pair is not None:
                tet, p = pair
                table[len(interior)*block + r] = size*block + tet, p
    exterior = [at[tuple(v for v in range(4) if v != f)][0] for f in range(4)]
    for (block, f), (other, outer_map) in framed.items():
        a, face = exterior[f]
        b, across_face = exterior[outer_map[f]]
        p = tuple(across_face if i == face else cells[b].index(outer_map[v])
                  for i, v in enumerate(cells[a]))
        assert parity(p)
        table[4*(size*block + a) + face] = size*other + b, p
    assert all(row is not None for row in table)
    tri = build(table)
    assert tri.isValid() and tri.countVertices() == 1 and tri.isOriented()
    return tri


def examples():
    """Yield the sphere and S²×S¹ triangulations with the indexed face 70/0."""
    template = finished_ball()
    side = lifted_link(2)
    for matching in completion_models(side):
        topology = recognize(side, matching)
        if topology == (2, 0, 0) or (topology == (2, 0, 1) and matching[1] % 36 in D):
            yield topology, inflate(side, matching, template)


if __name__ == '__main__':
    marked_links = []
    for topology, tri in examples():
        assert tri.size() == 426
        assert tri.tetrahedron(70).adjacentTetrahedron(0).index() == 3
        b, side = link(tri)
        source_darts = [12 * 70 + 3 * v for v in (1, 2, 3)]
        marked_links.append(rooted_link(b, side, source_darts))
        homology = str(tri.homology())
        assert homology == ('0' if topology == (2, 0, 0) else 'Z')
        print(f'426 tetrahedra, one vertex, H1={homology}, common face 70/0.')
    assert len(marked_links) == 2 and marked_links[0] == marked_links[1]
    print('The full oriented links and ordered face darts coincide.')
