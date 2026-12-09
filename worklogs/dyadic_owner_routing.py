"""Sparse native chords shorten both banks of a freshly traversed lookup path.

The local distance guarantee is checked. No amortized bound over all writes is
claimed: old lookup vertices can split and their off-path branches separate.
"""
from collections import defaultdict, deque
from random import Random

import regina as R

from iterated_owner_resets import Carrier, advance, arc, live_gaps, vertex
from verify_lazy_fan_chords import mark_new_row, stage_archive


def lookup_distances(carrier, root_owner, *, allow_aliases=False):
    v, b = vertex(carrier.v), vertex(carrier.b)
    roots = set()
    for i in root_owner:
        tet, opposite = carrier.pages[i]
        roots.add(arc(carrier.tri, tet.triangle(opposite), v, b)[0])
    assert len(roots) == 1, 'The sequential source block lost its common direction'
    root, = roots
    active, gaps = live_gaps(carrier)
    lookup_gaps = set()
    for i in carrier.seeds:
        tet, opposite = carrier.pages[i]
        edge = arc(carrier.tri, tet.triangle(opposite), v, b)
        if active in edge[:2]:
            lookup_gaps.add(gaps.get(edge[2]))
    assert len(lookup_gaps) <= 1, 'Live lookup pages use different target gaps'
    valid_gaps = lookup_gaps or (set(gaps.values()) if active is not None else {None})
    allowed = {b}
    for i, j, m in carrier.records:
        allowed.update((vertex(carrier.owners[i]), vertex(m)))
    allowed.update(vertex(h) for h in carrier.hubs)
    graph = defaultdict(list)
    for face in carrier.tri.triangles():
        names = [face.vertex(i).index() for i in range(3)]
        if names.count(v) != 1 or (not allow_aliases and len(set(names)) != 3):
            continue
        ends = [x for x in names if x != v]
        if not set(ends) <= allowed:
            continue
        edge = arc(carrier.tri, face, v, ends[0])
        graph[edge[0]].append((edge[1], edge[2]))
        graph[edge[1]].append((edge[0], edge[2]))
    distances = {}
    for gap in valid_gaps:
        local, queue = {root: 0}, deque([root])
        while queue:
            start = queue.popleft()
            for end, face in graph[start]:
                if active in (start, end) and gaps.get(face) != gap:
                    continue
                if end not in local:
                    local[end] = local[start] + 1
                    queue.append(end)
        for node, distance in local.items():
            distances[node] = min(distances.get(node, float('inf')), distance)
    return distances


def fresh_fan_chords(carrier, left, length, stage, next_sources=(), depths=None, *, raw_aliases=False):
    """Insert a noncrossing fan of native chords from the newly merged owner."""
    tri = carrier.tri
    first = tri.size() - length
    new_owner, pole = vertex(carrier.owners[left]), vertex(carrier.v)
    assert tri.tetrahedron(first + 1).vertex(2).index() == new_owner
    mark_new_row(carrier, stage)
    distance = length - 2
    dyadic = depths is None
    if dyadic:
        depths, power = [], 1
        while power < distance:
            depths.append(power)
            power *= 2
    else:
        depths = list(depths)
        if depths != sorted(set(depths)) or any(not 0 < d < distance for d in depths):
            raise ValueError("Chord depths must be strictly increasing internal path stations")

    for depth in depths:
        # Original new-row cells and their local corner charts never disappear.
        target = tri.tetrahedron(first + length - depth)
        assert target.vertex(2).index() != new_owner
        core = target.edge(R.Edge3.edgeNumber[0][1])
        face_id = target.triangle(3).index()
        owner_ports, target_ports = [], []
        for j, emb in enumerate(core.embeddings()):
            cell, frame = emb.simplex(), emb.vertices()
            if cell.vertex(frame[2]).index() == new_owner:
                owner_ports.append(j)
            if cell.triangle(frame[3]).index() == face_id:
                target_ports.append(j)
        assert len(owner_ports) == len(target_ports) == 1
        size = tri.size()
        assert tri.zeroTwoMove(core, owner_ports[0], target_ports[0])
        assert tri.size() == size + 2
        for j in (0, 1):
            tri.tetrahedron(size + j).setDescription(
                f'chord-stage|{stage}' + ('|protected' if j == 0 else ''))
    carrier.audit()
    if not raw_aliases:
        stage_archive(carrier)

    # Both banks of each new chord are genuine one-V faces. Through the two
    # source pages and the fresh G--M--G bridge they lie within four edges of
    # the surviving source direction. Walk to a nearby chosen station; with
    # the default dyadic choice this also halves every old depth up to a constant.
    roots = list(next_sources) or [left]
    distances = lookup_distances(carrier, roots, allow_aliases=raw_aliases)
    landmarks = [0, distance] + depths
    for depth in range(distance + 1):
        index = first if depth == 0 else first + length - depth
        tet = tri.tetrahedron(index)
        for red in (0, 1):
            radial = tet.edge(R.Edge3.edgeNumber[red][2]).index()
            bound = 4 + min(abs(depth - station) for station in landmarks)
            assert distances.get(radial, float('inf')) <= bound, (depth, radial, bound)
            if dyadic:
                assert distances[radial] <= depth / 2 + 4
    return len(depths)


