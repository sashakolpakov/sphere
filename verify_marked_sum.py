"""Verify the seven-tetrahedron connected sum at two marked faces."""

import argparse
from collections import defaultdict
from itertools import product

import regina

from face_pairing_census import canonical_link, link_perms, parity
from sphere_link_chain import SOURCE, chain
from verify_vertex_merge import insert_arch, inverse

UPPER = (3, 4, 5)
LOWER = (0, 1, 2)
PRISM = ((0, 1, 2, 5), (1, 0, 4, 5), (0, 3, 4, 5))
COLLAR = PRISM + tuple((b, a, c, d) for a, b, c, d in PRISM)
# The bottom plus and top minus faces have negative boundary orientation.
PORTS = ((0, 3, LOWER), (3, 3, LOWER), (5, 1, UPPER), (2, 0, UPPER))


def gluing_table(tri):
    table = []
    for tet in tri.tetrahedra():
        for face in range(4):
            p = tet.adjacentGluing(face)
            table.append((tet.adjacentTetrahedron(face).index(), tuple(p[i] for i in range(4))))
    return table


def triangulation(table):
    tri = regina.Triangulation3()
    tets = tri.newTetrahedra(len(table) // 4)
    for slot, (across, p) in enumerate(table):
        t, f = divmod(slot, 4)
        if slot < 4 * across + p[f]:
            tets[t].join(f, tets[across], regina.Perm4(*p))
    return tri


def join(table, t, left, u, right):
    """Join the two ordered faces, with opposite corners at index 3."""
    p = tuple(right[left.index(i)] for i in range(4))
    assert parity(p)
    table[4*t + left[3]] = u, p
    table[4*u + right[3]] = t, inverse(p)


def face_chart(tet, labels):
    chart = tuple(tet.index(v) for v in labels)
    return chart + (6 - sum(chart),)


def oriented_face(face):
    chart = tuple(v for v in range(4) if v != face)
    chart += (face,)
    return chart if parity(chart) else (chart[1], chart[0], chart[2], chart[3])


def connected_sum(first, second, mark_first, mark_second):
    n, m = len(first) // 4, len(second) // 4
    seam = n + m
    table = list(first) + [(n+t, p) for t, p in second] + [None] * 24
    facets = defaultdict(list)
    for i, tet in enumerate(COLLAR):
        for face in range(4):
            vertices = tuple(sorted(v for j, v in enumerate(tet) if j != face))
            if vertices in (LOWER, UPPER):
                continue
            # A mixed-height triangle with all three labels is internal to one prism.
            side = i // 3 if len({v % 3 for v in vertices}) == 3 else None
            facets[side, vertices].append(i)
    for (_, vertices), (i, j) in facets.items():
        join(table, seam+i, face_chart(COLLAR[i], vertices),
             seam+j, face_chart(COLLAR[j], vertices))

    for (t, chart), offset, port_index in ((mark_first, 0, 0), (mark_second, n, 2)):
        t += offset
        assert parity(chart)
        across, p = table[4*t + chart[3]]
        for (u, f, labels), old_tet, old_chart in zip(
            PORTS[port_index:port_index + 2], (t, across), (chart, tuple(p[v] for v in chart))
        ):
            port = face_chart(COLLAR[u], labels)
            assert port[3] == f
            join(table, seam+u, port, old_tet, old_chart)

    # Across a0 b0 c1, merge the old lower vertex with the old upper vertex.
    return insert_arch(table, seam, 2, 0, 3)


def recover(table, n, m):
    seam = n + m
    original = list(table[:4*seam])
    sides = []
    for t, f, labels in PORTS:
        across, p = table[4*(seam+t) + f]
        sides.append((across, tuple(p[v] for v in face_chart(COLLAR[t], labels))))
    for (t, p), (u, q) in (sides[:2], sides[2:]):
        join(original, t, p, u, q)
    return original[:4*n], [(t-n, p) for t, p in original[4*n:]]


def verify():
    inputs = []
    for word in ((0, 0, 0), (0, 0, 1)):
        tri = chain(word)
        table = gluing_table(tri)
        mark = 2, oriented_face(SOURCE[word[0]][3])
        inputs.append((table, mark))

    links, signatures = set(), set()
    for (a, fa), (b, fb) in product(inputs, repeat=2):
        out = connected_sum(a, b, fa, fb)
        assert recover(out, len(a) // 4, len(b) // 4) == (a, b)
        tri = triangulation(out)
        assert tri.size() == 31 and tri.isOriented() and tri.countVertices() == 1
        assert tri.isSphere()
        links.add(canonical_link(*link_perms(out)))
        signatures.add(tri.isoSig())
    assert len(links) == 1 and None not in links
    print(f'Four ordered pairs give {len(signatures)} sphere triangulations of one link.')

    rp3 = regina.Example3.lens(2, 1)
    rp3.orient()
    table = gluing_table(rp3)
    for a, fa in inputs:
        out = connected_sum(a, table, fa, (0, oriented_face(0)))
        assert recover(out, len(a) // 4, len(table) // 4) == (a, table)
        tri = triangulation(out)
        assert tri.countVertices() == 1 and tri.isOriented() and tri.isValid()
        assert tri.homology().str() == 'Z_2' and not tri.isSphere()
    print('Inverse and topology checks passed for a nonsphere summand.')


def verify_mixed():
    from mixed_inflation_examples import examples
    from sphere_block_search import rooted_link

    links, signatures = set(), set()
    checked = 0
    for topology, tri in examples():
        first = gluing_table(tri)
        first_mark = 70, oriented_face(0)
        for word in ((0, 0, 0), (0, 0, 1)):
            second = gluing_table(chain(word))
            second_mark = 2, oriented_face(SOURCE[word[0]][3])
            out = connected_sum(first, second, first_mark, second_mark)
            result = triangulation(out)
            assert result.size() == 445 and result.isValid() and result.isOriented()
            assert result.countVertices() == 1 and result.homology() == tri.homology()
            assert result.isSphere() == (topology == (2, 0, 0))
            assert recover(out, len(first) // 4, len(second) // 4) == (first, second)
            links.add(rooted_link(*link_perms(out), [12*(result.size() - 1)]))
            signatures.add(result.isoSig())
            checked += 1
    assert checked == 4 and len(links) == 1 and len(signatures) == 4
    print('Four distinct 445-tetrahedron sums, two spheres and two nonspheres, share one full link.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mixed', action='store_true',
                        help='also verify the full mixed-link construction (requires z3)')
    args = parser.parse_args()
    verify()
    if args.mixed:
        verify_mixed()
