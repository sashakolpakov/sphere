"""Native sparse fan zips, side receipts, and a sentinel-triangle renewal.

Run in a Regina 7.4+ Python environment. The fixture is two child balls
with opaque lower cones, glued on their compressed U*X upper disks.
The separate sentinel test renews an embedded upper fan while retaining
two side lists. Neither test supplies a new cheap lower writing reserve.
"""
from collections import defaultdict
import json

try:
    import regina as R
    R.Triangulation3
except AttributeError:
    from regina import engine as R


def build(gaps=4, length=3):
    assert gaps >= 3 and length >= 2
    cells, interfaces = [], []
    for side in range(2):
        p, o = f"P{side}", f"O{side}"
        for j in range(gaps):
            b = f"B{side}_{j}"
            path = ([f"X{j}"] +
                    [f"A{side}_{j}_{i}" for i in range(1, length)] +
                    [f"X{(j + 1) % gaps}"])
            for a, z in zip(path, path[1:]):
                lower = len(cells)
                cells.extend([(p, o, a, z), (p, b, a, z)])
                interfaces.append((lower, lower + 1))
            cells.extend([(p, b, path[0], path[-1]),
                          (p, "U", path[0], path[-1])])
    return assemble(cells, interfaces)


def assemble(cells, interfaces):
    """Glue equal named triangular faces, retaining physical old cells."""
    tri = R.Triangulation3()
    tets = [tri.newTetrahedron() for _ in cells]
    refs, faces = {}, defaultdict(list)
    for i, cell in enumerate(cells):
        for corner, name in enumerate(cell):
            refs.setdefault(name, (tets[i], corner))
        for f in range(4):
            key = tuple(sorted(cell[k] for k in range(4) if k != f))
            faces[key].append((i, f))
    for occurrences in faces.values():
        assert len(occurrences) <= 2
        if len(occurrences) == 2:
            (i, f), (j, g) = occurrences
            perm = [g if k == f else cells[j].index(cells[i][k])
                    for k in range(4)]
            tets[i].join(f, tets[j], R.Perm4(*perm))
    custody = [(tets[i], tets[j],
                tuple(tets[i].adjacentGluing(1)[k] for k in range(4)))
               for i, j in interfaces]
    assert tri.isValid() and tri.isBall()
    return tri, refs, custody


def vertex(ref):
    return ref[0].vertex(ref[1]).index()


def edges(tri, refs, a, b):
    ids = {vertex(refs[a]), vertex(refs[b])}
    return [e for e in tri.edges()
            if {e.vertex(i).index() for i in range(2)} == ids]


def edge(tri, refs, a, b):
    result = edges(tri, refs, a, b)
    assert len(result) == 1, (a, b, len(result))
    return result[0]


def face(tri, refs, names):
    ids = {vertex(refs[a]) for a in names}
    result = [f for f in tri.triangles()
              if {f.vertex(i).index() for i in range(3)} == ids]
    assert len(result) == 1, (names, len(result))
    return result[0]


def check_custody(tri, refs, custody):
    assert tri.isValid() and tri.isBall()
    for lower, gap, perm in custody:
        assert tri.tetrahedron(lower.index()) == lower
        assert tri.tetrahedron(gap.index()) == gap
        assert lower.adjacentTetrahedron(1) == gap
        assert tuple(lower.adjacentGluing(1)[k] for k in range(4)) == perm
    sites = [vertex(ref) for name, ref in refs.items()
             if name.startswith(("A", "X"))]
    assert len(sites) == len(set(sites))


