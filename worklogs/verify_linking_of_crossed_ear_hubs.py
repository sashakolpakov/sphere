"""Compute linking parities of the four resulting hub rays with the earlier numerical bigons."""

from argparse import ArgumentParser
from itertools import accumulate, combinations

from verify_crossed_ear_portal import (
    cap_word,
    check_numerical_rail,
    prepare_ear,
    residual_disks,
    sphere_chart,
    switch_ears,
)
from verify_printed_pair_on_private_radial_pages import true_edges
from verify_private_axis_radial_print import material
from verify_repeated_radial_splices import R, cycle


def reduce_boundary(chain, pivots):
    while chain:
        column = chain.bit_length() - 1
        if column not in pivots:
            break
        chain ^= pivots[column]
    return chain


def triangle_boundaries_away_from(tri, two_vertices):
    # The full subcomplex on the forbidden vertices must be just the embedded bigon.
    touching = [
        e for e in tri.edges() if {e.vertex(i).index() for i in (0, 1)} <= two_vertices
    ]
    assert len(touching) == 2
    assert all({e.vertex(i).index() for i in (0, 1)} == two_vertices for e in touching)
    pivots = {}
    for face in tri.triangles():
        corners = set(material(face))
        assert not corners <= two_vertices
        if corners & two_vertices:
            continue
        chain = 0
        for i in range(3):
            chain ^= 1 << face.edge(i).index()
        chain = reduce_boundary(chain, pivots)
        if chain:
            pivots[chain.bit_length() - 1] = chain
    return pivots


def hub_rays(tri, names, guards):
    rays = []
    for guard in guards:
        options = []
        for edge in true_edges(tri, names["m"], names["H"]):
            if any(
                emb.simplex().vertex(emb.vertices()[j]).index() == names[guard]
                for emb in edge.embeddings()
                for j in (2, 3)
            ):
                options.append(edge.index())
        (ray,) = options
        rays.append(ray)
    return rays


def verify(gaps):
    n = sum(gaps)
    rim = [f"q{i}" for i in range(n)]
    roots = tuple(accumulate(gaps[:3], initial=0))
    a, b, c, d = roots
    tips = {(r + 1) % n for r in roots}
    reduced = [q for i, q in enumerate(rim) if i not in tips]
    triangles = [(rim[r], rim[r + 1], rim[r + 2]) for r in roots]
    triangles.extend(("H", x, y) for x, y in cycle(reduced))
    tri, names = sphere_chart(rim, triangles)
    assert tri.size() == 6 * n
    pairs = []
    for x, y, path in (
        (a, c, (rim[a], "H", rim[c])),
        (b, d, (rim[b], "H", rim[c], rim[a + 1], rim[a], "H", rim[d])),
    ):
        for z in (x, y):
            names = prepare_ear(tri, names, (rim[z], rim[z + 1], rim[z + 2]))
        tri, names = switch_ears(tri, names, rim[x + 1], rim[y + 1])
        tri, names = cap_word(tri, names, "m", ("middle", *path))
        tri, names = cap_word(tri, names, "t", ("middle", rim[x + 1]))
        pairs.append((x + 1, y + 1))
        assert tri.isValid() and tri.isClosed()
        compact = R.Triangulation3(tri)
        compact.simplify()
        assert compact.isSphere()
        check_numerical_rail(tri, names, n, pairs, pairs[-1])
        residual_disks(tri, names)
        rays = hub_rays(tri, names, [rim[z + 2] for z in roots])
        required_count = 2 * len(pairs)
        assert (
            len(set(rays))
            == required_count
            == len(true_edges(tri, names["m"], names["H"]))
        )
        for pole in "vukt":
            pivots = triangle_boundaries_away_from(
                tri, {names[pole], names[rim[a + 1]]}
            )
            for i, j in combinations(range(4), 2):
                loop = (1 << rays[i]) ^ (1 << rays[j])
                boundary = not reduce_boundary(loop, pivots)
                assert boundary == ((i < 2) == (j < 2))
        print(
            f"{tri.size()} tetrahedra, {required_count} distinct hub rays, "
            "first and second guard intervals agree in all four complements, "
            "and their class differs from that of the third and fourth"
        )


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--gaps", type=int, nargs=4, default=(3, 3, 3, 3))
    args = parser.parse_args()
    assert min(args.gaps) >= 3
    verify(args.gaps)
