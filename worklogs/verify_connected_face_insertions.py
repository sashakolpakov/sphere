"""Rebuild connected face sets from a single rooted region of lune tetrahedra."""

from collections import deque
from itertools import combinations

from regina import engine as R

from verify_lune_cut_mergers import cut_partitions
from verify_single_flag_lune_chain import angular_sites, cross, face_side, other


def side_key(site):
    face, side = face_side(site)
    return face.index(), side


def move_with_routes(table, first, second, routes):
    sites = [face_side(first), face_side(second)]
    pairs = []
    for face, _ in sites:
        emb = face.front()
        a, f = emb.simplex(), emb.face()
        gluing = a.adjacentGluing(f)
        pairs.append((a, f, a.adjacentTetrahedron(f), gluing[f], gluing))
    assert sites[0][0] != sites[1][0] and sites[0][0].edge(sites[0][1]) == sites[1][0].edge(sites[1][1])
    assert table.move02(*sites[0], *sites[1])
    for a, f, b, g, old_map in pairs:
        left, right = a.adjacentTetrahedron(f), b.adjacentTetrahedron(g)
        ga, gb = a.adjacentGluing(f), b.adjacentGluing(g)
        inside = next(i for i in range(4) if left.adjacentTetrahedron(i) == right
                      and (left.index(), i) not in routes)
        join = left.adjacentGluing(inside)
        enter = R.Perm4(ga[f], inside)
        leave = gb * old_map * ga.inverse() * enter.inverse() * join.inverse()
        for tet, facet, mapping in ((left, ga[f], enter), (right, join[inside], leave)):
            assert (tet.index(), facet) not in routes and (tet.index(), mapping[facet]) not in routes
            routes[tet.index(), facet] = mapping
            routes[tet.index(), mapping[facet]] = mapping.inverse()


def support_stars(table, chosen, root):
    # Grow a tree in the face-edge incidence graph. Each used carrier occurs once.
    waiting = deque([root])
    seen, carriers, stars = {root}, set(), []
    while waiting:
        face = waiting.popleft()
        f = table.triangle(face)
        for a in range(3):
            e = f.edge(a).index()
            if e in carriers:
                continue
            carriers.add(e)
            children = [x for x in sorted(chosen - seen)
                        if any(table.triangle(x).edge(i).index() == e for i in range(3))]
            if children:
                stars.append((e, face, children))
                waiting.extend(children)
                seen.update(children)
    return stars if seen == chosen else None


def active_start(entry, local, passive):
    # The central edge has two tetrahedra, attached by compatible face maps.
    centre = tuple(R.Edge3.edgeVertex[local])
    carrier = tuple(i for i in range(4) if i not in centre)
    if not passive:
        return entry, centre, carrier
    f = carrier[0]
    change = entry.adjacentGluing(f)
    return (entry.adjacentTetrahedron(f), tuple(sorted(change[v] for v in centre)),
            tuple(sorted(change[v] for v in carrier)))


def read_sequence(entry, frame, preceding, following):
    local, passive, gate_bit = frame
    tet, centre, carrier = active_start(entry, local, passive)
    current = tet, (*carrier, centre[1 - gate_bit], centre[gate_bit])
    before = []
    site = current
    for _ in range(preceding):
        site = cross(other(site))
        before.append(site)
    chain = list(reversed(before)) + [current]
    site = current
    for _ in range(following):
        site = other(cross(site))
        chain.append(site)
    cells, wires = [], {}
    for a, p in chain:
        b = a.adjacentTetrahedron(p[0])
        change = a.adjacentGluing(p[0])
        assert b == a.adjacentTetrahedron(p[1])
        assert change == a.adjacentGluing(p[1])
        for f in (p[2], p[3]):
            wires[a.index(), f] = b, change
            wires[b.index(), change[f]] = a, change.inverse()
        cells.extend((a,b))
    assert len(set(t.index() for t in cells)) == len(cells)
    return cells, wires, chain