def record_side_list(tri, refs, side, count):
    """One face pillow and count-1 0->2s; costs exactly 2*count cells.

    This is the star case of receipt-writes-along-trees-in-a-single-vertex-link.md:
    one face pillow followed by count-1 leaf extensions. It spends a supplied
    lower PO rail and does not create a fresh reserve over the merged rim.
    """
    p, o, w = f"P{side}", f"O{side}", f"W{side}"
    chosen = face(tri, refs, [p, o, "X0"])
    assert chosen.degree() == 2
    em = chosen.embedding(0)
    old, facet = em.simplex(), em.vertices()[3]
    other, gluing = old.adjacentTetrahedron(facet), old.adjacentGluing(facet)
    order = [next(i for i in range(4)
                  if old.vertex(i).index() == vertex(refs[z]))
             for z in (p, o, "X0")] + [facet]
    other_order = [gluing[i] for i in order]
    old.unjoin(facet)
    a, b = tri.newTetrahedron(), tri.newTetrahedron()
    a.join(3, old, R.Perm4(*order))
    b.join(3, other, R.Perm4(*other_order))
    for f in range(3):
        a.join(f, b, R.Perm4())
    refs[w] = a, 3
    for j in range(1, count):
        target = face(tri, refs, [p, o, f"X{j}"])
        ids = {vertex(refs[z]) for z in (p, o)}
        ti = next(i for i in range(3)
                  if {target.edge(i).vertex(k).index() for k in range(2)} == ids)
        axis = target.edge(ti)
        page_ids = {vertex(refs[z]) for z in (p, o, w)}
        pages = [(f, i) for f in tri.triangles()
                 if {f.vertex(k).index() for k in range(3)} == page_ids
                 for i in range(3) if f.edge(i) == axis]
        assert len(pages) == 1
        page, pi = pages[0]
        assert tri.move02(page, pi, target, ti)
    assert tri.isValid() and tri.isBall()


def zip_gaps(gaps=4, length=3, record_lists=False):
    tri, refs, custody = build(gaps, length)
    if record_lists:
        for side in (0, 1):
            record_side_list(tri, refs, side, gaps)
    initial = tri.size()
    assert tri.collapseEdge(edge(tri, refs, "U", "P0"))
    assert tri.collapseEdge(edge(tri, refs, "P0", "P1"))
    check_custody(tri, refs, custody)
    for j in range(gaps):
        a, b = f"B0_{j}", f"B1_{j}"
        x, y = f"X{j}", f"X{(j + 1) % gaps}"
        assert tri.pachner(face(tri, refs, ["P0", x, y]))
        assert not tri.hasCollapseEdge(edge(tri, refs, a, b))
        ids = {vertex(refs[z]) for z in (a, b, x, y)}
        caps = [t for t in tri.tetrahedra()
                if {t.vertex(i).index() for i in range(4)} == ids]
        assert len(caps) == 1
        assert sum(caps[0].adjacentTetrahedron(f) is None
                   for f in range(4)) == 2
        assert tri.shellBoundary(caps[0])
        assert tri.collapseEdge(edge(tri, refs, a, b))
        check_custody(tri, refs, custody)
        assert edge(tri, refs, "P0", a).degree() == 2 * length
    assert tri.size() == initial - 4 * gaps
    assert len({vertex(refs[f"B0_{j}"]) for j in range(gaps)}) == gaps
    return tri, refs, custody, {
        "gaps": gaps, "gap_length": length,
        "initial_tetrahedra": initial, "zipped_tetrahedra": tri.size(),
        "paired_gap_axes": gaps,
        "old_interface_faces_preserved": len(custody),
    }


def consecutive_pillow_test(gaps=4, length=3):
    tri, refs, custody, _ = zip_gaps(gaps, length)
    left, right, x = "B0_0", "B0_1", "X1"
    f = face(tri, refs, ["P0", x, left])
    g = face(tri, refs, ["P0", x, right])
    axis = edge(tri, refs, "P0", x)
    fi = next(i for i in range(3) if f.edge(i) == axis)
    gi = next(i for i in range(3) if g.edge(i) == axis)
    assert tri.move02(f, fi, g, gi)
    bridge = edge(tri, refs, left, right)
    assert bridge.degree() == 2 and not bridge.isBoundary()
    assert not tri.hasCollapseEdge(bridge)
    assert all(not tri.hasShellBoundary(bridge.embedding(i).simplex())
               for i in range(bridge.degree()))
    check_custody(tri, refs, custody)
    return {"consecutive_bridge_degree": bridge.degree(),
            "consecutive_bridge_contractible": False,
            "pillow_tetrahedra_boundary_shellable": False}


