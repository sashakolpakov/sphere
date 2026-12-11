"""Close a chain along one physical edge and recover it after a random relabelling."""

from collections import defaultdict
from itertools import combinations
from random import Random

from regina import engine as R

from verify_independent_face_port_geometry import IDENTITY, Perm4, Triangulation3, join_ports
from verify_stellar_slit_words import Example3


def cuts(table):
    adjacency = [[] for _ in table.tetrahedra()]
    edges = []
    for face in table.triangles():
        i, j = (e.simplex().index() for e in face.embeddings())
        if i != j:
            edges.append(face.index())
            adjacency[i].append((j, face.index()))
            adjacency[j].append((i, face.index()))
    result = set()
    for first, second in combinations(edges, 2):
        seen, stack = {0}, [0]
        while stack:
            for other, edge in adjacency[stack.pop()]:
                if edge not in (first, second) and other not in seen:
                    seen.add(other)
                    stack.append(other)
        if len(seen) != len(adjacency):
            result.add(frozenset((first, second)))
    return result


def framed_port(face, edge, offset, rng):
    bank = face.embedding(rng.randrange(2))
    tet, opposite = bank.simplex(), bank.face()
    a, b = next((u, v) for u, v in combinations(IDENTITY, 2)
                if opposite not in (u, v) and tet.edge(R.Edge3.edgeNumber[u][v]) == edge)
    if rng.randrange(2):
        a, b = b, a
    c = next(v for v in IDENTITY if v not in (a, b, opposite))
    return offset + tet.index(), (a, b, c, opposite)


def terminal(table, port):
    i, frame = port
    tet = table.tetrahedron(i)
    face = tet.triangle(frame[3])
    edge = tet.edge(R.Edge3.edgeNumber[frame[0]][frame[1]])
    local = next(j for j in range(3) if face.edge(j) == edge)
    return face, local


def split_back(table, pairs):
    boundaries = []
    neighbours = defaultdict(list)
    for pair in pairs:
        occurrences = []
        for index in sorted(pair):
            for emb in table.triangle(index).embeddings():
                tet, f = emb.simplex(), emb.face()
                ordered = sorted((v for v in IDENTITY if v != f),
                                 key=lambda v: tet.vertex(v).index())
                occurrences.append((tet, (*ordered, f)))
        boundaries.append(occurrences)
    for occurrences in boundaries:
        for tet, frame in occurrences[::2]:
            tet.unjoin(frame[3])
    for occurrences in boundaries:
        sides = defaultdict(list)
        for tet, frame in occurrences:
            sides[tet.component().index()].append((tet, frame))
        assert sorted(map(len, sides.values())) == [2, 2]
        left, right = sides
        neighbours[left].append(right)
        neighbours[right].append(left)
        for (t, p), (s, q) in sides.values():
            t.join(p[3], s, Perm4(*q) * Perm4(*p).inverse())
    signatures = [piece.isoSig() for piece in table.triangulateComponents()]
    if not neighbours:
        return signatures
    assert sorted(map(len, neighbours.values())) == [1, 1] + [2] * (len(signatures) - 2)
    previous = None
    current = next(i for i, adjacent in neighbours.items() if len(adjacent) == 1)
    ordered = []
    while current is not None:
        ordered.append(signatures[current])
        previous, current = current, next((i for i in neighbours[current] if i != previous), None)
    return ordered


