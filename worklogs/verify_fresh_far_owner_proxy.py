"""Stellar subdivision of one fresh far owner radial while preserving lookup and readout."""

import regina as R

from forward_tree_model import Model
from iterated_owner_resets import vertex
from maintained_owner_routes import face_addresses, forward_write, gap_audit
from radial_branch_transfer import peel
from spent_owner_far_merge import RayCarrier, tree_ids
from verify_external_cap_wrapper import promote
from visible_predecessor_routing import frame_depth, groups


def subdivide_far(car, faces, radial):
    tri = car.tri
    old_edge = tri.edge(radial)
    pole = vertex(car.v)
    endpoints = {}
    for emb in old_edge.embeddings():
        tet, perm = emb.simplex(), emb.vertices()
        a, b = perm[0], perm[1]
        if tet.vertex(b).index() == pole:
            a, b = b, a
        assert tet.vertex(a).index() == pole != tet.vertex(b).index()
        assert tet.index() not in endpoints
        endpoints[tet.index()] = (a, b)
    for cells in car.target_stars.values():
        assert all(t.index() not in endpoints for t in cells)
    for cells, _ in car.seeds.values():
        assert all(t.index() not in endpoints for t in cells.values())
    for t, _ in car.owners.values():
        assert t.index() not in endpoints
    for t, _ in car.reference:
        assert t.index() not in endpoints

    # In the primary daughter keep the old V slot. In the other retain g.
    out = R.Triangulation3()
    primary = [out.newTetrahedron() for _ in tri.tetrahedra()]
    extra = {i: out.newTetrahedron() for i in endpoints}
    for t in tri.tetrahedra():
        i = t.index()
        primary[i].setDescription(t.description())
        if i in extra:
            extra[i].setDescription('far-proxy')

    def daughter(i, missed):
        if i not in endpoints or missed == endpoints[i][1]:
            return primary[i]
        assert missed == endpoints[i][0]
        return extra[i]

    for t in tri.tetrahedra():
        i = t.index()
        scope = endpoints.get(i, (None,))
        for missed in scope:
            u = daughter(i, missed)
            for f in range(4):
                if u.adjacentTetrahedron(f) is not None:
                    continue
                if i in endpoints:
                    a, b = endpoints[i]
                    other = a if missed == b else b
                    if f == other:
                        u.join(f, daughter(i, other), R.Perm4(a, b))
                        continue
                t2, p = t.adjacentTetrahedron(f), t.adjacentGluing(f)
                j = t2.index()
                if j in endpoints:
                    nf = p[f]
                    partner = nf if nf in endpoints[j] else p[missed]
                else:
                    partner = None
                u.join(f, daughter(j, partner), p)

    final = car.transport(out, lambda t: primary[t.index()])
    mapped = set()
    for sides in face_addresses(tri, faces).values():
        copies = set()
        for i, f in sides:
            if i in endpoints and f in endpoints[i]:
                u = daughter(i, f)
            else:
                u = primary[i]
            copies.add(u.triangle(f).index())
        assert len(copies) == 1
        mapped.update(copies)
    assert len(mapped) == len(faces)
    i = next(iter(endpoints))
    a, b = endpoints[i]
    assert extra[i].vertex(a) == primary[i].vertex(b)
    assert vertex(final.v) == primary[i].vertex(a).index()
    final.hubs.append((primary[i], b))
    new_edge = primary[i].edge(R.Edge3.edgeNumber[a][b])
    assert new_edge.degree() == old_edge.degree()
    assert out.size() == tri.size() + old_edge.degree()
    gap_audit(final, mapped)
    final.audit()
    return final, mapped, new_edge.index()


def check():
    order = [3, 5, 0, 7, 1, 9, 2, 4, 6, 8, 10]
    n = len(order)
    car, faces, model, history = RayCarrier.initial(2*n), set(), Model(n), []
    measurements = []
    for t, q in enumerate(order):
        future = order[t+1:]
        targets = [n+y for y in future]
        groups_in = {p for _, p in groups(history, q)}
        depths = sorted(frame_depth(model, q, p) for p in groups_in)
        car, faces, length, chords, _ = forward_write(
            car, faces, t, n+q, list(range(t+1, n)), targets, t,
            depths=depths, far_only=True, raw_aliases=True)
        model.write(q, depths=depths, far_only=True)
        fresh = model.last_births[2]
        ids = lambda: tree_ids(car, faces, model, t+1, future, n)
        owner = car.tri.vertex(vertex(car.owners[t]))
        assert 24+2*chords <= owner.degree() <= 32+2*chords
        if future and fresh in ids():
            rad = ids()[fresh]
            assert car.tri.edge(rad).degree() == 10+2*chords
            car, faces, newrad = subdivide_far(car, faces, rad)
            assert ids()[fresh] == newrad
            pole = vertex(car.v)
            r = car.tri.edge(newrad)
            assert vertex(car.owners[t]) not in {r.vertex(i).index() for i in range(2)}
            assert pole in {r.vertex(i).index() for i in range(2)}
            measurements.append((length, chords))
        for wrapper in list(fresh.children):
            if wrapper.token not in {('owner-', p) for p in groups_in}:
                continue
            for child in sorted(wrapper.children, key=lambda v: v.lo):
                active = ids()
                faces, _, _ = peel(car, faces, t+1, targets, active[wrapper], n,
                                   raw_aliases=True, child_radial=active[child])
                promote(fresh, wrapper, child)
        if future:
            ids()
        history.append(q)
    car.audit()
    return dict(writes=n, subdivisions=measurements, tetrahedra=car.tri.size(),
                matched=car.read_pairs() == {frozenset((i, n+y)) for i,y in enumerate(order)})


if __name__ == '__main__':
    print(check())