def split_consumed_vertex(tri, refs, x, left, right):
    """Native boundary vertex split along B_left--P--B_right in lk(x).

    Old tetrahedron objects are never rebuilt. Their two selected faces
    are cut, and two new tetrahedra supply the split-vertex bridge.
    """
    old_ids = {name: vertex(refs[name]) for name in ("P0", x, left, right)}
    side_names = {vertex(ref): name for name, ref in refs.items()
                  if name.startswith(("A", "O", "W"))}
    cuts = []
    for b in (left, right):
        f = face(tri, refs, ["P0", x, b])
        assert f.degree() == 2
        banks = {}
        for em in f.embeddings():
            tet, facet = em.simplex(), em.vertices()[3]
            across = side_names[tet.vertex(facet).index()]
            side = 0 if across.startswith(("A0_", "O0", "W0")) else 1
            corners = {name: next(i for i in range(4)
                                  if tet.vertex(i).index() == old_ids[name])
                       for name in ("P0", x, b)}
            banks[side] = (tet, facet, corners)
        assert set(banks) == {0, 1}
        cuts.append((b, banks))
    for _, banks in cuts:
        banks[0][0].unjoin(banks[0][1])
    fresh = []
    for b, banks in cuts:
        tet = tri.newTetrahedron()
        fresh.append(tet)
        for side in (0, 1):
            old, facet, corners = banks[side]
            omitted = 1 - side
            perm = [None] * 4
            perm[omitted] = facet
            perm[side] = corners[x]
            perm[2], perm[3] = corners["P0"], corners[b]
            tet.join(omitted, old, R.Perm4(*perm))
    fresh[0].join(3, fresh[1], R.Perm4())
    # Use old cells for persistent references; both new bridge cells
    # are removed by the later 2->3/shell/contraction sequence.
    for side in (0, 1):
        old, _, corners = cuts[0][1][side]
        refs[f"{x}_{side}"] = old, corners[x]
    del refs[x]
    assert tri.isValid() and tri.isBall()
    return f"{x}_0", f"{x}_1"


def split_vertex_test(gaps=4, length=3):
    """Splitting x really fuses the axes, but the shell loses its bridge.

    In the link disk the split arc is B_left--P--B_right. The two old
    child sectors, and therefore the two indicated old arm germs, land
    at opposite split vertices. We test only this literal split arc.
    """
    tri, refs, custody, _ = zip_gaps(gaps, length)
    left, right = "B0_0", "B0_1"
    split_consumed_vertex(tri, refs, "X1", left, right)
    initial = tri.size()
    assert edge(tri, refs, "X1_0", "X1_1").isBoundary()
    assert edges(tri, refs, "O0", "X1_0")
    assert edges(tri, refs, "O1", "X1_1")
    assert not edges(tri, refs, "O0", "X1_1")
    assert not edges(tri, refs, "O1", "X1_0")
    assert tri.pachner(face(tri, refs, ["P0", "X1_0", "X1_1"]))
    ids = {vertex(refs[z]) for z in (left, right, "X1_0", "X1_1")}
    cap, = [t for t in tri.tetrahedra()
            if {t.vertex(i).index() for i in range(4)} == ids]
    assert tri.shellBoundary(cap)
    assert not edges(tri, refs, "X1_0", "X1_1")
    assert tri.collapseEdge(edge(tri, refs, left, right))
    check_custody(tri, refs, custody)
    assert len(edges(tri, refs, "P0", left)) == 1
    assert edge(tri, refs, "P0", left).degree() == 4 * length
    assert edges(tri, refs, "O0", "X1_0")
    assert edges(tri, refs, "O1", "X1_1")
    assert tri.size() == initial - 2
    return {"split_vertex_fuses_physical_axes": True,
            "fused_axis_degree": 4 * length,
            "old_arm_germs_retained_on_opposite_sides": True,
            "protected_split_vertex_bridge_survives": False,
            "split_and_fuse_net_tetrahedra": 0}