def paired_interleaving(keys, rng):
    """Median first; each pair of child events is independently LR or RL."""
    if not keys:
        return []
    middle = len(keys) // 2
    left = paired_interleaving(keys[:middle], rng)
    right = paired_interleaving(keys[middle+1:], rng)
    assert len(left) == len(right), 'Use a perfect binary tree size'
    output = [keys[middle]]
    for a, b in zip(left, right):
        output.extend((a, b) if rng.randrange(2) else (b, a))
    return output


def audit_unspent_target_blocks(carrier, count, target_offset=None):
    """Check physical lookup directions of consecutive untouched target keys."""
    v, b = vertex(carrier.v), vertex(carrier.b)
    if target_offset is None:
        target_offset = count
    previous, direction = None, None
    for key in range(count):
        owner = target_offset + key
        if owner not in carrier.seeds:
            continue
        tet, opposite = carrier.pages[owner]
        current = arc(carrier.tri, tet.triangle(opposite), v, b)[0]
        if previous is not None and key == previous + 1:
            assert current == direction, ('Unspent target block split', previous, key)
        previous, direction = key, current


def check(count=15, seed=1729, balanced=True, guarded=False):
    rng = Random(seed)
    targets = list(range(count))
    if balanced:
        targets = paired_interleaving(targets, rng)
    else:
        rng.shuffle(targets)
    carrier = Carrier.initial(2 * count + (2 if guarded else 0))
    source_offset, target_offset, stage_offset = (1, count + 2, 1) if guarded else (0, count, 0)
    if guarded:
        carrier, guard_cycle = advance(carrier, 0, count + 1)
        assert len(guard_cycle) == 2
        fresh_fan_chords(carrier, 0, 2, 0, range(1, count + 1))
        v, b = vertex(carrier.v), vertex(carrier.b)
        def direction(owner):
            tet, opposite = carrier.pages[owner]
            return arc(carrier.tri, tet.triangle(opposite), v, b)[0]
        source_directions = {direction(i) for i in range(1, count + 1)}
        target_directions = {direction(i) for i in range(count + 2, 2 * count + 2)}
        assert len(source_directions) == len(target_directions) == 1
        assert source_directions.isdisjoint(target_directions)
    lengths, chords = [], []
    for left, target in enumerate(targets):
        source = source_offset + left
        carrier, cycle = advance(carrier, source, target_offset + target)
        audit_unspent_target_blocks(carrier, count, target_offset)
        lengths.append(len(cycle))
        chords.append(fresh_fan_chords(carrier, source, len(cycle), stage_offset + left,
                                      range(source + 1, source_offset + count)))
    return dict(targets=targets, route_lengths=lengths, chords=chords,
                guarded=guarded, total_length=sum(lengths) + (2 if guarded else 0), total_chords=sum(chords),
                tetrahedra=carrier.tri.size())


if __name__ == '__main__':
    import argparse, json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--count', type=int, default=15)
    parser.add_argument('--seed', type=int, default=1729)
    parser.add_argument('--random-order', action='store_true')
    parser.add_argument('--guarded', action='store_true')
    args = parser.parse_args()
    print(json.dumps(check(args.count, args.seed, not args.random_order, args.guarded), indent=2))
