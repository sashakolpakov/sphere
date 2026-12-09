"""Use a complete far-bank star at every native matching write and erase all unused half-cores."""
from collections import Counter
import json
from random import Random

import regina as R

from dyadic_owner_routing import audit_unspent_target_blocks
from edge_cycle_filling import fill_edge_cycle
from iterated_owner_resets import Carrier, arc, reverse, vertex
from maintained_owner_routes import face_addresses, gap_audit, ideal_tree, path_to, port, prune, root_paths

EDGE = R.Edge3.edgeNumber


def red_vector(carrier):
    tri = carrier.tri
    red = {vertex(carrier.v)} | {vertex(c) for c in carrier.hubs}
    return (len(red),) + tuple(sum(all(face.vertex(j).index() in red for j in range(n))
                                   for face in faces)
                               for n, faces in ((2, tri.edges()), (3, tri.triangles()),
                                                (4, tri.tetrahedra())))


def write(carrier, tree, left, right, sources, targets):
    before_reset = red_vector(carrier)
    ideal, tree = ideal_tree(carrier, tree, left, right)
    before = red_vector(ideal)
    reset_delta = tuple(i-j for i, j in zip(before, before_reset))
    first, last = port(ideal, left), reverse(port(ideal, right))
    assert first[1] == last[0]
    gap_audit(ideal, tree | {first[2], last[2]})
    root = first[0]
    _, parents = root_paths(ideal, tree, root)
    route = path_to(parents, last[1])
    cycle = [first, last] + [reverse(e) for e in reversed(route)]
    v = vertex(ideal.v)
    hubs = {vertex(c) for c in ideal.hubs}
    typed = Counter()
    use = Counter()
    for _, _, _, (i, at, u, w) in cycle:
        tet = ideal.tri.tetrahedron(i)
        assert tet.vertex(at).index() == v
        tips = [tet.vertex(x).index() for x in (u, w)]
        typed[sum(t in hubs for t in tips)] += 1
        use[tet.edge(EDGE[u][w]).index()] += 1
    assert max(use.values()) <= 4
    retained = face_addresses(ideal.tri, tree - {e[2] for e in route})
    offset, length = ideal.tri.size(), len(cycle)
    out = fill_edge_cycle(ideal.tri, [e[3] for e in cycle], materialize_hub=True)
    final = ideal.transport(out, lambda t: out.tetrahedron(t.index()))
    far_block = 1
    if sources:
        near_root = port(final, sources[0])[0]
        near_block, = [j for j in (0, 1)
                       if out.tetrahedron(offset+j*length).edge(EDGE[j][2]).index() == near_root]
        far_block = 1 - near_block
    near_block = 1 - far_block
    for bank in (0, 1):
        for i in range(length):
            tet = out.tetrahedron(offset+bank*length+i)
            tet.setDescription(f'one-side|{left}|{bank}|{near_block}|{i}')
    private = out.tetrahedron(offset+near_block*length), far_block
    final.hubs.append(private)
    h = (typed[1] + 2*typed[2])//2
    expected = (1, 2+2*h, 2*h+2*typed[2], 2*typed[2])
    delta = tuple(a-b for a, b in zip(red_vector(final), before))
    assert delta == expected, (delta, expected)
    final.audit()
    if not sources:
        return final, set(), length, typed, reset_delta

    # Near bank uses the complete old route, and the first native closing page.
    # The far star has a separate triangular spoke to every old station and to G.
    updated = {out.tetrahedron(sides[0][0]).triangle(sides[0][1]).index()
               for sides in retained.values()}
    for i in (0, *range(2, length)):
        updated.add(out.tetrahedron(offset+near_block*length+i).triangle(far_block).index())
    for i in range(length):
        updated.add(out.tetrahedron(offset+far_block*length+i).triangle(3).index())
    g, mid, v = vertex(final.owners[left]), vertex(final.records[-1][2]), vertex(final.v)
    bridge = {}
    for face in out.triangles():
        if {face.vertex(k).index() for k in range(3)} == {g, mid, v}:
            step = arc(out, face, v, g)
            bridge.setdefault(step[:2], face.index())
    assert len(bridge) == 2
    updated.update(bridge.values())
    roots = {port(final, i)[0] for i in sources}
    assert len(roots) == 1
    root, = roots
    updated = prune(final, updated, root, {port(final, i)[0] for i in targets})
    gap_audit(final, updated)
    _, new_parents = root_paths(final, updated, root)
    forbidden = {t.edge(EDGE[0][1]).index() for t, _ in final.hubs}
    assert forbidden.isdisjoint(new_parents)
    return final, updated, length, typed, reset_delta


