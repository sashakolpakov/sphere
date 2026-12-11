"""Verify two intersecting lists of old edge sites on a one-vertex sphere."""

from itertools import permutations

from regina import engine as R

from verify_one_lune_chain_closure import cuts


# The two carriers both own three test faces. Face 2 repeats carrier 1,
# and faces 5 and 7 repeat carrier 0. Each carrier also visits faces used
# by the other one. The four corners of the initial flag are in native order.
HOST = "gLLPQcdeffefagquatf"
OWNERS = (0, 4, 1, 4, 3, 0, 1, 0, 1, 6, 0, 5)
LISTS = ({0, 5, 7}, {2, 6, 8})


def carrier(tet, corners):
    return tet.edge(R.Edge3.edgeNumber[corners[0]][corners[1]])


def face_side(tet, corners):
    # The third parameter corner specifies an occurrence, not merely a
    # physical edge, which can occur twice in this physical triangle.
    face = tet.triangle(corners[3])
    side = tet.triangleMapping(corners[3]).inverse()[corners[2]]
    assert face.edge(side) == carrier(tet, corners)
    return face, side


def sites(table, edge_index):
    selected = {}
    for k, emb in enumerate(table.edge(edge_index).embeddings()):
        tet, p = emb.simplex(), tuple(emb.vertices()[j] for j in range(4))
        fid = tet.triangle(p[3]).index()
        if fid in LISTS[edge_index]:
            selected[fid] = (k, tet, p)
    assert set(selected) == LISTS[edge_index]
    return [(tet, p) for _, tet, p in sorted(selected.values())]


def outer_banks(mark):
    """Give one parameter occurrence per outside bank at a marked lune."""
    banks = []
    for emb in mark.embeddings():
        tet, p = emb.simplex(), emb.vertices()
        for i in (0, 1):
            face = p[i]
            adjacent = tet.adjacentTetrahedron(face)
            gluing = tet.adjacentGluing(face)
            frame = (gluing[p[2]], gluing[p[3]], gluing[p[1 - i]], gluing[face])
            banks.append((adjacent, frame))
    return sorted(banks, key=lambda bank: (bank[0].index(), bank[1][3]))


def install(table, targets):
    entry, target, remaining = targets
    joins = []
    for step, site in enumerate((target, remaining)):
        previous_size = table.size()
        first = face_side(*entry)
        second = face_side(*site)
        target_banks = {(b.simplex().index(), b.face()) for b in second[0].embeddings()}
        assert first[0].edge(first[1]) == second[0].edge(second[1])
        assert table.move02(*first, *second)
        tet = table.tetrahedron(previous_size)
        new_cells = {previous_size, previous_size + 1}
        new_centre, = [
            e for e in range(6) if tet.edge(e).degree() == 2 and
            {b.simplex().index() for b in tet.edge(e).embeddings()} == new_cells
        ]
        joins.append((tet, new_centre))
        if step == 0:
            next_edge = carrier(*remaining)
            candidates = []
            for emb in tet.edge(new_centre).embeddings():
                fresh, p = emb.simplex(), emb.vertices()
                # The true daughter is opposite the centre. Other sides
                # can be physically equal on a folded host.
                if fresh.edge(R.Edge3.edgeNumber[p[2]][p[3]]) != next_edge:
                    continue
                for j in (0, 1):
                    f = p[j]
                    if (fresh.adjacentTetrahedron(f).index(), fresh.adjacentFacet(f)) in target_banks:
                        candidates.append((fresh, (p[2], p[3], p[1-j], f)))
            entry, = candidates

    prior_tet, prior_local = joins[0]
    last_tet, last_local = joins[1]
    # Both output tetrahedra of the previous lune carry its marked edge.
    hints = [
        index for index, (tet, p) in enumerate(outer_banks(last_tet.edge(last_local)))
        if tet.edge(R.Edge3.edgeNumber[p[2]][p[3]]) == prior_tet.edge(prior_local)
    ]
    assert hints
    return (last_tet, last_local), min(hints)


def reverse_patch(table, marked, hint):
    current = marked[0].edge(marked[1])
    restored = []
    for go_back in (True, False):
        banks = outer_banks(current)
        if go_back:
            previous_tet, previous_frame = banks[hint]
            predecessor = (previous_tet, R.Edge3.edgeNumber[previous_frame[2]][previous_frame[3]])
        assert table.move20(current)
        old_faces = {}
        for tet, frame in banks:
            face, side = face_side(tet, frame)
            old_faces[face.index()] = (tet, frame)
        assert len(old_faces) == 2
        if go_back:
            del old_faces[previous_tet.triangle(previous_frame[3]).index()]
            current = predecessor[0].edge(predecessor[1])
            assert current.degree() == 2
        restored.extend(old_faces.values())
    return restored


def built(order):
    table = R.Triangulation3.fromIsoSig(HOST)
    for edge in table.edges():
        count = OWNERS.count(edge.index())
        assert edge.degree() // 3 <= count <= (edge.degree() + 2) // 3
    assert all(any(tri.edge(j).index() == OWNERS[tri.index()] for j in range(3))
               for tri in table.triangles())
    targets = [sites(table, i) for i in range(2)]
    marks = {i: install(table, targets[i]) for i in order}
    assert table.size() == 14 and table.countVertices() == 1
    assert table.isSphere() and not cuts(table)
    return table, marks, targets


def rooted_iso(left, right):
    return next(iso for iso in left.findAllIsomorphisms(right)
                if iso.simpImage(0) == 0 and iso.facetPerm(0) == R.Perm4())


def key(site):
    face, side = face_side(*site)
    return face.index(), side


def main():
    left, left_marks, _ = built((0, 1))
    right, right_marks, _ = built((1, 0))
    iso = rooted_iso(left, right)
    for i in range(2):
        (tet, local), _ = left_marks[i]
        a, b = R.Edge3.edgeVertex[local]
        p = iso.facetPerm(tet.index())
        other, e = right_marks[i][0]
        assert right.tetrahedron(iso.simpImage(tet.index())).edge(
            R.Edge3.edgeNumber[p[a]][p[b]]) == other.edge(e)
    for order in permutations(range(2)):
        for inverse_order in permutations(range(2)):
            table, marks, targets = built(order)
            found = {i: reverse_patch(table, *marks[i]) for i in inverse_order}
            assert table.isoSig() == HOST
            rooted_iso(table, R.Triangulation3.fromIsoSig(HOST))
            for i in range(2):
                assert {key(site) for site in found[i]} == {key(site) for site in targets[i]}
    print("Both installation orders give the same rooted 14-tetrahedron sphere and marked set.")
    print("All four inverse orders recover the exact six original folded face occurrences.")


if __name__ == "__main__":
    main()
