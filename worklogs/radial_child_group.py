"""Group consecutive child pages at one physical V direction with four tetrahedra."""
from itertools import combinations
import json

import regina as R

from dyadic_owner_routing import audit_unspent_target_blocks
from iterated_owner_resets import Carrier, vertex
from maintained_owner_routes import face_addresses, forward_write, gap_audit, path_to, port, root_paths
from radial_branch_transfer import edge_handle, read_edge
from sparse_sentinel_routes import audit
from verify_lazy_fan_chords import stage_archive

EDGE = R.Edge3.edgeNumber


def split_pillow_edge(tri, start, pole, x_direction):
    """Subdivide the degree-two blue edge in the just-inserted 0-2 pillow."""
    sides = [tri.tetrahedron(start + i) for i in range(2)]
    side = sides[0]
    v = next(i for i in range(4) if side.vertex(i).index() == pole)
    x = next(i for i in range(4) if i != v and side.edge(EDGE[v][i]).index() == x_direction)
    a = next(i for i in range(4) if i != v and side.adjacentTetrahedron(i) == sides[1])
    y, = set(range(4)) - {v, x, a}
    assert side.edge(EDGE[x][y]).degree() == 2
    order = (v, a, x, y)
    opposite = tuple(side.adjacentGluing(a)[p] for p in order)
    assert tuple(side.adjacentGluing(v)[p] for p in order) == opposite
    slots = {}
    for bank, (old, corners) in enumerate(zip(sides, (order, opposite))):
        for cut in (0, 1):
            v, a = corners[:2]
            endpoint, deleted = corners[2 + cut], corners[3 - cut]
            outside = old.adjacentTetrahedron(deleted)
            assert outside.index() < start
            transport = old.adjacentGluing(deleted)
            slots[bank, cut] = (outside, R.Perm4(*[transport[p] for p in (v, a, endpoint, deleted)]))
    tri.removeTetrahedron(sides[1])
    tri.removeTetrahedron(sides[0])
    new = {(bank, cut): tri.newTetrahedron() for bank in range(2) for cut in range(2)}
    for pair, tet in new.items():
        tet.setDescription('radial-group')
        outside, glue = slots[pair]
        tet.join(3, outside, glue)
    for bank in range(2):
        new[bank, 0].join(2, new[bank, 1], R.Perm4())
    for cut in range(2):
        for facet in (0, 1):
            new[0, cut].join(facet, new[1, cut], R.Perm4())
    return new


