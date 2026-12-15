"""Print a prescribed matching on distinct compact edges, away from the ideal vertex."""

from argparse import ArgumentParser
from random import Random

from verify_bulk_permutation_edge_registers import cyclic
from verify_coidentifying_cohort_tips import between, panel, weld_transversely
from verify_single_rail_path_writes import polygon_stock
from verify_two_active_rails_with_named_stations import angular_faces
from verify_two_choice_meridian_splice import at


def axis_tips(edge):
    return [
        em.simplex().vertex(em.vertices()[2]).index()
        for em in edge.embeddings()
    ]


def read(tri, width, perm):
    n = len(perm)
    off = 4 * width
    h, d = at(tri, (0, 2)), at(tri, (0, 3))
    source_axis = tri.tetrahedron(width).edge(0, 2)
    target_axis = tri.tetrahedron(off + 3 * width).edge(0, 2)
    source = [v for v in axis_tips(source_axis) if v != d]
    target = [v for v in axis_tips(target_axis) if v != h]
    named_source = [at(tri, (2 * i + 1, 3)) for i in range(n)]
    named_target = [at(tri, (off + 2 * j + 1, 3)) for j in range(n)]
    assert cyclic(source) == cyclic(named_source)
    assert cyclic(target) == cyclic(named_target)
    assert len(set(source + target)) == 2 * n
    for i, s in enumerate(named_source):
        neighbours = {
            v for v in named_target if between(tri, s, v)
        }
        assert neighbours == {named_target[perm[i]]}


def verify(perm, recognise=False):
    n = len(perm)
    assert n >= 3 and sorted(perm) == list(range(n))
    width = 2 * n
    tri, donor = polygon_stock(width), polygon_stock(width)
    off = tri.size()
    host = [panel(tri, (0, 0), (0, 2), (2 * i, 3)) for i in range(n)]
    other = [panel(donor, (0, 2), (2 * j, 3), (0, 0)) for j in perm]
    weld_transversely(tri, donor, host, other)
    q = at(tri, (0, 0))

    for i, j in enumerate(perm):
        rim = tri.tetrahedron(2 * i).edge(2, 3)
        s = at(tri, (2 * i + 1, 3))
        t = at(tri, (off + 2 * j + 1, 3))
        (first, a), = angular_faces(rim, s)
        (second, b), = angular_faces(rim, t)
        assert not between(tri, s, t)
        before = tri.size()
        assert tri.zeroTwoMove(first, a, second, b)
        assert all(
            tri.tetrahedron(k).vertex(c).index() != q
            for k in (before, before + 1) for c in range(4)
        )
        chord, = between(tri, s, t)
        assert chord.degree() == 2

    assert tri.size() == 18 * n
    assert tri.isValid() and tri.isConnected() and tri.isOrientable()
    assert sum(v.isIdeal() for v in tri.vertices()) == 1
    assert tri.vertex(q).linkEulerChar() == 4 - 2 * n
    assert tri.homology().rank() == n - 1
    if recognise:
        assert tri.recogniseHandlebody() == n - 1
    read(tri, width, perm)
    return tri


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("n", type=int, nargs="?", default=8)
    parser.add_argument("--seed", type=int, default=17)
    parser.add_argument("--recognise", action="store_true")
    args = parser.parse_args()
    permutation = list(range(args.n))
    Random(args.seed).shuffle(permutation)
    table = verify(permutation, args.recognise)
    print(f"{table.size()} tetrahedra, genus {args.n - 1}, recovered {permutation}")
