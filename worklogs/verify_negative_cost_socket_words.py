"""Extract native terminal sockets and recover variable-size cyclic words after two arches."""

from random import Random

from verify_independent_face_port_geometry import boundary_edges, join_ports, new_port
from verify_mixed_size_arch_stars import make_star
from verify_one_vertex_face_port_return import (
    IDENTITY,
    ORDERS,
    Example3,
    Perm4,
    Triangulation3,
    plant_arch,
    strip_arch,
)


def fixed_join(host, cap, twist):
    left = Triangulation3(host)
    right = Triangulation3(cap)
    host_port = new_port(left, (0, IDENTITY))
    i, frame = new_port(right, (0, IDENTITY))
    cap_port = left.size() + i, frame
    left.insertTriangulation(right)
    first, second = join_ports(left, host_port, cap_port, twist)
    v, u, a, _ = host_port[1]
    plant_arch(left, (left.tetrahedron(first[0]), first[1]), (v, u))
    plant_arch(left, (left.tetrahedron(second[0]), second[1]), (v, a))
    assert left.isSphere() and left.countVertices() == 1
    return left


def extract(host, cap, twist, rng, fixed=False):
    if fixed:
        tri = fixed_join(host, cap, twist)
    else:
        tri, _, _ = make_star(host, [cap], rng, twist)
    offset = host.size() + 4
    cap_ids = set(range(offset, offset + cap.size()))
    exposed = []
    for i in cap_ids:
        tet = tri.tetrahedron(i)
        for f in IDENTITY:
            if tet.adjacentTetrahedron(f).index() not in cap_ids:
                exposed.append((i, f))
    if fixed:
        assert (offset, 3) in exposed
        exposed.remove((offset, 3))
        exposed.insert(0, (offset, 3))
    (i, f), (j, g) = exposed
    corners = [a for a in IDENTITY if a != f]
    if not fixed:
        rng.shuffle(corners)
    old = cap.tetrahedron(i - offset)
    p = old.adjacentGluing(f)
    assert old.adjacentTetrahedron(f).index() == j - offset and p[f] == g
    banks = []
    for k, facet, frame in (
        (i, f, tuple(corners) + (f,)),
        (j, g, tuple(p[a] for a in corners) + (g,)),
    ):
        tet = tri.tetrahedron(k)
        q = tet.adjacentGluing(facet)
        banks.append((tet.adjacentTetrahedron(facet), tuple(q[a] for a in frame)))
    source_size = tri.size()
    for k in sorted(cap_ids, reverse=True):
        tri.removeTetrahedronAt(k)
    assert tri.isBall() and tri.size() == source_size - cap.size()
    assert tri.countVertices() == 3 and all(v.isBoundary() for v in tri.vertices())
    rim = boundary_edges(banks[0][0], banks[0][1][:3])
    assert len(rim) == 3
    matches = set()
    for face in tri.triangles():
        emb = face.embedding(0)
        front = [a for a in IDENTITY if a != emb.face()]
        if boundary_edges(emb.simplex(), front) == rim:
            matches.add(face.index())
    assert matches == {tet.triangle(frame[3]).index() for tet, frame in banks}
    return tri, [(tet.index(), frame) for tet, frame in banks]


def assemble(payloads):
    tri = Triangulation3()
    banks = []
    for payload, pair in payloads:
        offset = tri.size()
        tri.insertTriangulation(payload)
        banks.append([(offset + i, f) for i, f in pair])
    for (_, (i, a)), ((j, b), _) in zip(banks, banks[1:] + banks[:1], strict=True):
        p = Perm4(*(b[a.index(c)] for c in IDENTITY))
        tri.tetrahedron(i).join(a[3], tri.tetrahedron(j), p)
    size = sum(p.size() for p, _ in payloads)
    assert tri.size() == size and tri.isSphere() and tri.countVertices() == 3
    signature = tri.isoSig()
    i, frame = banks[0][0]
    j, other = banks[0][1]
    # The two ends of the first piece are different physical seams.
    arches = [
        plant_arch(tri, (tri.tetrahedron(i), frame[3]), (frame[0], frame[1])),
        plant_arch(tri, (tri.tetrahedron(j), other[3]), (other[0], other[2])),
    ]
    assert tri.size() == size + 2 and tri.countVertices() == 1 and tri.isSphere()
    iso = tri.randomiseLabelling(False)
    first = tri.tetrahedron(iso.simpImage(i))
    frame = tuple(iso.facetPerm(i)[a] for a in frame)
    for k in sorted([iso.simpImage(k) for k in arches], reverse=True):
        strip_arch(tri, k)
    assert tri.isoSig() == signature
    rim = boundary_edges(first, frame[:3])
    sides = {}
    for tet in tri.tetrahedra():
        for f in IDENTITY:
            if boundary_edges(tet, [a for a in IDENTITY if a != f]) == rim:
                sides[tet.index(), f] = (
                    tet.adjacentTetrahedron(f).index(),
                    tet.adjacentFacet(f),
                )
    assert len(sides) == 2 * len(payloads)
    for bank, partner in sides.items():
        if bank < partner:
            tri.tetrahedron(bank[0]).unjoin(bank[1])
    known = {}
    for bank in sides:
        part = tri.tetrahedron(bank[0]).component()
        known.setdefault(part.index(), []).append(bank)
    initial = current = (first.index(), frame[3])
    decoded = []
    for _ in payloads:
        part = tri.tetrahedron(current[0]).component()
        decoded.append(part.size())
        left, right = known[part.index()]
        current = sides[right if current == left else left]
    assert current == initial and decoded == [p.size() for p, _ in payloads]


def main():
    rng = Random(1380)
    tiny = Example3.threeSphere()
    two = Example3.bingsHouse()
    four = Triangulation3.fromIsoSig("eLAkabcddbcgaf")
    for twist in ORDERS:
        first, fa = extract(two, tiny, twist, rng, fixed=True)
        other, fb = extract(two, four, twist, rng, fixed=True)
        assert first.isoSig() == other.isoSig()
        assert any(
            all(
                iso.simpImage(i) == j
                and tuple(iso.facetPerm(i)[a] for a in frame) == target
                for (i, frame), (j, target) in zip(fa, fb, strict=True)
            )
            for iso in first.findAllIsomorphisms(other)
        )
    print(
        "One- and four-tetrahedron caps gave identical bank- and rim-framed exterior balls in six fixed charts."
    )
    for cap in (tiny, four):
        payloads = [
            extract(body, cap, twist, rng)
            for body, twist in zip([tiny, two, four] * 2, ORDERS, strict=True)
        ]
        for k in (2, 3, 6):
            assemble(payloads[:k])
    print("Twelve genuine socket exteriors were balls with exactly two rim faces.")
    print(
        "Six unequal-size cyclic words of lengths 2, 3 and 6 returned to one vertex and decoded."
    )


if __name__ == "__main__":
    main()