def refund(carrier, lengths):
    tri = carrier.tri
    for stage in reversed(range(len(lengths))):
        tet, corner = carrier.hubs[-1]
        assert tet.description().startswith(f'one-side|{stage}|')
        unused = tet.edge(EDGE[0][1])
        star = {emb.simplex().index() for emb in unused.embeddings()}
        near_cells = [t for t in tri.tetrahedra()
                      if t.description().startswith(f'one-side|{stage}|')
                      and t.description().split('|')[2] == t.description().split('|')[3]]
        assert star == {t.index() for t in near_cells} and len(star) == lengths[stage]
        # Every upper edge is a distinct original private spoke; every lower
        # edge is a different direction on this one birth bank.
        bigons = [(t.edge(EDGE[corner][2]).index(), t.edge(EDGE[1-corner][2]).index())
                  for t in near_cells]
        assert len({i for i, _ in bigons} | {j for _, j in bigons}) == 2*len(star)
        bounds = [(t.triangle(corner).index(), t.triangle(1-corner).index()) for t in near_cells]
        assert len({i for i, _ in bounds} | {j for _, j in bounds}) == 2*len(star)
        assert tri.hasCollapseEdge(unused)
        carrier.hubs.pop()
        size = tri.size()
        assert tri.collapseEdge(unused) and tri.size() == size-len(star)
        carrier.audit()


def check(count=10, seed=23, prefix=()):
    carrier = Carrier.initial(2*count)
    targets = list(range(count, 2*count))
    Random(seed).shuffle(targets)
    if len(set(prefix)) != len(prefix) or any(x not in range(count) for x in prefix):
        raise ValueError("The selected prefix must use distinct sites in range(count)")
    given = [count + x for x in prefix]
    targets = given + [x for x in targets if x not in given]
    tree, lengths, kinds, resets = set(), [], Counter(), Counter()
    for left, right in enumerate(targets):
        carrier, tree, n, charges, reset_delta = write(carrier, tree, left, right,
                                          list(range(left+1, count)), targets[left+1:])
        lengths.append(n)
        kinds.update(charges)
        resets[reset_delta] += 1
        audit_unspent_target_blocks(carrier, count)
    size = carrier.tri.size()
    refund(carrier, lengths)
    assert size-carrier.tri.size() == sum(lengths)
    v = vertex(carrier.v)
    observed = Counter(sum(t.vertex(i).index() == v for i in range(4))-2
                       for t in carrier.tri.tetrahedra() if t.description().startswith('one-side|'))
    assert observed == kinds
    return dict(keys=count, order=[t-count for t in targets], total_sectors=sum(lengths),
                removed_half_cells=size-carrier.tri.size(), surviving_2R=kinds[0],
                surviving_3R=kinds[1], surviving_4R=kinds[2],
                reset_red_vector_changes=[[list(delta), n] for delta, n in resets.items()],
                old_hub_occurrences=(kinds[1]+2*kinds[2])//2)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--count', type=int, default=10)
    parser.add_argument('--seed', type=int, default=23)
    parser.add_argument('--prefix', nargs='*', type=int, default=())
    a = parser.parse_args()
    print(json.dumps(check(a.count, a.seed, a.prefix), indent=2))