def group(carrier, faces, left, targets, centre, cuts, owners, boundary_inside):
    tri, root = carrier.tri, port(carrier, left)[0]
    graph, parents = root_paths(carrier, faces, root)
    assert centre != root and centre != carrier.target_rail()
    assert centre not in {port(carrier, target)[0] for target in targets}
    old_paths = {target: path_to(parents, port(carrier, target)[0]) for target in targets}
    fixed = {u: edge_handle(tri.edge(u)) for u in parents if u != centre}
    mate = {e[2]: e[1] for e in graph[centre]}
    old_order = [e.simplex().triangle(e.vertices()[3]).index() for e in tri.edge(centre).embeddings()]
    incoming = parents[centre][2]
    pos = old_order.index(incoming)
    order = old_order[pos + 1:] + old_order[:pos]
    ix, iy = (order.index(f) for f in cuts)
    assert ix < iy and all(order.count(f) == 1 for f in cuts)
    moved = set(order[ix + 1:iy]) | set(boundary_inside)
    assert set(boundary_inside) <= set(cuts)
    addresses, size = face_addresses(tri, faces), tri.size()
    endpoints = [tri.edge(mate[f]) for f in cuts]
    outer_name = lambda edge: next(edge.vertex(j).index() for j in range(2)
                                   if edge.vertex(j).index() != vertex(carrier.v))
    equal_names = outer_name(endpoints[0]) == outer_name(endpoints[1])
    f, g = [tri.triangle(i) for i in cuts]
    find = lambda t: next(i for i in range(3) if t.edge(i).index() == centre)
    assert tri.move02(f, find(f), g, find(g))
    new = split_pillow_edge(tri, size, vertex(carrier.v), read_edge(fixed[mate[cuts[0]]]))
    carrier.hubs.append((new[0, 0], 3))
    assert tri.size() == size + 4
    pages = {k: tri.tetrahedron(occ[0][0]).triangle(occ[0][1])
             for k, occ in addresses.items() if k not in cuts}
    old_radial = {u: read_edge(h) for u, h in fixed.items()}
    banks = {tet.edge(EDGE[0][1]).index() for tet in new.values()}
    assert len(banks) == 2 and banks.isdisjoint(old_radial.values())
    outer, = banks.intersection(pages[incoming].edge(i).index() for i in range(3))
    inner, = banks - {outer}
    private, = {tet.edge(EDGE[0][3]).index() for tet in new.values()}
    label, = {tet.edge(EDGE[1][3]).index() for tet in new.values()}
    bridge = {new[bank, 0].triangle(2).index() for bank in range(2)}
    assert len(bridge) == 2 and len({tet.vertex(3).index() for tet in new.values()}) == 1
    for face in cuts:
        which = inner if face in moved else outer
        ends = [tri.tetrahedron(i).triangle(j) for i, j in addresses[face]]
        chosen = [f for f in ends if which in [f.edge(i).index() for i in range(3)]]
        assert len(chosen) == 1
        pages[face] = chosen[0]
    active = bridge | {f.index() for f in pages.values()}
    _, after = root_paths(carrier, active, old_radial[root])
    grouped = []
    for key, path in old_paths.items():
        expected = [old_radial[root]]
        old_labels, new_labels = [], []
        for i, (_, u, f, _) in enumerate(path):
            if u != centre:
                expected.append(old_radial[u])
            else:
                expected.append(outer)
                if path[i + 1][2] in moved:
                    expected.extend((private, inner))
                    grouped.append(key)
            page = pages[f]
            j = next(j for j in range(3) if page.vertex(j).index() == vertex(carrier.v))
            old_labels.append(page.edge(j).index())
        actual = path_to(after, port(carrier, key)[0])
        assert expected == [old_radial[root]] + [e[1] for e in actual]
        for _, _, _, (t, _, i, j) in actual:
            new_labels.append(tri.tetrahedron(t).edge(EDGE[i][j]).index())
        assert [i for i in new_labels if i != label] == old_labels
        assert new_labels.count(label) == (2 if key in grouped else 0)
    carrier.audit()
    gap_audit(carrier, active)
    audit_unspent_target_blocks(carrier, owners)
    stage_archive(carrier)
    return active, grouped, equal_names


def ungroup(carrier, faces, root_owner, targets, owners, require_tree=True):
    tri = carrier.tri
    tet, corner = carrier.hubs[-1]
    assert tet.description() == 'radial-group' and corner == 3
    edge = tet.edge(EDGE[1][3])
    private = tet.vertex(corner).index()
    star = {e.simplex().index() for e in edge.embeddings()}
    assert star == {e.simplex().index() for e in tet.vertex(corner).embeddings()}
    assert edge.degree() == len(star)
    degree_two = {t.edge(EDGE[2][3]).index() for t in tri.tetrahedra()
                  if t.description() == 'radial-group'}
    assert len(degree_two) == 2
    small_moves = [(tri.edge(i).degree(), tri.has20(tri.edge(i))) for i in sorted(degree_two)]
    root = port(carrier, root_owner)[0]
    _, parents = root_paths(carrier, faces, root)
    marked = {}
    for f in faces:
        face = tri.triangle(f)
        if any(face.vertex(j).index() == private for j in range(3)):
            assert any(face.edge(j).index() == edge.index() for j in range(3))
            continue
        out = [e for e in face.embeddings() if e.simplex().index() not in star]
        assert out
        marked[f] = out[0].simplex(), out[0].face()
    routes = {t: [e[2] for e in path_to(parents, port(carrier, t)[0]) if e[2] in marked]
              for t in targets}
    legal = tri.hasCollapseEdge(edge)
    if not legal:
        return dict(legal=False, star=len(star), flank_moves=small_moves)
    carrier.hubs.pop()
    size = tri.size()
    assert tri.collapseEdge(edge) and tri.size() == size-len(star)
    mapped = {f: t.triangle(i).index() for f, (t, i) in marked.items()}
    now = set(mapped.values())
    carrier.audit()
    audit_unspent_target_blocks(carrier, owners)
    stage_archive(carrier)
    if not require_tree:
        return dict(legal=True, star=len(star), flank_moves=small_moves, archive_only=True)
    assert len(now) == len(mapped)
    _, parents = root_paths(carrier, now, port(carrier, root_owner)[0])
    for target, old_faces in routes.items():
        assert [mapped[f] for f in old_faces] == [e[2] for e in
            path_to(parents, port(carrier, target)[0])]
    gap_audit(carrier, now)
    return dict(legal=True, star=len(star), flank_moves=small_moves, audited_paths=len(routes))


