"""Recover ordered lune insertions from one final flag, after random relabelling."""

from itertools import combinations
from random import Random

from regina import engine as R

from verify_one_lune_chain_closure import cuts, framed_port, join_ports


def corner_key(site):
    tet, p = site
    return tet.index(), p[3], tuple(sorted(p[:2]))


def face_side(site):
    tet, p = site
    return tet.triangle(p[3]), tet.triangleMapping(p[3]).inverse()[p[2]]


def opposite_edge(site):
    tet, p = site
    return tet.edge(R.Edge3.edgeNumber[p[2]][p[3]])


def cross(site):
    tet, p = site
    m = tet.adjacentGluing(p[3])
    return tet.adjacentTetrahedron(p[3]), tuple(m[i] for i in p)


def other(site):
    tet, (a, b, c, d) = site
    return tet, (a, b, d, c)


def angular_sites(edge):
    # Each stored bank belongs to the sector AFTER that face in this walk.
    first = edge.front()
    here = first.simplex(), tuple(first.vertices()[i] for i in range(4))
    sites = []
    while not sites or corner_key(here) != corner_key(sites[0]):
        assert len(sites) < edge.degree()
        sites.append(here)
        here = cross(other(here))
    assert len(sites) == edge.degree()
    return sites


def check(sig, edge_index, indices):
    table = R.Triangulation3.fromIsoSig(sig)
    walk = angular_sites(table.edge(edge_index))
    targets = [walk[i] for i in indices]
    gold = [(tet.index(), frame) for tet, frame in targets]
    entry = targets[0]
    history = []
    for j, target in enumerate(targets[1:]):
        before = table.size()
        assert table.move02(*face_side(entry), *face_side(target))
        current = cross(target)
        assert current[0].index() >= before and opposite_edge(current).degree() == 2
        if j:
            assert corner_key(cross(other(current))) == corner_key(entry)
        history.append(current)
        entry = current

    # Keep only the final flag and number of steps for the decoder. The old
    # labels below are carried through the randomisation strictly for checking.
    prior_size = table.size()
    final_label = history[-1][0].index(), history[-1][1]
    original_markers = [(tet.index(), p) for tet, p in history]
    iso = table.randomiseLabelling(False)

    def translated(encoded):
        i, frame = encoded
        p = iso.facetPerm(i)
        return table.tetrahedron(iso.simpImage(i)), tuple(p[j] for j in frame)

    current = translated(final_label)
    expected_sites = [translated(x) for x in gold]
    expected_marks = [translated(x) for x in original_markers]
    decoded = []
    for j in range(len(indices) - 2, -1, -1):
        assert corner_key(current) == corner_key(expected_marks[j])
        outgoing = cross(current)
        incoming = cross(other(current))
        assert table.move20(opposite_edge(current))
        decoded.append(outgoing)
        if j:
            current = incoming
        else:
            decoded.append(incoming)
    assert table.size() == prior_size - 2 * (len(indices) - 1)
    assert table.isoSig() == sig
    # For the initial site, the recovered exterior frame may be on the
    # opposite bank. Both banks determine the exact same parameter face side.
    assert [face_side(s) for s in reversed(decoded)] == [face_side(s) for s in expected_sites]


def remove_sentinel(table, main_bank, donor_exit):
    seam, = cuts(table)
    banks = [[(emb.simplex(), emb.vertices()) for emb in table.triangle(f).embeddings()] for f in seam]
    for ((tet, p), _) in banks:
        tet.unjoin(p[3])
    host = main_bank[0].component().index()
    for pair in banks:
        pair.sort(key=lambda site: site[0].component().index() == host)
    ((a, u), (h, p)), ((b, v), (k, q)) = banks
    assert a.component().index() != host and b.component().index() != host
    assert h.component().index() == host and k.component().index() == host
    # Identify the two distinct donor endpoint vertices after actually opening
    # the interface. All three physical host-side edges may still coincide.
    ex, ef = donor_exit
    assert ex.component().index() != host
    vertices = [a.vertex(u[j]).index() for j in range(3)]
    other_vertices = [b.vertex(v[j]).index() for j in range(3)]
    assert len(set(vertices)) == 3 and set(vertices) == set(other_vertices)
    ends = [vertices.index(ex.vertex(ef[j]).index()) for j in range(2)]
    first = h, (p[ends[0]], p[ends[1]], p[3-sum(ends)], p[3])
    match = R.Perm4(*(other_vertices.index(x) for x in vertices), 3)
    a.join(u[3], b, v * match * u.inverse())
    h.join(p[3], k, q * match * p.inverse())
    rest = [tet.index() for tet in table.tetrahedra() if tet.component().index() != host]
    for i in reversed(rest):
        table.removeTetrahedronAt(i)
    return first


def sentinel(count):
    sig = "eLPkbcdddacvow"
    table = R.Triangulation3.fromIsoSig(sig)
    donor = R.Triangulation3.fromIsoSig("eLPkbcdddacbff")
    edge = max(table.edges(), key=lambda e: e.degree())
    seen = set()
    choices = []
    for site in angular_sites(edge):
        index = face_side(site)[0].index()
        if index not in seen:
            seen.add(index)
            choices.append(site)
    original = [(tet.index(), p) for tet, p in choices[:count+1]]
    rng = Random(777)
    inside, outside = [framed_port(donor.triangle(f), donor.edge(0), table.size(), rng) for f in (0,4)]
    table.insertTriangulation(donor)
    join_ports(table, original[0], inside, (0,1,2))
    assert len(cuts(table)) == 1
    entry = table.tetrahedron(outside[0]), outside[1]
    for target in choices[1:count+1]:
        assert table.move02(*face_side(entry), *face_side(target))
        entry = cross(target)
    assert not cuts(table)
    loc, frame = entry[0].index(), entry[1]
    iso = table.randomiseLabelling(False)
    def translate(i, p):
        change = iso.facetPerm(i)
        return table.tetrahedron(iso.simpImage(i)), tuple(change[j] for j in p)
    expected = [translate(i, p) for i, p in original]
    current = translate(loc, frame)
    recovered = []
    while True:
        original_site = cross(current)
        previous = cross(other(current))
        assert table.move20(opposite_edge(current))
        recovered.append(original_site)
        if cuts(table):
            recovered.append(remove_sentinel(table, original_site, previous))
            break
        current = previous
    assert table.isoSig() == sig
    assert [face_side(s) for s in reversed(recovered)] == [face_side(s) for s in expected]


def main():
    total = folded = 0
    for sig in ("eLPkbcdddacvow", "gLLPQcdeffefagquatf"):
        source = R.Triangulation3.fromIsoSig(sig)
        assert source.countVertices() == 1 and source.isSphere() and not cuts(source)
        for edge in source.edges():
            walk = angular_sites(edge)
            for t in range(2, len(walk) + 1):
                for indices in combinations(range(len(walk)), t):
                    faces = [face_side(walk[i])[0] for i in indices]
                    if len(set(f.index() for f in faces)) != t:
                        continue
                    check(sig, edge.index(), indices)
                    total += 1
                    folded += any(sum(f.edge(k) == edge for k in range(3)) > 1 for f in faces)
    assert (total, folded) == (2712, 2465)
    print(f"Recovered {total} relabelled chains, {folded} meeting a repeated carrier side.")
    for count in range(1, 8):
        sentinel(count)
    print("Seven relabelled sentinel chains inferred their lengths and recovered every original side.")


if __name__ == "__main__":
    main()