def consecutive_full_run(gaps=4, length=3, record_lists=False, return_state=False):
    """Fuse all gap axes; retain the actual repeated-root occurrence.

    Consumed X_j for j>0 split into two vertices, and their cross bridges
    are discarded. This therefore does NOT preserve the old matching.
    The final fan is generalized: X0 appears twice in its edge link.
    """
    tri, refs, custody, _ = zip_gaps(gaps, length, record_lists)
    initial = tri.size()
    refs = {k: v for k, v in refs.items()
            if k not in ("U", "P1") and not k.startswith("B1_")}
    for j in range(1, gaps):
        left, right = "B0_0", f"B0_{j}"
        x, y = split_consumed_vertex(tri, refs, f"X{j}", left, right)
        assert tri.pachner(face(tri, refs, ["P0", x, y]))
        ids = {vertex(refs[z]) for z in (left, right, x, y)}
        cap, = [t for t in tri.tetrahedra()
                if {t.vertex(i).index() for i in range(4)} == ids]
        assert tri.shellBoundary(cap)
        assert tri.collapseEdge(edge(tri, refs, left, right))
        check_custody(tri, refs, custody)
        assert not edges(tri, refs, x, y)
    assert tri.size() == initial
    axis = edge(tri, refs, "P0", "B0_0")
    assert axis.degree() == 2 * gaps * length
    names = {}
    for name, ref in refs.items():
        names.setdefault(vertex(ref), name)
    word = [names[em.simplex().vertex(em.vertices()[2]).index()]
            for em in axis.embeddings()]
    assert word.count("X0") == 2
    assert len(word) == len(set(word)) + 1
    assert len(edges(tri, refs, "P0", "X0")) == 1
    assert len(edges(tri, refs, "B0_0", "X0")) == 2
    for name in names.values():
        if name.startswith("A"):
            assert word.count(name) == 1
    if record_lists:
        for side in (0, 1):
            receipt = f"W{side}"
            assert edges(tri, refs, receipt, "X0")
            for j in range(1, gaps):
                assert edges(tri, refs, receipt, f"X{j}_{side}")
                assert not edges(tri, refs, receipt, f"X{j}_{1-side}")
            for name in refs:
                if name.startswith("A"):
                    assert not edges(tri, refs, receipt, name)
    if return_state:
        return tri, refs, custody
    return {"full_run_physical_PB_axes": 1,
            "full_run_axis_degree": axis.degree(),
            "full_run_net_tetrahedra": 0,
            "root_occurrences_in_link": 2,
            "root_to_P_edges": 1, "root_to_B_edges": 2,
            "all_unconsumed_sites_occur_once": True,
            "all_split_match_bridges_discarded": True,
            "two_exact_side_lists_recorded": record_lists,
            "final_tetrahedra": tri.size(),
            "final_link_word": word}


def plain_child(gaps, length, sentinel=False):
    """A lower PO cone and the sole upper PB fan on the same simple rim."""
    rim = []
    for j in range(gaps):
        rim.extend([f"X{j}"] + [f"A0_{j}_{i}" for i in range(1, length)])
    if sentinel:
        rim.extend(["D0", "D1"])
    cells, interfaces = [], []
    for u, v in zip(rim, rim[1:] + rim[:1]):
        i = len(cells)
        cells.extend([("P0", "O0", u, v), ("P0", "B0_0", u, v)])
        interfaces.append((i, i + 1))
    return (*assemble(cells, interfaces), rim)


