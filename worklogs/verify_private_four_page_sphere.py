"""Run the fixed three-comparison template for each private four-page source."""

from argparse import ArgumentParser
from random import Random

from verify_bulk_permutation_edge_registers import R, compress
from verify_coidentifying_cohort_tips import panel, weld_transversely
from verify_folding_an_embedded_bigon import fold_bigon
from verify_matching_writes_along_two_face_bridges import cap, triangle_flag
from verify_single_rail_path_writes import polygon_stock
from verify_two_active_rails_with_named_stations import angular_faces
from verify_two_choice_meridian_splice import at


def stock(permutation):
    """The i-th source has A, A', C at i and B at permutation[i]."""
    size = len(permutation)
    if sorted(permutation) != list(range(size)) or not size:
        raise ValueError("the target positions must be a nonempty permutation")
    width = 7 * size
    tri = polygon_stock(width)
    offsets = []
    for i, target in enumerate(permutation):
        offsets.append(tri.size())
        private = polygon_stock(7)
        donor_sites = (7 * i, 7 * i + 2, 7 * i + 4, 7 * target + 5)
        source_sites = (0, 2, 6, 4)
        donor_panels = [panel(tri, (0, 2), (j, 3), (0, 0)) for j in donor_sites]
        source_panels = [panel(private, (0, 0), (0, 2), (j, 3)) for j in source_sites]
        weld_transversely(tri, private, donor_panels, source_panels)
    assert tri.size() == 56 * size
    assert tri.vertex(at(tri, (0, 2))).linkEulerChar() == 2 - 6 * size
    return tri, width, offsets


def write_b_mark(tri, width, source):
    axes = [(source + 7, 2), (3 * width, 0)]
    rim = tri.tetrahedron(source + 4).edge(2, 3)
    flags = []
    for cell, corner in axes:
        rail = tri.tetrahedron(cell).edge(0, 2)
        tip = at(tri, (cell, corner))
        (sector,) = [
            (f, j)
            for f, j in angular_faces(rim, tip)
            if any(f.edge(a) == rail for a in range(3))
        ]
        flags.extend(sector)
    first = tri.size()
    assert tri.zeroTwoMove(*flags)
    return first


def cap_pages(tri, width, source, i, *, incoming_a=False):
    """The extra source ghost between B and C supplies the ninth panel."""
    a = 7 * i
    q, d, h = (at(tri, z) for z in ((0, 2), (0, 0), (source, 2)))
    c_bank = tri.tetrahedron(source + 6).triangle(1)
    a_bank = (
        tri.tetrahedron(source + 6).triangle(3)
        if incoming_a
        else tri.tetrahedron(source).triangle(1)
    )
    compress(tri, q, h, d, c_bank.index(), a_bank.index())
    first_mark_cell = write_b_mark(tri, width, source)
    s, t, t_next, g = (
        at(tri, z) for z in ((source + 3, 3), (a + 1, 3), (a + 3, 3), (source + 5, 3))
    )
    records = [
        (source, 1, (h, d, q)),
        (source + 2, 1, (h, d, q)),
        (source + 3, 1, (s, h, q)),
        (source + 3, 2, (s, d, q)),
        (a, 0, (t, h, q)),
        (a + 1, 1, (t, d, q)),
        (a + 3, 0, (t_next, h, q)),
        (source + 5, 1, (g, h, q)),
        (source + 5, 2, (g, d, q)),
    ]
    cap(
        tri,
        [
            triangle_flag(tri.tetrahedron(c).triangle(f), order)
            for c, f, order in records
        ],
        require_sphere=False,
    )
    return first_mark_cell


def return_donor_edge(tri, width, source, i):
    """Separate the three formal H corners, then fold the embedded ten-face disk."""
    a = 7 * i
    flags = [((a - 1) % width, 3)]
    for j in range(4):
        flags.extend(((width + a + j, 2), (a + j, 2)))
    flags.append((a + 4, 1))
    old_h = at(tri, (source, 2))
    h_corners = []
    for cell, f in flags:
        tet = tri.tetrahedron(cell)
        (corner,) = [k for k in range(4) if k != f and tet.vertex(k).index() == old_h]
        h_corners.append((cell, corner))
    for fan in (range(3), range(3, 7), range(7, 10)):
        (current_h,) = {at(tri, h_corners[j]) for j in fan}
        faces = []
        for j in fan:
            cell, facet = flags[j]
            triangle = tri.tetrahedron(cell).triangle(facet)
            others = [
                triangle.vertex(k).index()
                for k in range(3)
                if triangle.vertex(k).index() != current_h
            ]
            assert len(others) == 2 and others[0] != others[1]
            faces.append(triangle_flag(triangle, (*others, current_h)))
        lifted = cap(tri, faces, require_sphere=False)
        for j, (cell, _) in zip(fan, lifted, strict=True):
            flags[j] = cell, 2
    q, d = at(tri, (0, 2)), at(tri, (0, 0))
    fold_bigon(tri, flags, q, d)


def verify(permutation, *, recognise=True):
    tri, width, sources = stock(permutation)
    size = len(sources)
    for i, source in enumerate(sources):
        cap_pages(tri, width, source, i)
        return_donor_edge(tri, width, source, i)
        remaining = size - i - 1
        expected = [2 - 6 * remaining] if remaining else []
        assert (
            sorted(v.linkEulerChar() for v in tri.vertices() if v.isIdeal()) == expected
        )
        assert tri.isValid() and tri.isOrientable() and tri.isConnected()
        assert tri.size() == 56 * size + 68 * (i + 1)
    assert tri.isClosed()
    if recognise:
        simplified = R.Triangulation3(tri)
        simplified.simplify()
        assert simplified.isSphere()
    return tri


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--permutation", type=int, nargs="+")
    parser.add_argument("--size", type=int, default=8)
    parser.add_argument("--seed", type=int, default=13)
    parser.add_argument("--skip-recognition", action="store_true")
    args = parser.parse_args()
    order = args.permutation
    if order is None:
        order = list(range(args.size))
        Random(args.seed).shuffle(order)
    result = verify(order, recognise=not args.skip_recognition)
    result_type = (
        "closed orientable triangulation" if args.skip_recognition else "3-sphere"
    )
    print(f"{order} gives a {result.size()}-tetrahedron {result_type}.")