def chain_record(table, first, expected):
    owner = {}
    for i, chain in enumerate(expected):
        for j, (tet, p) in enumerate(chain):
            partner = tet.adjacentTetrahedron(p[0])
            owner[tet.index()] = i, j, False
            owner[partner.index()] = i, j, True

    included = {owner[first][0]}
    waiting = deque([table.tetrahedron(first)])
    record = []
    while waiting:
        entry = waiting.popleft()
        i, j, passive = owner[entry.index()]
        chain = expected[i]
        active, p = chain[j]
        if passive:
            change = active.adjacentGluing(p[0])
            ends = (change[p[2]], change[p[3]])
        else:
            ends = p[2:]
        local = R.Edge3.edgeNumber[ends[0]][ends[1]]
        active_again, centre, _ = active_start(entry, local, passive)
        assert active == active_again
        frame = local, passive, centre.index(p[3])
        preceding, following = j, len(chain)-1-j
        cells, _, _ = read_sequence(entry, frame, preceding, following)
        assert {t.index() for t in cells} == {idx for idx,(label,_,_) in owner.items() if label == i}
        outgoing = set()
        for idx, t in enumerate(cells):
            for f in range(4):
                other_tet = t.adjacentTetrahedron(f)
                found = owner.get(other_tet.index())
                if found is not None and found[0] not in included:
                    included.add(found[0])
                    outgoing.add(4*idx+f)
                    waiting.append(other_tet)
        record.append((frame, preceding, following, outgoing))
    assert len(included) == len(expected)
    return record


def decode_chain_record(table, first, record):
    waiting = deque([table.tetrahedron(first)])
    result, children = {}, []
    for frame, preceding, following, outgoing in record:
        cells, wires, chain = read_sequence(waiting.popleft(), frame, preceding, following)
        children.extend(chain)
        assert set(result).isdisjoint(wires)
        result.update(wires)
        for slot in sorted(outgoing):
            idx, f = divmod(slot, 4)
            waiting.append(cells[idx].adjacentTetrahedron(f))
    assert not waiting
    return result, children


