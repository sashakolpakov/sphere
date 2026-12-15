"""Trace every oriented angular interval across the 324- and 336-cell ghost patches."""

from collections import Counter, defaultdict

from verify_bulk_permutation_edge_registers import R, compress
from verify_folding_an_embedded_bigon import fold_bigon
from verify_four_transit_torus import stock
from verify_matching_writes_along_two_face_bridges import cap
from verify_prepaid_four_path_packet import face, mark_b, prepare
from verify_two_choice_meridian_splice import at


def nine_paths():
    tri, _ = stock(auxiliary=True)
    q, h, d = (at(tri, (0, i)) for i in (0, 2, 3))
    compress(tri, q, h, d, face(tri, (140, 1)).index(), face(tri, (0, 1)).index())
    mark_b(tri)
    flags = [
        (0, 1, (2, 3, 0)), (1, 1, (2, 3, 0)),
        (1, 3, (1, 2, 0)), (77, 0, (3, 1, 2)),
        (165, 2, (1, 3, 0)), (147, 3, (1, 0, 2)),
        (235, 2, (3, 1, 0)), (2, 3, (1, 2, 0)), (81, 0, (1, 3, 2)),
    ]
    cap(tri, flags, require_sphere=False)
    fold_bigon(tri, [14, 229], at(tri, (0, 0)), at(tri, (0, 3)))
    assert tri.size() == 324
    return tri


def mate(tri, cell, f):
    tet = tri.tetrahedron(cell)
    return tet.adjacentTetrahedron(f).index(), tet.adjacentGluing(f)


def column(cell):
    bank, i = divmod(cell, 144)
    site = i % 18 if i < 72 else (i - 72) // 4
    return bank, site


def footprint(old, new):
    changed = [(i, f) for i in range(old.size()) for f in range(4)
               if mate(old, i, f) != mate(new, i, f)]
    sites = {column(i) for i, _ in changed}
    return {i for i in range(old.size()) if column(i) in sites}, len(changed)


def copy_piece(tri, cells):
    result = R.Triangulation3()
    order = {cell: i for i, cell in enumerate(sorted(cells))}
    result.newTetrahedra(len(order))
    boundary = []
    for cell, i in order.items():
        for f in range(4):
            j, perm = mate(tri, cell, f)
            if j not in order:
                boundary.append((cell, f))
            elif (cell, f) < (j, perm[f]):
                result.tetrahedron(i).join(f, result.tetrahedron(order[j]), perm)
    return result, order, boundary


def chart(tri, cells):
    local, numbering, boundary = copy_piece(tri, cells)
    vertices, turns = defaultdict(set), {}
    for cell, f in boundary:
        tet = local.tetrahedron(numbering[cell])
        for x in range(4):
            if x == f:
                continue
            vertices[tet.vertex(x).index()].add((cell, f, x))
            for y in range(4):
                if y in (x, f):
                    continue
                i, side, a, b = cell, f, x, y
                for _ in range(4 * len(cells)):
                    exit_face = 6 - side - a - b
                    j, perm = mate(tri, i, exit_face)
                    if j not in cells:
                        turns[cell, f, x, y] = i, exit_face, a, b
                        break
                    i, side, a, b = j, perm[exit_face], perm[a], perm[b]
                else:
                    raise AssertionError("Boundary edge interval failed to exit")
    links = {}
    for vertex in local.vertices():
        surface = vertex.buildLink()
        assert surface.isValid() and surface.isOrientable() and surface.isConnected()
        germ = frozenset(vertices[vertex.index()])
        if germ:
            links[germ] = (surface.eulerChar(), surface.countBoundaryComponents())
        else:
            assert surface.eulerChar() == 2 and surface.countBoundaryComponents() == 0
    assert all(turns[v] == k for k, v in turns.items())
    return turns, links


def rays(old, germ):
    return {old.tetrahedron(i).edge(a, b).index()
            for i, f, a in germ for b in range(4) if b not in (a, f)}


def verify(old, new):
    cells, flags = footprint(old, new)
    cross = sum(1 for i in cells for f in range(4)
                if (j := old.tetrahedron(i).adjacentTetrahedron(f).index()) in cells
                and i < j and column(i)[0] != column(j)[0])
    assert cross == (9 if new.size() == 324 else 7)
    old_turns, old_links = chart(old, cells)
    new_turns, new_links = chart(new, cells | set(range(old.size(), new.size())))
    assert old_turns == new_turns
    for germ in old_links.keys() & new_links.keys():
        if old_links[germ] != new_links[germ]:
            assert new.size() == 336 and (old_links[germ], new_links[germ]) == ((-3, 3), (-1, 3))
    old_extra = old_links.keys() - new_links.keys()
    new_extra = new_links.keys() - old_links.keys()
    if new.size() == 324:
        assert len(old_extra) == 1 and len(new_extra) == 2
        parent, = old_extra
        first, second = new_extra
        assert parent == first | second and not first & second
        assert old_links[parent] == (-4, 4)
        assert {new_links[first], new_links[second]} == {(-1, 3), (1, 1)}
        assert rays(old, first) & rays(old, second) == {1, 2, 221}
        assert (len(cells), flags, len(old_turns)) == (112, 36, 240)
    else:
        assert not old_extra and not new_extra
        assert (len(cells), flags, len(old_turns)) == (88, 32, 192)
    assert Counter(old_links.values())[(1, 1)] == len(old_links) - 1
    print(new.size(), len(cells), "old cells,", len(old_turns), "oriented walks,",
          Counter(old_links.values()), "to", Counter(new_links.values()))


if __name__ == "__main__":
    original, _ = stock()
    verify(original, nine_paths())
    verify(original, prepare()[0])