def fixture(count=30, seed=23, need_equal=False, inner_anchor=False):
    plan = audit(count, seed, small_degree=1)
    targets = [count + x for x in plan['order']]
    carrier, faces = Carrier.initial(2 * count), set()
    for stage, key in enumerate(targets[:-2]):
        future = targets[stage + 1:]
        carrier, faces, *_ = forward_write(carrier, faces, stage, key, list(range(stage+1, count)),
                                           future, stage, plan['schedule'][stage])
        root = port(carrier, stage + 1)[0]
        graph, parents = root_paths(carrier, faces, root)
        occupied = {root, carrier.target_rail()} | {port(carrier, key)[0] for key in future}
        candidates = sorted(set(graph) - occupied, key=lambda u: -len(graph[u]))
        for u in candidates:
            if len(graph[u]) < 4:
                continue
            inc = parents[u][2]
            children = {e[2]: e[1] for e in graph[u] if e[2] != inc}
            order = [e.simplex().triangle(e.vertices()[3]).index() for e in carrier.tri.edge(u).embeddings()]
            i = order.index(inc)
            ordered = [f for f in order[i+1:] + order[:i] if f in children]
            for (i, f), (j, g) in combinations(enumerate(ordered), 2):
                if j - i < 2:
                    continue
                true = lambda face: {carrier.tri.edge(children[face]).vertex(k).index() for k in range(2)}
                if (true(f) == true(g)) != need_equal:
                    continue
                old = carrier.tri.size()
                faces, grouped, repeat = group(carrier, faces, stage+1, future, u, (f, g), count, (f,))
                assert grouped and len(grouped) < len(future)
                size_after = carrier.tri.size()
                through = grouped[0]
                remaining = [target for target in future if target != through]
                selected_depths = []
                if inner_anchor:
                    root = port(carrier, stage+1)[0]
                    _, parents = root_paths(carrier, faces, root)
                    path = path_to(parents, port(carrier, through)[0])
                    inner_depth, = [i+2 for i, arc in enumerate(path)
                                    if arc[1] == carrier.hubs[-1][0].edge(EDGE[0][3]).index()]
                    selected_depths.append(inner_depth)
                carrier, faces, length, _, multiplicity = forward_write(
                    carrier, faces, stage+1, through, list(range(stage+2, count)),
                    remaining, stage+1, depths=selected_depths, grouped=True)
                carrier.audit()
                gap_audit(carrier, faces)
                audit_unspent_target_blocks(carrier, count)
                stage_archive(carrier)
                result = ungroup(carrier, faces, stage+2, remaining, count, require_tree=not inner_anchor)
                return dict(ungroup=result, keys=count, seed=seed, after_writes=stage+1, old_children=len(ordered),
                            consecutive_group=j-i, equal_blue_flanks=repeat, private_edge_uses=2,
                            targets_audited=len(future), targets_inside=len(grouped),
                            added_tetrahedra=size_after-old, next_fan_length=length,
                            next_max_blue_uses=multiplicity, next_targets_audited=len(remaining))
    raise ValueError('No suitable station for this requested fixture')


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--count', type=int, default=30)
    parser.add_argument('--seed', type=int, default=23)
    parser.add_argument('--equal-blue-flanks', action='store_true')
    parser.add_argument('--inner-anchor', action='store_true')
    a = parser.parse_args()
    print(json.dumps(fixture(a.count, a.seed, a.equal_blue_flanks, a.inner_anchor), indent=2))