def check(sig, chosen, root=0):
    table = R.Triangulation3.fromIsoSig(sig)
    stars = support_stars(table, chosen, root)
    if stars is None:
        return None
    n = table.size()
    marked_routes = {}
    addresses = {}
    old = {}
    affected = set()
    for face in table.triangles():
        for emb in face.embeddings():
            tet, facet = emb.simplex(), emb.face()
            key = tet.index(), facet
            old[key] = (tet.adjacentTetrahedron(facet).index(), tet.adjacentGluing(facet))
            if face.index() in chosen:
                affected.add(key)
        emb = face.front()
        for i in range(3):
            p = emb.vertices()
            # Tuple stores two carrier endpoints, third face corner, opposite corner.
            frame = tuple(p[j] for j in ((i + 1) % 3, (i + 2) % 3, i, 3))
            addresses[face.index(), face.edge(i).index()] = (emb.simplex(), frame)

    gold_chains = []
    for e, parent, children in stars:
        chain = []
        entry = addresses[parent, e]
        carrier_face, side = face_side(entry)
        carrier = carrier_face.edge(side)
        walk = angular_sites(carrier)
        lookup = {side_key(site): j for j, site in enumerate(walk)}
        start = lookup[side_key(entry)]
        targets = [lookup[side_key(addresses[child, e])] for child in children]
        for j in sorted(targets, key=lambda j: (j - start) % len(walk)):
            target = walk[j]
            move_with_routes(table, entry, target, marked_routes)
            entry = cross(target)
            chain.append((entry[0].index(), entry[1]))
        gold_chains.append(chain)

    assert table.size() == n + 2 * (len(chosen) - 1) and table.isSphere() and table.countVertices() == 1
    assert not cut_partitions(table)
    root_old, frame = next(site for (f, _), site in addresses.items() if f == root)
    root_tet, root_facet = root_old.index(), frame[3]
    expected_sites = []
    for e, _, children in stars:
        for child in children:
            original_tet, p = addresses[child, e]
            t = original_tet.index()
            j, old_change = old[t, p[3]]
            expected_sites.extend(((child, t, p), (child, j, tuple(old_change[i] for i in p))))
    iso = table.randomiseLabelling(False)
    translated_routes = {}
    for (t, f), perm in marked_routes.items():
        change = iso.facetPerm(t)
        translated_routes[iso.simpImage(t), change[f]] = change * perm * change.inverse()
    marked = {t for t, _ in translated_routes}
    old_root = table.tetrahedron(iso.simpImage(root_tet))
    first = old_root.adjacentTetrahedron(iso.facetPerm(root_tet)[root_facet]).index()
    assert first in marked
    chains = [[(table.tetrahedron(iso.simpImage(t)), tuple(iso.facetPerm(t)[j] for j in p))
               for t, p in chain] for chain in gold_chains]
    record = chain_record(table, first, chains)
    assert sum(len(outgoing) for _, _, _, outgoing in record) == len(chains)-1
    compressed, reported = decode_chain_record(table, first, record)
    # Decode every birth site's parameter side; merely tracing physical edges
    # would fail to distinguish repeated occurrences in a folded triangle.
    expected_ids = {}
    for child, k, frame in expected_sites:
        change = iso.facetPerm(k)
        key = iso.simpImage(k), change[frame[3]], tuple(sorted(change[i] for i in frame[:2]))
        expected_ids[key] = child
    found_children = []
    for active in reported:
        current, p = cross(active)
        while (current.index(), p[3]) in compressed:
            partner, change = compressed[current.index(), p[3]]
            current, p = cross((partner, tuple(change[i] for i in p)))
        found_children.append(expected_ids[current.index(), p[3], tuple(sorted(p[:2]))])
    assert sorted(found_children) == sorted(chosen - {root})
    stack, seen = [first], {first}
    while stack:
        t = table.tetrahedron(stack.pop())
        for f in range(4):
            j = t.adjacentTetrahedron(f).index()
            if j in marked and j not in seen:
                stack.append(j)
                seen.add(j)
    assert seen == marked
    for (t, f), (j, perm) in old.items():
        a, cf = table.tetrahedron(iso.simpImage(t)), iso.facetPerm(t)[f]
        current, composite = a.adjacentTetrahedron(cf), a.adjacentGluing(cf)
        assert (current.index() in marked) == ((t, f) in affected)
        current2, composite2 = current, composite
        while (current2.index(), composite2[cf]) in compressed:
            partner, wiring = compressed[current2.index(), composite2[cf]]
            next_facet = wiring[composite2[cf]]
            composite2 = partner.adjacentGluing(next_facet) * wiring * composite2
            current2 = partner.adjacentTetrahedron(next_facet)
        assert current2.index() == iso.simpImage(j)
        assert composite2 == iso.facetPerm(j) * perm * iso.facetPerm(t).inverse()
        while current.index() in marked:
            route = translated_routes[current.index(), composite[cf]]
            composite = route * composite
            out = composite[cf]
            composite = current.adjacentGluing(out) * composite
            current = current.adjacentTetrahedron(out)
        assert current.index() == iso.simpImage(j)
        assert composite == iso.facetPerm(j) * perm * iso.facetPerm(t).inverse()
    return len(stars), max(len(children) for _, _, children in stars)


def main():
    counts = [0, 0, 0]
    for sig in ('eLPkbcdddacvow', 'bkaagj'):
        table = R.Triangulation3.fromIsoSig(sig)
        assert table.isSphere() and table.countVertices() == 1 and not cut_partitions(table)
        for k in range(2, table.countTriangles() + 1):
            for tail in combinations(range(1, table.countTriangles()), k - 1):
                result = check(sig, {0, *tail})
                if result:
                    carriers, width = result
                    counts[0] += 1
                    counts[1] += carriers > 1
                    counts[2] += carriers > 1 and width > 1
    assert counts[1] and counts[2]
    print(f'{counts[0]} supports recovered, {counts[1]} using multiple edges, {counts[2]} also branching.')


if __name__ == '__main__':
    main()
