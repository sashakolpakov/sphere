"""Decode zero-cost cyclic dunce-face gluings of arbitrary three-cell-prepared spheres."""

from itertools import permutations, product
from random import Random

from regina import engine as R
from verify_pillow_slit_words import IDENTITY, from_key, key

IDENT = R.Perm4()
CHAIN = R.Perm4(1, 0, 2, 3)
FOLD = R.Perm4(0, 1, 3, 2)
# Both send outgoing apex 1 to incoming repeated corner 2.
SEAMS = (R.Perm4(1, 2, 3, 0), R.Perm4(1, 2, 0, 3))


def prepare(raw):
    donor = from_key(raw)
    size = donor.size()
    near = donor.tetrahedron(0)
    far, phi = near.adjacentTetrahedron(3), near.adjacentGluing(3)
    near.unjoin(3)
    a, b, c = donor.newTetrahedra(3)
    a.join(0, b, CHAIN)
    b.join(0, c, CHAIN)
    for end in (a, c):
        end.join(2, end, FOLD)
    # B2 points to the flagged raw bank, using original chart (0,1,3,2).
    b.join(2, near, FOLD)
    b.join(3, far, phi)
    assert donor.isBall() and donor.countBoundaryTriangles() == 2
    return donor, size


def encode(raws, bits, root_order):
    assert len(raws) == len(bits) and sum(bits) % 2 == 0
    sewn = R.Triangulation3()
    ends = []
    for raw in raws:
        atom, a = prepare(raw)
        ends.append((sewn.size() + a, sewn.size() + a + 2))
        sewn.insertTriangulation(atom)
    for (_, c), (a, _), bit in zip(ends, ends[1:] + ends[:1], bits, strict=True):
        sewn.tetrahedron(c).join(0, sewn.tetrahedron(a), SEAMS[bit])
    return sewn, ends[0][0], root_order


def apex(tet, facet):
    corners = [a for a in range(4) if a != facet]
    ids = [tet.vertex(a).index() for a in corners]
    return next(a for a, v in zip(corners, ids) if ids.count(v) == 1)


def coords(mapping, frame):
    return tuple(mapping[a] for a in frame)


def decode(tri, root, root_frame):
    rooted = tri.tetrahedron(root)
    seams = [i for i in range(4) if rooted.triangle(i).triangleType() == R.TriangleType.DunceHat]
    assert len(seams) == 1
    f = seams[0]
    edge = rooted.triangle(f).edge(0)
    pivots = {}
    for face in tri.triangles():
        if not all(face.edge(i) == edge for i in range(3)):
            continue
        assert face.triangleType() == R.TriangleType.DunceHat
        (s, t), (u, v) = [(b.simplex().index(), b.face()) for b in face.embeddings()]
        tri_s = tri.tetrahedron(s)
        pivots[s, t] = (u, v, tri_s.adjacentGluing(t))
        pivots[u, v] = (s, t, tri_s.adjacentGluing(t).inverse())
    for (s, t), (u, v, _) in pivots.items():
        if (s, t) < (u, v):
            tri.tetrahedron(s).unjoin(t)

    component_ports = {}
    for s, t in pivots:
        tet = tri.tetrahedron(s)
        component_ports.setdefault(tet.component().index(), []).append((s, t))
    side_partner = {}
    for p, q in component_ports.values():
        side_partner[p], side_partner[q] = q, p
    start = entry = root, f
    letters, bits = [], []
    root_order = None
    while True:
        a, incoming = tri.tetrahedron(entry[0]), entry[1]
        c_id, outgoing = side_partner[entry]
        c = tri.tetrahedron(c_id)
        prev, prev_face, back = pivots[entry]
        # A receives corner 2 from the other side's physically distinct apex.
        ax = apex(a, incoming)
        ay = back.inverse()[apex(tri.tetrahedron(prev), prev_face)]
        az = next(i for i in range(4) if i not in (ax, ay, incoming))
        a_frame = (ax, incoming, ay, az)
        if root_order is None:
            root_order = tuple(a_frame.index(v) for v in root_frame)
        b = a.adjacentTetrahedron(ax)
        first = a.adjacentGluing(ax)
        b_frame = coords(first, (a_frame[1], a_frame[0], a_frame[2], a_frame[3]))
        assert b.adjacentTetrahedron(b_frame[0]) == c
        second = b.adjacentGluing(b_frame[0])
        c_frame = coords(second, (b_frame[1], b_frame[0], b_frame[2], b_frame[3]))
        assert c_frame[0] == outgoing and c_frame[1] == apex(c, outgoing)
        next_a, next_port, seam = pivots[c_id, outgoing]
        bit = int(seam[c_frame[2]] == apex(tri.tetrahedron(next_a), next_port))
        bits.append(bit)
        near, far = b.adjacentTetrahedron(b_frame[2]), b.adjacentTetrahedron(b_frame[3])
        left, right = b.adjacentGluing(b_frame[2]), b.adjacentGluing(b_frame[3])
        old_frame = coords(left, (b_frame[0], b_frame[1], b_frame[3], b_frame[2]))
        far_frame = coords(right, b_frame)
        b.unjoin(b_frame[2])
        b.unjoin(b_frame[3])
        close = R.Perm4(*(far_frame[old_frame.index(i)] for i in range(4)))
        near.join(old_frame[3], far, close)
        letters.append(key(tri, near.index(), old_frame))
        entry = next_a, next_port
        if entry == start:
            break
    assert len(letters) == len(component_ports)
    return letters, bits, root_order


