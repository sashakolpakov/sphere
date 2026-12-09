"""Verify a binary family of one-vertex S^3 triangulations sharing an oriented link."""
import argparse
from itertools import combinations, product
from math import gcd

import regina

from face_pairing_census import canonical_link, link_perms

# Seven face pairings of each open ball. Tetrahedra and faces are zero-based.
# Tuples give source tetrahedron, opposite face, target tetrahedron, and the chart.
BALL_ROWS = (
    ((0, 0, 1, '0132'), (0, 1, 2, '0132'), (0, 2, 2, '0321'),
     (0, 3, 1, '0213'), (1, 1, 1, '0213'), (2, 0, 3, '0132'),
     (3, 1, 3, '0321')),
    ((0, 0, 1, '0132'), (0, 1, 2, '0132'), (0, 2, 1, '0321'),
     (0, 3, 2, '0213'), (1, 1, 1, '0321'), (2, 0, 3, '0132'),
     (3, 1, 3, '0213')),
)
SOURCE = ((0, 1, 2, 3), (0, 3, 1, 2))  # source face is opposite SOURCE[bit][3]
TARGET = ((0, 1, 2, 3), (0, 2, 3, 1))  # target face is opposite TARGET[bit][2]
CLOSURE = (1, 3, 0, 2)
LINK_ISOMORPHISM = (
    2, 0, 1, 15, 16, 17, 30, 31, 32, 6, 8, 7, 14, 12, 13, 3, 4, 5,
    21, 23, 22, 45, 46, 47, 26, 24, 25, 33, 34, 35, 27, 29, 28,
    9, 10, 11, 37, 38, 36, 42, 44, 43, 18, 19, 20, 39, 40, 41,
)


def chain(word, closed=True):
    tri = regina.Triangulation3()
    tets = tri.newTetrahedra(4 * len(word))
    for i, bit in enumerate(word):
        for t, f, other, chart in BALL_ROWS[bit]:
            tets[4*i + t].join(f, tets[4*i + other], regina.Perm4(*map(int, chart)))
    for i in range(len(word) if closed else len(word) - 1):
        j = (i + 1) % len(word)
        source, target = SOURCE[word[i]], TARGET[word[j]]
        p = [target[CLOSURE[source.index(k)]] for k in range(4)]
        tets[4*i + 2].join(source[3], tets[4*j + 3], regina.Perm4(*p))
    assert tri.isOriented()
    return tri


def padded_chain(word, extra):
    """Perform one 2-to-3 move in each of the first extra fixed zero blocks."""
    assert len(word) >= extra and all(bit == 0 for bit in word[:extra])
    tri = chain(word)
    anchors = [tri.tetrahedron(4*i) for i in range(extra)]
    for tet in anchors:
        assert tri.pachner(tet.triangle(0))
    assert tri.isOriented()
    return tri


def boundary(tri, word):
    """Label the exposed triangle parameters, including signs of the six edge germs."""
    local_vertices = [[SOURCE[word[-1]][v] for v in (0, 1, 2)],
                      [TARGET[word[0]][v] for v in (0, 1, 3)]]
    vertices, edges, records = {}, {}, []
    for t, chart in zip((4 * (len(word) - 1) + 2, 3), local_vertices):
        tet = tri.tetrahedron(t)
        corners = tuple(vertices.setdefault(tet.vertex(i).index(), len(vertices)) for i in chart)
        sides = []
        for i, j in combinations(chart, 2):
            edge = regina.Edge3.edgeNumber[i][j]
            forward = tet.edgeMapping(edge)[0] == i
            label, direction = edges.setdefault(tet.edge(edge).index(), (len(edges)+1, forward))
            sides.append(label if forward == direction else -label)
        records.append((corners, tuple(sides)))
    return records


def link(tri):
    table = []
    for tet in tri.tetrahedra():
        for f in range(4):
            p = tet.adjacentGluing(f)
            table.append((tet.adjacentTetrahedron(f).index(), tuple(p[i] for i in range(4))))
    return link_perms(table)