def sole_rail_write_test(gaps=4, length=3):
    """The sole-rail receipt is internal; its exact undo consumes it."""
    tri, refs, custody, _ = plain_child(gaps, length)
    original = tri.size()
    refs["P1"], refs["O1"] = refs["P0"], refs["B0_0"]
    record_side_list(tri, refs, 1, gaps)
    written_signature = tri.isoSig()
    for j in range(gaps):
        axis = custody[j * length][1].edge(0)
        ids = {vertex(refs[z]) for z in ("P0", "B0_0", "W1")}
        target, = [f for f in tri.triangles()
                   if {f.vertex(i).index() for i in range(3)} == ids
                   and any(f.edge(i) == axis for i in range(3))]
        removed = {em.simplex().index() for em in target.embeddings()}
        wid = vertex(refs["W1"])
        # A flip deletes its two cells: move the live receipt reference first.
        refs["W1"] = next((t, k) for t in tri.tetrahedra()
                          if t.index() not in removed for k in range(4)
                          if t.vertex(k).index() == wid)
        assert tri.pachner(target)
    assert tri.size() == original + 3 * gaps
    wid = vertex(refs["W1"])
    actual = {frozenset(t.vertex(i).index() for i in range(4))
              for t in tri.tetrahedra()
              if any(t.vertex(i).index() == wid for i in range(4))}
    expected = {frozenset(vertex(refs[z]) for z in
                          (pole, "W1", f"X{j}", f"X{(j + 1) % gaps}"))
                for pole in ("P0", "B0_0") for j in range(gaps)}
    assert actual == expected and len(actual) == 2 * gaps
    assert not tri.vertex(wid).isBoundary()
    for pole in ("P0", "B0_0"):
        rail = edge(tri, refs, pole, "W1")
        assert rail.degree() == gaps and not rail.isBoundary()
        assert tri.hasCollapseEdge(rail)
    # Copying the record inside the BW cap preserves it, but merely recreates
    # the original fragmented-rail state with a new receipt name.
    clone = R.Triangulation3(tri)
    cr = {name: (clone.tetrahedron(ref[0].index()), ref[1])
          for name, ref in refs.items()}
    old_p, old_o = cr["P0"], cr["O0"]
    cr["P0"], cr["O0"] = cr["B0_0"], cr["W1"]
    record_side_list(clone, cr, 0, gaps)
    cr["P0"], cr["O0"] = old_p, old_o
    assert clone.collapseEdge(edge(clone, cr, "P0", "W1"))
    del cr["W1"]
    for j in range(gaps):
        assert clone.move20(edge(clone, cr, f"X{j}", f"X{(j + 1) % gaps}"))
    assert clone.isBall() and clone.isoSig() == written_signature
    assert sorted(e.degree() for e in edges(clone, cr, "P0", "B0_0")) == [length + 2] * gaps
    assert all(edges(clone, cr, "W0", f"X{j}") for j in range(gaps))
    assert tri.collapseEdge(edge(tri, refs, "P0", "W1"))
    del refs["W1"]
    axes = edges(tri, refs, "P0", "B0_0")
    assert sorted(e.degree() for e in axes) == sorted(
        [length + 1] * gaps + [gaps])
    for j in range(gaps):
        chord = edge(tri, refs, f"X{j}", f"X{(j + 1) % gaps}")
        assert chord.degree() == 2 and tri.has20(chord)
        assert tri.move20(chord)
    check_custody(tri, refs, custody)
    assert tri.size() == original
    assert edge(tri, refs, "P0", "B0_0").degree() == gaps * length
    return {"receipt_link_is_suspension": True,
            "receipt_is_interior": True,
            "axes_after_receipt_contraction": gaps + 1,
            "polygon_pillows_required_to_restore_rail": gaps,
            "restored_tetrahedra": tri.size(),
            "receipt_survives_this_undo": False,
            "cap_clone_returns_original_fragmented_state": True}


