"""Move a pocket across a physical edge and restore that edge by a vertex split."""
import json

from verify_interleaved_two_hub_reset import R, ed, faces, occurrence_split, point
from verify_four_face_tree_restoration import cut_cycle
from verify_material_chord_reset import cycle_join, named_edges, v_link_table


def single(t, u, v, tip):
    axis, = named_edges(t, u, v)
    page = faces(t, axis, point(t, *tip))[0]
    return occurrence_split(t, [], u, face_frames=[page])


def read(t, u, v, x, y):
    axis, = named_edges(t, u, v)
    ids = [point(t, *ref) for ref in (x, y)]
    tips = [emb.simplex().vertex(emb.vertices()[2]).index() for emb in axis.embeddings()]
    assert t.zeroTwoMove(axis, *(tips.index(z) for z in ids))


def lookup(t, u, v, tip):
    axis, = named_edges(t, u, v)
    return len(faces(t, axis, point(t, *tip)))


def transfer(t, u, v, pivot, cargo, dest):
    """All vertex references use old persistent tetrahedron corners."""
    read(t, u, v, cargo, dest)
    daughters = named_edges(t, u, v)
    assert len(daughters) == 2
    bigon = []
    for axis in daughters:
        hit, = faces(t, axis, point(t, *pivot))
        bigon.append(hit[:2])
    cut_cycle(t, pivot, bigon)
    bridge = ed(t, t.size()-1, 0, 1)
    assert bridge.degree() == 2 and t.has20(bridge)
    assert t.move20(bridge)
    fused, = named_edges(t, u, v)
    assert len(named_edges(t, cargo, dest)) == 1
    return fused


def trial(targets):
    m = 6
    t = cycle_join(m)
    direct = R.Triangulation3(t)
    base = t.size()
    u, v = (0, 0), (0, 1)
    other = (2*m, 1)
    sites = [(j, 2) for j in range(2*m)]
    index = v_link_table(t, other, base)
    moves = []
    for i, j in enumerate(targets):
        single(direct, u, v, sites[i])
        direct_cargo = single(direct, u, v, sites[j])
        single(direct, u, v, direct_cargo)
        pivot = single(t, u, v, sites[i])
        cargo = single(t, u, v, pivot)
        inner = next((tet.index(), k) for tet in t.tetrahedra()
                     if any(tet.vertex(l).index() == point(t, *cargo) for l in range(4))
                     for k in range(4) if tet.vertex(k).index() == point(t, *pivot))
        before = t.size()
        axis = transfer(t, u, v, pivot, cargo, sites[j])
        assert t.size() == before+2 and point(t, *inner) != point(t, *pivot)
        assert lookup(t, u, v, cargo) == 2
        assert len(named_edges(t, pivot, sites[i])) == 1
        assert not named_edges(t, inner, sites[i])
        assert len(named_edges(t, inner, cargo)) == 1
        assert v_link_table(t, other, base) == index
        assert set(point(t, *s) for s in sites) <= {
            emb.simplex().vertex(emb.vertices()[2]).index() for emb in axis.embeddings()
        }
        assert t.isSphere() and t.isoSig() == direct.isoSig()
        moves.append((cargo, inner, j))

    assert t.size() == base+6*len(moves)
    for cargo, inner, j in moves:
        assert [k for k, s in enumerate(sites) if named_edges(t, cargo, s)] == [j]
        assert not any(named_edges(t, inner, s) for s in sites)
    return dict(queries=len(moves), base=base, final=t.size(), final_uv_degree=axis.degree(),
                direct_normal_form_isomorphic=True, one_uv_axis=True, original_index_unchanged=True, every_cargo_has_exact_target=True,
                native_sphere=True)


if __name__ == '__main__':
    print(json.dumps([trial([7, 10, 6, 9, 8, 11]), trial([8, 8, 8, 8])], indent=2))