def main():
    folded = R.Example3.threeSphere()
    stock = {}
    for tri in (folded, R.Example3.bingsHouse(), R.Example3.sphere(), R.Example3.simplicialSphere()):
        for tet in tri.tetrahedra():
            for frame in permutations(IDENTITY):
                stock.setdefault(key(tri, tet.index(), frame), tri.countVertices())
    donors = list(stock)
    clean_keys = set()
    for raw in donors:
        ball, entry = prepare(raw)
        faces = [face for face in ball.triangles() if face.isBoundary()]
        rim_edges = {face.edge(j).index() for face in faces for j in range(3)}
        assert len(rim_edges) == 3 and all(
            f.isBoundary() or any(f.edge(j).index() not in rim_edges for j in range(3))
            for f in ball.triangles())
        assert apex(ball.tetrahedron(entry), 1) == 0
        signature = ball.isoSig()
        standard = R.Triangulation3.fromIsoSig(signature)
        frame = (0, 2, 3, 1)
        flag = min((p.simpImage(entry), coords(p.facetPerm(entry), frame))
                   for p in ball.findAllIsomorphisms(standard))
        clean_keys.add((signature, flag))
    assert len(clean_keys) == len(donors)
    rng = Random(128)
    roots = tuple(permutations(IDENTITY))
    fixtures = [([donor], [0], root) for donor in donors for root in roots]
    for size in range(2, 6):
        for pre in product(range(2), repeat=size - 1):
            bits = [*pre, sum(pre) % 2]
            inputs = [rng.choice(donors) for _ in range(size)]
            fixtures.extend((inputs, bits, root) for root in roots)
    for inputs, bits, root in fixtures:
        tri, start, frame = encode(inputs, bits, root)
        assert tri.isValid() and tri.isClosed() and tri.isSphere()
        assert tri.size() == sum(len(raw) // 4 + 3 for raw in inputs)
        assert tri.countVertices() == 1 + sum(stock[raw] - 1 for raw in inputs)
        p = tri.randomiseLabelling(False)
        actual = decode(tri, p.simpImage(start), coords(p.facetPerm(start), frame))
        assert actual == (inputs, bits, root)
    print(f"{len(clean_keys)} distinct clean folded-ball images; "
          f"{len(fixtures)} complete sphere-word round trips.")


if __name__ == "__main__":
    main()
