"""Physically suppress one branching lookup occurrence by adjacent radial 0–2 moves."""
from dyadic_owner_routing import audit_unspent_target_blocks
from forward_tree_model import Model
from iterated_owner_resets import Carrier, vertex
from maintained_owner_routes import face_addresses, forward_write, gap_audit, path_to, port, root_paths, target_words
from verify_lazy_fan_chords import stage_archive


def edge_handle(edge):
    emb = edge.embedding(0)
    return emb.simplex(), emb.face()


def read_edge(handle):
    tet, local = handle
    return tet.edge(local).index()


def nodes_on(parents, root, tip):
    return [root] + [arc[1] for arc in path_to(parents, tip)]


def peel(carrier, faces, source, targets, mid, count, *, raw_aliases=False, fork_arrow=None,
         child_radial=None, retain_payload=False):
    """Transfer one cyclically adjacent child. Return the remaining middle direction."""
    tri = carrier.tri
    root = port(carrier, source)[0]
    graph, parents = root_paths(carrier, faces, root)
    landing = {t: port(carrier, t)[0] for t in targets}
    payload = [y for y, end in landing.items() if end == mid]
    assert (retain_payload or not payload) and mid != root
    before = {t: nodes_on(parents, root, end) for t, end in landing.items()}
    germs = {u: edge_handle(tri.edge(u)) for u in parents if u != mid}
    parent, _, incoming, _ = parents[mid]
    spokes = {e[2]: e[1] for e in graph[mid] if e[2] != incoming}
    assert spokes

    ray_order = [e.simplex().triangle(e.vertices()[3]).index()
                 for e in tri.edge(mid).embeddings()]
    assert ray_order.count(incoming) == 1
    assert all(ray_order.count(f) == 1 for f in spokes)
    pos = ray_order.index(incoming)
    ordered = ray_order[pos + 1:] + ray_order[:pos]
    payload_pages = {port(carrier, y)[2] for y in payload}
    assert payload_pages.isdisjoint(spokes) and incoming not in payload_pages
    ordered_slots = [f for f in ordered if f in spokes or f in payload_pages]
    if payload_pages:
        positions = [j for j, f in enumerate(ordered_slots) if f in payload_pages]
        assert positions == list(range(positions[0], positions[-1] + 1))
    choices = [f for f in (ordered_slots[0], ordered_slots[-1]) if f in spokes]
    assert choices
    if child_radial is None:
        outgoing = choices[0]
    else:
        outgoing, = [f for f in set(choices)
                     if spokes[f] == child_radial]
    child = spokes.pop(outgoing)

    addresses = face_addresses(tri, faces)
    first, second = tri.triangle(incoming), tri.triangle(outgoing)
    local = lambda f: next(j for j in range(3) if f.edge(j).index() == mid)
    size, physical_degree = tri.size(), len(ray_order)
    assert tri.move02(first, local(first), second, local(second))
    assert tri.size() == size + 2
    surviving = {key: read_edge(handle) for key, handle in germs.items()}
    assert len(set(surviving.values())) == len(surviving)
    residue = {f: tri.tetrahedron(addresses[f][0][0]).triangle(addresses[f][0][1])
               for f in faces - {incoming, outgoing}}
    newfaces = {f.index() for f in residue.values()}
    # The two fresh cells share both Vac and vac, and keep the two v banks separate.
    added, pole = tri.tetrahedron(size), vertex(carrier.v)
    for t in (added, tri.tetrahedron(size + 1)):
        assert sum(t.vertex(i).index() == pole for i in range(4)) == 1
        t.setDescription('radial-transfer')
    across = [added.triangle(i) for i in range(4)
              if added.adjacentTetrahedron(i).index() == size + 1
              and any(added.vertex(j).index() == pole for j in range(4) if j != i)]
    assert len(across) == 1
    shortcut = across[0]
    if fork_arrow is not None:
        for t in (added, tri.tetrahedron(size + 1)):
            donor, = (k for k in range(4) if t.triangle(k) == shortcut)
            at_v, = (k for k in range(4) if t.vertex(k).index() == pole)
            at_b, = (k for k in range(4) if t.vertex(k).index() == vertex(carrier.b))
            recipient, = set(range(4)) - {donor,at_v,at_b}
            t.setDescription('hybrid-fork|' + '|'.join(map(str,(*fork_arrow,donor,recipient,at_v,at_b))))
    its_edges = {shortcut.edge(j).index() for j in range(3)}
    assert {surviving[parent], surviving[child]} <= its_edges
    (fresh,) = its_edges - {surviving[parent], surviving[child]}
    assert tri.edge(fresh).degree() == 2
    newfaces.add(shortcut.index())
    old_parent_pages = [tri.tetrahedron(i).triangle(f) for i, f in addresses[incoming]]
    assert len({f.index() for f in old_parent_pages}) == 2
    if payload:
        remaining = {port(carrier, y)[0] for y in payload}
        next_mid, = remaining
        assert all(next_mid in {residue[s].edge(i).index() for i in range(3)} for s in spokes)
        retained, = [f.index() for f in old_parent_pages
                     if next_mid in {f.edge(i).index() for i in range(3)}]
        newfaces.add(retained)
    elif spokes:
        # All untouched child pages meet exactly one of the two new v banks.
        candidates = set.intersection(*[{f.edge(i).index() for i in range(3)}
                                        for f in (residue[s] for s in spokes)])
        candidates -= set(surviving.values())
        options = [(f.index(), e) for f in old_parent_pages for e in candidates
                   if e in [f.edge(i).index() for i in range(3)]]
        assert len(options) == 1, options
        retained, next_mid = options[0]
        newfaces.add(retained)
    else:
        next_mid = None

    current_root = port(carrier, source)[0]
    assert current_root == surviving[root]
    _, newparents = root_paths(carrier, newfaces, current_root)
    for key, old in before.items():
        passed = mid in old
        skipped = passed and old[-1] != mid and old[old.index(mid) + 1] == child
        expected = [next_mid if u == mid else surviving[u] for u in old
                    if not (u == mid and skipped)]
        actual = nodes_on(newparents, current_root, port(carrier, key)[0])
        assert expected == actual
    carrier.audit()
    gap_audit(carrier, newfaces)
    audit_unspent_target_blocks(carrier, count)
    if not raw_aliases:
        stage_archive(carrier)
    return newfaces, next_mid, physical_degree