def finite_certificates():
    expected_boundary = [((0, 1, 1), (1, 1, 2)), ((2, 1, 1), (3, 3, 2))]
    for length in (1, 2):
        for word in product((0, 1), repeat=length):
            open_ball = chain(word, False)
            assert open_ball.isValid() and open_ball.isBall()
            assert open_ball.countVertices() == 3 and open_ball.countBoundaryTriangles() == 2
            assert boundary(open_ball, word) == expected_boundary
    balls = [chain((i,), False) for i in (0, 1)]
    cores = [regina.Triangulation3(ball) for ball in balls]
    for core in cores:
        core.removeTetrahedronAt(3)
    for i, j in product((0, 1), repeat=2):
        sign = 1 if i == j else -1
        core_maps = cores[i].findAllIsomorphisms(cores[j])
        assert len(core_maps) == 1
        core_map = core_maps[0]
        assert core_map.facetPerm(0).sign() == sign
        assert core_map.simpImage(2) == 2 and core_map.facetPerm(2)[0] == 0
        ball_maps = balls[i].findAllIsomorphisms(balls[j])
        assert len(ball_maps) == 1
        ball_map = ball_maps[0]
        assert ball_map.facetPerm(0).sign() == sign
        for tet, charts, reversed_map in [(2, SOURCE, (0, 2, 1, 3)), (3, TARGET, (0, 3, 2, 1))]:
            assert ball_map.simpImage(tet) == tet
            port_map = tuple(charts[j].index(ball_map.facetPerm(tet)[charts[i][x]]) for x in range(4))
            assert port_map == (tuple(range(4)) if i == j else reversed_map)

    closed = [chain((i,)) for i in (0, 1)]
    assert [s.isoSig() for s in closed] == ['eLAkbcbdddecic', 'eLAkbcbdddecmc']
    assert all(s.isSphere() and s.countVertices() == 1 for s in closed)
    (b, t), (other_b, other_t) = map(link, closed)
    h = LINK_ISOMORPHISM
    assert sorted(h) == list(range(48))
    assert all(h[b[x]] == other_b[h[x]] and h[t[x]] == other_t[h[x]] for x in range(48))
    darts = [(tet, v, f) for tet in range(4) for v in range(4) for f in range(4) if f != v]
    for tet, f, chart in [(2, 3, SOURCE[1]), (3, 2, TARGET[1])]:
        for v in range(4):
            if v != f:
                assert darts[h[darts.index((tet, v, f))]] == (tet, chart[v], chart[f])
    print('Verified the balls, all marked double boundaries, chirality, closures and port darts.')


def check_words(max_length):
    for length in range(1, max_length + 1):
        links, signatures = set(), set()
        for word in product((0, 1), repeat=length):
            sphere = chain(word)
            assert sphere.isValid() and sphere.isSphere() and sphere.countVertices() == 1
            links.add(canonical_link(*link(sphere)))
            signatures.add(sphere.isoSig())
        assert len(links) == 1 and None not in links
        necklaces = sum(2**gcd(length, rotation) for rotation in range(length)) // length
        assert len(signatures) == necklaces
        print(f'{length} blocks: {len(signatures)} orientation-forgotten triangulations, '
              f'one oriented modular link.')


def check_padded_words():
    for extra in (1, 2, 3):
        links = set()
        for tail in product((0, 1), repeat=3):
            word = (0,) * extra + tail
            tri = padded_chain(word, extra)
            assert tri.size() == 4 * len(word) + extra
            assert tri.isSphere() and tri.countVertices() == 1
            links.add(canonical_link(*link(tri)))
        assert len(links) == 1 and None not in links
    print('Verified a common oriented link after one, two and three fixed-block moves.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check-words', type=int, default=4,
                        help='also check binary words through this length')
    args = parser.parse_args()
    finite_certificates()
    check_words(args.check_words)
    check_padded_words()
