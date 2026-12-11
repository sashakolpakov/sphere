"""Extract native terminal sockets and recover variable-size cyclic words after two arches."""

from itertools import combinations, permutations
from random import Random

from verify_independent_face_port_geometry import (
    boundary_edges,
    join_ports,
    new_port,
    open_port,
)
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


def fixed_join(host, cap, twist, roles, assigned):
    left = Triangulation3(host)
    right = Triangulation3(cap)
    host_port = new_port(left, (0, IDENTITY))
    i, frame = new_port(right, (0, tuple(roles) + (3,)))
    cap_port = left.size() + i, frame
    left.insertTriangulation(right)
    first, second = join_ports(left, host_port, cap_port, twist)
    for (i, f), (x, y) in zip((first, second), assigned, strict=True):
        plant_arch(left, (left.tetrahedron(i), f), (host_port[1][x], host_port[1][y]))
    assert left.isSphere() and left.countVertices() == 1
    return left


def extract(
    host, cap, twist, rng, fixed=False, roles=(0, 1, 2), assigned=((0, 1), (0, 2))
):
    if fixed:
        tri = fixed_join(host, cap, twist, roles, assigned)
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


def framed_ball_key(tri, banks):
    start, initial = banks[0]
    frames = {start: initial}
    rank = {start: 0}
    order = [start]
    records = []
    for i in order:
        tet = tri.tetrahedron(i)
        frame = frames[i]
        for f in frame:
            near = tet.adjacentTetrahedron(f)
            if near is None:
                records.append((-1, ()))
                continue
            j = near.index()
            q = tet.adjacentGluing(f)
            target = tuple(q[a] for a in frame)
            if j not in rank:
                rank[j] = len(order)
                order.append(j)
                frames[j] = target
            records.append((rank[j], tuple(frames[j].index(a) for a in target)))
    far, last = banks[1]
    return tuple(records), rank[far], tuple(frames[far].index(a) for a in last)


def direct_exterior(host, order):
    tri = Triangulation3(host)
    banks = open_port(tri, new_port(tri, (0, IDENTITY)))
    framed = [(i, tuple(frame[a] for a in order) + (frame[3],)) for i, frame in banks]
    assert tri.size() == host.size() + 4 and tri.isBall()
    return tri, framed


def assemble(payloads, positions, choices):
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
    arches = []
    for location, (x, y) in zip(positions, choices, strict=True):
        j, selected = banks[location][0]
        arches.append(
            plant_arch(
                tri, (tri.tetrahedron(j), selected[3]), (selected[x], selected[y])
            )
        )
    assert tri.size() == size + 2 and tri.countVertices() == 1 and tri.isSphere()
    iso = tri.randomiseLabelling(False)
    first = tri.tetrahedron(iso.simpImage(i))
    frame = tuple(iso.facetPerm(i)[a] for a in frame)
    collapsed = boundary_edges(first, frame[:3])
    assert len(collapsed) == 1
    (rim_id,) = collapsed
    merged = tri.edge(rim_id)
    assert merged.degree() == 8 * len(payloads) + 10
    multiplicities = {}
    for emb in merged.embeddings():
        chamber = emb.simplex().index()
        multiplicities[chamber] = multiplicities.get(chamber, 0) + 1
    found = [chamber for chamber, count in multiplicities.items() if count == 5]
    assert set(found) == {iso.simpImage(k) for k in arches}
    descriptions = []
    for chamber in found:
        tet = tri.tetrahedron(chamber)
        outside = [f for f in IDENTITY if tet.adjacentTetrahedron(f) != tet]
        assigned = [v for v in IDENTITY if v not in outside]
        bank = outside[0]
        neighbour = tet.adjacentTetrahedron(bank)
        gluing = tet.adjacentGluing(bank)
        descriptions.append((neighbour, gluing[bank], [gluing[v] for v in assigned]))
    for chamber in sorted(found, reverse=True):
        strip_arch(tri, chamber)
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
    rim_names = {first.vertex(frame[index]).index(): index for index in range(3)}
    decoded_arches = {}
    for tet, f, corners in descriptions:
        seam = frozenset(((tet.index(), f), sides[tet.index(), f]))
        decoded_arches[seam] = tuple(
            sorted(rim_names[tet.vertex(c).index()] for c in corners)
        )
    for bank, partner in sides.items():
        if bank < partner:
            tri.tetrahedron(bank[0]).unjoin(bank[1])
    known = {}
    for bank in sides:
        part = tri.tetrahedron(bank[0]).component()
        known.setdefault(part.index(), []).append(bank)
    initial = current = (first.index(), frame[3])
    decoded = []
    read_choices = {}
    for index in range(len(payloads)):
        seam = frozenset((current, sides[current]))
        if seam in decoded_arches:
            read_choices[index] = decoded_arches[seam]
        part = tri.tetrahedron(current[0]).component()
        decoded.append(part.size())
        left, right = known[part.index()]
        current = sides[right if current == left else left]
    assert current == initial and decoded == [p.size() for p, _ in payloads]
    assert read_choices == dict(zip(positions, choices, strict=True))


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
    keys = set()
    for roles in ORDERS:
        for twist in ORDERS:
            for assigned in permutations(combinations(range(3), 2), 2):
                exterior = extract(
                    two, tiny, twist, rng, fixed=True, roles=roles, assigned=assigned
                )
                keys.add(framed_ball_key(*exterior))
    print(
        f"{len(keys)} distinct framed balls from all 216 local charts of one fixed host flag."
    )
    assert len(keys) == 216
    for cap in (tiny, four):
        payloads = [
            extract(body, cap, twist, rng)
            for body, twist in zip([tiny, two, four] * 2, ORDERS, strict=True)
        ]
        for k in (2, 3, 6):
            for positions in combinations(range(k), 2):
                for choices in permutations(combinations(range(3), 2), 2):
                    assemble(payloads[:k], positions, choices)
    print("Twelve genuine socket exteriors were balls with exactly two rim faces.")
    print(
        "228 one-vertex cyclic word returns recovered both positions and both edge assignments from one flag."
    )
    direct = [
        direct_exterior(body, order)
        for body, order in zip([tiny, two, four] * 2, ORDERS, strict=True)
    ]
    for k in (2, 3, 6):
        for positions in combinations(range(k), 2):
            for choices in permutations(combinations(range(3), 2), 2):
                assemble(direct[:k], positions, choices)
    print("114 additional inversions passed on four-tetrahedron slit preparations.")


if __name__ == "__main__":
    main()
