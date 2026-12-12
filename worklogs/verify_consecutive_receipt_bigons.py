"""Check the native multi-bigon switch and each resulting matched station."""

from verify_doubled_fan_pair_merger import R, from_cells


def join(t, left, right, vertex_map):
    i, face = left
    j, other_face = right
    assert vertex_map[face] == other_face
    t.tetrahedron(i).join(face, t.tetrahedron(j), R.Perm4(*vertex_map))


def opened_seed(width, sites):
    cells = [
        (a, b, site, (site + 1) % width)
        for a, b in ((-3, -2), (-2, -1), (-1, -3))
        for site in range(width)
    ]
    t = from_cells(cells)
    for site in (0, *sites):
        t.tetrahedron(site).unjoin(3)
    assert t.isBall()
    return t


def add_flipped_pair(t, width, bases, sites):
    eye = t.size()
    t.newTetrahedra(3)
    for offset, base, site in zip((0, 1), bases, sites, strict=True):
        ear = eye + offset
        # Ear corners (w-,w+,V,tip). The native bank has corners (V,w,i,i+1).
        join(t, (ear, 1), (base + (site - 1) % width, 2), (1, 2, 0, 3))
        join(t, (ear, 0), (base + site, 3), (3, 1, 0, 2))
    join(t, (eye, 3), (eye + 1, 3), (0, 1, 2, 3))
    join(t, (eye, 2), (eye + 2, 3), (0, 1, 3, 2))
    join(t, (eye + 1, 2), (eye + 2, 2), (0, 1, 2, 3))
    join(t, (eye + 2, 0), (eye + 2, 1), (1, 0, 2, 3))
    return eye


def welded_pair(width, a, b):
    t = opened_seed(width, a)
    base = t.size()
    t.insertTriangulation(opened_seed(width, b))
    for chamber, face in ((width - 1, 2), (0, 3)):
        join(t, (chamber, face), (base + chamber, face), (0, 1, 2, 3))
    ears = [
        add_flipped_pair(t, width, (0, base), tips)
        for tips in zip(a, b, strict=True)
    ]
    assert t.isSphere() and t.size() == 6 * width + 3 * len(a)
    return t, ears


def check(width, a, b, c, d):
    left, first = welded_pair(width, a, b)
    right, second = welded_pair(width, c, d)
    shift = left.size()
    for t, ears in ((left, first), (right, second)):
        for ear in ears:
            for face in (2, 3):
                t.tetrahedron(ear).unjoin(face)
        assert t.isBall() and t.countBoundaryTriangles() == 4 * len(ears)
    left.insertTriangulation(right)
    for one, two in zip(first, second, strict=True):
        two += shift
        for source, other in ((one, two), (two, one)):
            join(left, (source, 3), (other + 1, 3), (0, 1, 2, 3))
            join(left, (source, 2), (other + 2, 3), (0, 1, 3, 2))
    assert left.isSphere() and left.size() == 2 * shift

    def station(base, site):
        return left.tetrahedron(base + width + site).vertex(2).index()

    owners = (0, 3 * width, shift, shift + 3 * width)
    seed_paths = [station(base, i) for base in owners for i in range(1, width)]
    assert len(set(seed_paths)) == len(seed_paths)
    for pos, (one, two) in enumerate(zip(first, second, strict=True)):
        for middle, from_base, from_sites, to_base, to_sites in (
            (one + 2, owners[2], c, owners[1], b),
            (shift + two + 2, owners[0], a, owners[3], d),
        ):
            t = left.tetrahedron(middle)
            assert t.vertex(2).index() == station(from_base, from_sites[pos])
            assert t.vertex(3).index() == station(to_base, to_sites[pos])
            assert t.edge(R.Edge3.edgeNumber[2][3]).degree() == 1
    print(f"{len(a)} switched pairs per donor, {left.size()} tetrahedra")


if __name__ == "__main__":
    check(5, [1], [3], [2], [4])
    check(7, [1, 2, 5], [2, 4, 6], [1, 4, 6], [2, 3, 5])
    check(9, [1, 2, 5, 7, 8], [1, 3, 4, 6, 8], [2, 3, 5, 6, 7], [1, 2, 3, 7, 8])