def compare_tree(model, carrier, faces, source, targets, count, omitted=None):
    root = port(carrier, source)[0]
    _, parents = root_paths(carrier, faces, root)
    words = target_words(carrier, parents, root, targets, carrier.records, include_b=True)
    forward, inverse = {}, {}
    for target in targets:
        actual = nodes_on(parents, root, port(carrier, target)[0])
        logical = [node for node in model.path(target-count) if omitted is None or node.token is not omitted]
        assert [node.name for node in logical] == words[target]
        assert len(logical) == len(actual)
        for node, u in zip(logical, actual):
            assert forward.setdefault(node, u) == u and inverse.setdefault(u, node) is node
    assert set(inverse) == set(parents)
    return inverse


def fixture(count=30, seed=23):
    from sparse_sentinel_routes import audit
    plan = audit(count, seed, small_degree=1)
    targets = [count + i for i in plan['order']]
    carrier, faces = Carrier.initial(2 * count), set()
    degrees = []
    model = Model(count)
    for stage, key in enumerate(targets[:-1]):
        next_sources, future = list(range(stage + 1, count)), targets[stage + 1:]
        carrier, faces, *_ = forward_write(
            carrier, faces, stage, key, next_sources, future, stage, plan['schedule'][stage])
        model.write(key-count, depths=plan['schedule'][stage])
        physical = compare_tree(model, carrier, faces, stage+1, future, count)
        root = port(carrier, stage + 1)[0]
        graph, parents = root_paths(carrier, faces, root)
        spine = set(nodes_on(parents, root, port(carrier, 2*count-1)[0]))
        ends = {port(carrier, k)[0] for k in future}
        for u in sorted(graph):
            if (u in spine or u in ends or parents[u][0] in spine or len(graph[u]) < 3
                    or u == carrier.target_rail()):
                continue
            node = physical[u]
            # Make one further base-sentinel write through the site. The first ten
            # historical writes use the sparse fixture; this continuation deliberately
            # tests both the missing station and a physical anchor on either side.
            if len(future) < 2:
                continue
            valid = []
            for target in future:
                candidate = model.path(target-count)
                if node in candidate and candidate[candidate.index(node)+1].name != node.parent.name:
                    valid.append(target)
            if not valid:
                continue
            through = valid[0]
            remaining = [t for t in future if t != through]
            next_path = model.path(through-count)
            old_depth = next_path.index(node)
            sentinel_path = set(model.path(count-1))
            lca = max(j for j, n in enumerate(next_path) if n in sentinel_path)
            next_anchors = sorted({j for j in (lca, lca+1, old_depth+1)
                                   if 0 < j < len(next_path)-1})
            assert old_depth not in next_anchors
            projected = [d - (d > old_depth) for d in next_anchors]
            omitted = node.token = object()
            d = len(graph[u]) - 1
            # This fixture checks the physical operation only; no future flag is retired.
            for _ in range(d):
                faces, u, degree = peel(carrier, faces, stage+1, future, u, count)
                degrees.append(degree)
            assert u is None
            compare_tree(model, carrier, faces, stage+1, future, count, omitted)
            carrier, faces, q, chords, multiplicity = forward_write(
                carrier, faces, stage+1, through, next_sources[1:], remaining, stage+1, projected)
            q_old, s_old = model.write(through-count, depths=next_anchors)
            assert q == q_old-1 and chords == s_old
            compare_tree(model, carrier, faces, stage+2, remaining, count, omitted)
            return dict(keys=count, seed=seed, after_writes=stage+1, children=d,
                        ambient_degrees=degrees, fixed_tetrahedra=2*d,
                        audited_remaining_targets=len(future), next_target=through-count, next_virtual_anchors=next_anchors,
                        next_physical_anchors=projected, next_virtual_length=q_old,
                        next_material_length=q, next_material_multiplicity=multiplicity,
                        audited_after_next_write=len(future)-1)
    raise ValueError('The requested fixture contains no eligible off-spine branching site')


if __name__ == '__main__':
    import json
    print(json.dumps(fixture(), indent=2))
