"""Build d writing ports per group vertex with distinct directions at both poles."""

from verify_compressed_radial_scar import rotation
from verify_relative_two_page_matching import book


def joining_edges(tri, a, b):
    return [edge for edge in tri.edges() if {edge.vertex(j).index() for j in (0, 1)} == {a, b}]


def vertices(tri, group):
    page = tri.tetrahedron(2 * group)
    return [page.vertex(i).index() for i in range(4)]


def add_port(tri, group):
    q, x, sentinel, site = vertices(tri, group)
    for edge in joining_edges(tri, sentinel, site):
        word = rotation(edge)
        if q in word and x in word:
            first = tri.size()
            assert tri.move02(edge, word.index(q), word.index(x))
            break
    else:
        raise AssertionError('No pair of consecutive pole faces is available')

    # The only edge internal to this pillow has endpoints q and x.
    q, x, sentinel, site = vertices(tri, group)
    axis, = [edge for edge in joining_edges(tri, q, x) if edge.degree() == 2
             and {em.simplex().index() for em in edge.embeddings()} == {first, first + 1}]
    word = rotation(axis)
    assert sorted(word) == sorted((sentinel, site))
    corner = word.index(sentinel)
    assert tri.move02(axis, corner, corner)


def separate_directions(tri, group, pole_position):
    while True:
        poles = vertices(tri, group)
        pole, other = poles[pole_position], poles[1 - pole_position]
        sentinel, site = poles[2:]
        for edge in joining_edges(tri, pole, site):
            word = rotation(edge)
            if word.count(other) < 2:
                continue
            at = word.index(other)
            left, right = (at - 1) % len(word), (at + 1) % len(word)
            assert left != right and word[left] == word[right] == sentinel
            assert tri.move02(edge, left, right)
            break
        else:
            return


def verify(groups, multiplicity):
    tri = book(groups + 1)
    for group in range(groups):
        for _ in range(multiplicity - 1):
            add_port(tri, group)
        for pole in (1, 0):
            separate_directions(tri, group, pole)

    assert tri.size() == (8 * multiplicity - 4) * groups + 2
    assert tri.isValid() and tri.isClosed() and tri.isSphere()
    for group in range(groups):
        q, x, sentinel, site = vertices(tri, group)
        assert len(joining_edges(tri, q, sentinel)) == len(joining_edges(tri, x, sentinel)) == 1
        ports = [edge for edge in joining_edges(tri, q, x) if site in rotation(edge)]
        assert len(ports) == multiplicity
        assert all(sorted(rotation(edge)) == sorted([sentinel, sentinel, site]) for edge in ports)
        for a, b in ((q, x), (x, q)):
            directions = joining_edges(tri, a, site)
            assert len(directions) == multiplicity
            assert all(rotation(edge).count(b) == 1 for edge in directions)
    return tri.size()


if __name__ == '__main__':
    for groups, multiplicity in [(2, 1), (3, 3), (4, 7), (9, 4)]:
        print(f'{groups} groups, {multiplicity} ports each, {verify(groups, multiplicity)} tetrahedra')