def check(length, rng):
    table = Triangulation3()
    first = previous = None
    signatures = []
    expected = []
    for k in range(length):
        block = Example3.simplicialSphere()
        for _ in range(k % 3):
            assert block.pachner(rng.choice(list(block.tetrahedra())))
        assert not cuts(block)
        signatures.append(block.isoSig())
        edge = max(block.edges(), key=lambda e: e.degree())
        faces = [f for f in block.triangles() if any(f.edge(j) == edge for j in range(3))]
        entry, exit_port = [framed_port(f, edge, table.size(), rng) for f in rng.sample(faces, 2)]
        table.insertTriangulation(block)
        if k:
            expected.append(join_ports(table, previous, entry, (0, 1, 2)))
        else:
            first = entry
        previous = exit_port
    ends = [terminal(table, port) for port in (first, previous)]
    assert ends[0][0].edge(ends[0][1]) == ends[1][0].edge(ends[1][1])
    expected_ids = {frozenset(table.tetrahedron(i).triangle(f).index() for i, f in seam)
                    for seam in expected}
    assert cuts(table) == expected_ids and table.isSphere()
    chain_key = table.isoSig()
    banks = [{(b.simplex().index(), b.face()) for b in face.embeddings()} for face, _ in ends]
    old_size = table.size()
    assert table.move02(*ends[0], *ends[1])
    assert table.size() == old_size + 2 and table.isSphere() and not cuts(table)
    for i in (old_size, old_size + 1):
        tet = table.tetrahedron(i)
        neighbours = [(tet.adjacentTetrahedron(f).index(), tet.adjacentFacet(f)) for f in IDENTITY]
        assert sum(j == 2 * old_size + 1 - i for j, _ in neighbours) == 2
        assert all(len(set(neighbours) & endpoints) == 1 for endpoints in banks)
    tet = table.tetrahedron(old_size)
    local = next(j for j in range(6) if tet.edge(j).degree() == 2 and
                 {e.simplex().index() for e in tet.edge(j).embeddings()} == {old_size, old_size + 1})
    a, b = R.Edge3.edgeVertex[local]
    iso = table.randomiseLabelling(False)
    newtet = table.tetrahedron(iso.simpImage(old_size))
    perm = iso.facetPerm(old_size)
    marked = newtet.edge(R.Edge3.edgeNumber[perm[a]][perm[b]])
    assert table.move20(marked) and table.isoSig() == chain_key
    found = cuts(table)
    assert len(found) == length - 1
    assert split_back(table, found) in (signatures, signatures[::-1])
    return old_size + 2


def physical_edge(table, port):
    i, p = port
    return table.tetrahedron(i).edge(R.Edge3.edgeNumber[p[0]][p[1]])


def remove_folded_donor(table, root, expected):
    # An original host face can have three equal vertices. Compute the missing
    # host corner map from its two old seam transports and the OPEN donor rims.
    seam = min(cuts(table), key=lambda pair: tuple(sorted(pair)))
    records = []
    for index in seam:
        face = table.triangle(index)
        near, far = list(face.embeddings())
        p, q = near.vertices(), far.vertices()
        records.append([(near.simplex(), p), (far.simplex(), q)])
    for ((tet, p), _) in records:
        tet.unjoin(p[3])
    part = root.component().index()
    for sides in records:
        sides.sort(key=lambda bank: bank[0].component().index() == part)
    ((a, u), (h, p)), ((b, v), (k, q)) = records
    assert a.component().index() != part and b.component().index() != part
    assert h.component().index() == part and k.component().index() == part
    old = [a.vertex(u[j]).index() for j in range(3)]
    new = [b.vertex(v[j]).index() for j in range(3)]
    assert len(set(old)) == 3 and set(old) == set(new)
    match = R.Perm4(*(new.index(x) for x in old), 3)
    a.join(u[3], b, v * match * u.inverse())
    h.join(p[3], k, q * match * p.inverse())
    pieces = table.triangulateComponents()
    assert pieces[1 - part].isoSig() == expected
    indices = [tet.index() for tet in table.tetrahedra() if tet.component().index() != part]
    for i in reversed(indices):
        table.removeTetrahedronAt(i)