def sentinel_merge_test(gaps=4, length=3):
    """Raw relative construction with two distinct dummy sentinel endpoints.

    Discard the two old upper layers, glue the retained cores along P*D0*D1,
    and cone their complementary rim paths from one new edge PB. Every old
    lower cell and every receipt cell survives as a literal tetrahedron.
    """
    children = [plain_child(gaps, length, sentinel=True) for _ in (0, 1)]
    for tri, refs, _, _ in children:
        record_side_list(tri, refs, 0, gaps)
    tri, refs0, custody0, rim0 = children[0]
    other, refs1, custody1, rim1 = children[1]
    before = tri.size() + other.size()
    offset = tri.size()
    ref_indices = {name: (ref[0].index(), ref[1]) for name, ref in refs1.items()}
    custody_indices = [(a.index(), b.index()) for a, b, _ in custody1]
    tri.insertTriangulation(other)
    refs1 = {name: (tri.tetrahedron(offset + i), k)
             for name, (i, k) in ref_indices.items()}
    custody1 = [(tri.tetrahedron(offset + i), tri.tetrahedron(offset + j), None)
                for i, j in custody_indices]
    lower = [a for a, _, _ in custody0 + custody1]
    upper = [b for _, b, _ in custody0 + custody1]
    upper_set = set(t.index() for t in upper)
    retained = [t for t in tri.tetrahedra() if t.index() not in upper_set]
    for t in upper:
        tri.removeTetrahedron(t)
    for refs in (refs0, refs1):
        del refs["B0_0"]
    f0 = face(tri, refs0, ["P0", "D0", "D1"])
    f1 = face(tri, refs1, ["P0", "D0", "D1"])
    assert f0.isBoundary() and f1.isBoundary()
    em0, em1 = f0.embedding(0), f1.embedding(0)
    t0, t1 = em0.simplex(), em1.simplex()
    omit0, omit1 = em0.vertices()[3], em1.vertices()[3]
    perm = [None] * 4
    perm[omit0] = omit1
    for name in ("P0", "D0", "D1"):
        a = next(i for i in range(4) if t0.vertex(i).index() == vertex(refs0[name]))
        b = next(i for i in range(4) if t1.vertex(i).index() == vertex(refs1[name]))
        perm[a] = b
    t0.join(omit0, t1, R.Perm4(*perm))
    assert tri.isValid() and tri.isBall()
    refs = {f"{side}:{name}": ref for side, rr in enumerate((refs0, refs1))
            for name, ref in rr.items()}
    refs["P"] = refs0["P0"]
    # D0->D1 through the first old rim, then D1->D0 through the second.
    first = ["D0"] + list(reversed(rim0[:-2])) + ["D1"]
    second = ["D1"] + rim1[:-2] + ["D0"]
    rim = [f"0:{x}" for x in first] + [f"1:{x}" for x in second[1:-1]]
    assert len({vertex(refs[x]) for x in rim}) == len(rim)
    fresh = []
    for u, v in zip(rim, rim[1:] + rim[:1]):
        f = face(tri, refs, ["P", u, v])
        assert f.isBoundary()
        em = f.embedding(0)
        old, omitted = em.simplex(), em.vertices()[3]
        order = [next(i for i in range(4) if old.vertex(i).index() == vertex(refs[z]))
                 for z in ("P", u, v)]
        t = tri.newTetrahedron()
        t.join(1, old, R.Perm4(order[0], omitted, order[1], order[2]))
        fresh.append(t)
    for i, t in enumerate(fresh):
        t.join(2, fresh[(i + 1) % len(fresh)], R.Perm4(0, 1, 3, 2))
    refs["B"] = fresh[0], 1
    assert tri.isValid() and tri.isBall()
    assert tri.size() == before - 2
    assert all(tri.tetrahedron(t.index()) == t for t in retained)
    assert all(t.adjacentTetrahedron(1) is not None for t in lower)
    rail = edge(tri, refs, "P", "B")
    assert rail.degree() == len(rim) == 2 * (gaps * length + 2) - 2
    for side in (0, 1):
        w = f"{side}:W0"
        for j in range(gaps):
            assert edges(tri, refs, w, f"{side}:X{j}")
            assert not edges(tri, refs, w, f"{1-side}:X{j}")
        for name in refs:
            if ":A" in name or ":D" in name:
                assert not edges(tri, refs, w, name)
    return {"embedded_simple_rim": True, "physical_PB_axes": 1,
            "PB_degree": rail.degree(), "net_tetrahedra": -2,
            "exact_side_lists_preserved": True,
            "old_lower_and_receipt_cells_preserved": len(retained),
            "fresh_writing_reserve_asserted": False}


def main():
    fixtures = []
    for gaps, length in ((3, 2), (3, 3), (4, 3), (6, 3), (6, 7)):
        _, _, _, result = zip_gaps(gaps, length)
        result.update(consecutive_pillow_test(gaps, length))
        result.update(split_vertex_test(gaps, length))
        result.update(consecutive_full_run(gaps, length))
        recorded = consecutive_full_run(gaps, length, record_lists=True)
        result["recorded_variant"] = {
            "two_exact_side_lists_recorded": recorded["two_exact_side_lists_recorded"],
            "physical_PB_axes": recorded["full_run_physical_PB_axes"],
            "final_tetrahedra": recorded["final_tetrahedra"],
            "new_full_reserve_rail_asserted": False,
        }
        result["sole_rail_write"] = sole_rail_write_test(gaps, length)
        result["sentinel_merge"] = sentinel_merge_test(gaps, length)
        fixtures.append(result)
    print(json.dumps({"status": "PASS", "fixtures": fixtures}, indent=2))


if __name__ == "__main__":
    main()