def folded_bulk(count, rng):
    table = Triangulation3.fromIsoSig("eLPkbcdddacvow")
    donor = Triangulation3.fromIsoSig("eLPkbcdddacbff")
    assert (table.countVertices(), donor.countVertices()) == (1, 3)
    assert table.isSphere() and donor.isSphere() and not cuts(table) and not cuts(donor)
    root = table.tetrahedron(0)
    original = table.isoSig()
    donor_key = donor.isoSig()
    incoming, outgoing = [framed_port(donor.triangle(f), donor.edge(3), 0, rng) for f in (0, 5)]
    long_edge = max(table.edges(), key=lambda e: e.degree())
    positions = [(e.simplex().index(), tuple(e.vertices()[j] for j in IDENTITY))
                 for e in long_edge.embeddings()]
    unique = {}
    for i, p in positions:
        unique.setdefault(table.tetrahedron(i).triangle(p[3]).index(), (i, p))
    ports = list(unique.values())
    assert count <= len(ports)
    ports = ports[:count]
    first_exit = None
    history = []
    for pos, target in enumerate(ports):
        active = physical_edge(table, target)
        assert all(physical_edge(table, p) == active for p in ports[pos:])
        offset = table.size()
        table.insertTriangulation(donor)
        join_ports(table, target, (offset + incoming[0], incoming[1]), (0, 1, 2))
        tip = offset + outgoing[0], outgoing[1]
        assert table.countVertices() == 1
        if pos == 0:
            first_exit = tip
            continue
        old_gate = first_exit
        assert physical_edge(table, old_gate) == physical_edge(table, tip)
        assert len(cuts(table)) == (2 if pos == 1 else 1)
        before = table.isoSig()
        old_size = table.size()
        bank, f = tip[0], tip[1][3]
        donor_banks = {(bank, f), (table.tetrahedron(bank).adjacentTetrahedron(f).index(),
                                  table.tetrahedron(bank).adjacentFacet(f))}
        assert table.move02(*terminal(table, old_gate), *terminal(table, tip))
        assert table.countVertices() == 1 and table.isSphere() and not cuts(table)
        central_tet = table.tetrahedron(old_size)
        central = next(j for j in range(6) if central_tet.edge(j).degree() == 2 and
                       {e.simplex().index() for e in central_tet.edge(j).embeddings()}
                       == {old_size, old_size + 1})
        history.append((before, table.isoSig(), (central_tet, central)))
        if pos + 1 == count:
            continue
        unspent = physical_edge(table, ports[pos + 1])
        assert all(physical_edge(table, p) == unspent for p in ports[pos + 1:])
        gates = []
        for i in (old_size, old_size + 1):
            tet = table.tetrahedron(i)
            for f in IDENTITY:
                if (tet.adjacentTetrahedron(f).index(), tet.adjacentFacet(f)) in donor_banks:
                    face = tet.triangle(f)
                    if any(face.edge(j) == unspent for j in range(3)):
                        a, b = next((a, b) for a, b in combinations(IDENTITY, 2)
                                    if f not in (a, b) and tet.edge(R.Edge3.edgeNumber[a][b]) == unspent)
                        c = next(v for v in IDENTITY if v not in (a, b, f))
                        gates.append((i, (a, b, c, f)))
        first_exit, = gates
    final_size = table.size()
    assert final_size == 4 + count * donor.size() + 2 * (count - 1)
    for j in reversed(range(len(history))):
        before, after, (tet, local) = history[j]
        assert table.isoSig() == after
        marked = tet.edge(local)
        touching = list(marked.embeddings())
        cells = {e.simplex().index() for e in touching}
        outside = {e.simplex().adjacentTetrahedron(f).index() for e in touching for f in IDENTITY
                   if e.simplex().adjacentTetrahedron(f).index() not in cells}
        if j:
            assert history[j - 1][2][0].index() in outside
        assert table.move20(marked) and table.isoSig() == before
        if j:
            remove_folded_donor(table, root, donor_key)
    # The first closure joined two donors to the middle host.
    assert len(cuts(table)) == 2
    remove_folded_donor(table, root, donor_key)
    remove_folded_donor(table, root, donor_key)
    assert table.countVertices() == 1 and table.isoSig() == original
    return final_size


if __name__ == "__main__":
    rng = Random(132)
    sizes = [check(length, rng) for length in (1, 2, 3, 4, 5) for _ in range(2)]
    print(f"Verified {len(sizes)} marked closures, dual cuts and block recoveries, "
          f"up to {max(sizes)} tetrahedra.")
    folded = [folded_bulk(t, rng) for t in (3, 4, 5, 6, 7, 8)]
    print(f"Verified six bulk closures on a folded one-vertex host with three to eight sites, "
          f"up to {max(folded)} tetrahedra.")
