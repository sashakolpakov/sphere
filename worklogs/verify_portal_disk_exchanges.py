"""Construct replacement green disks from a cut of the capped planar diagram."""

from collections import Counter, defaultdict
from itertools import combinations, pairwise, permutations

from verify_batched_portal_tree_cuts import cycles
from verify_multiband_green_paths import build_insertions, disk_regions, ordered_slots


class Components:
    def __init__(self, vertices):
        self.parents = {v: v for v in vertices}

    def root(self, v):
        while v != self.parents[v]:
            self.parents[v] = self.parents[self.parents[v]]
            v = self.parents[v]
        return v

    def join(self, u, v):
        u, v = self.root(u), self.root(v)
        if u == v:
            return False
        self.parents[u] = v
        return True


def ribbon(band_order, rows, chords):
    rotations = {}
    owner = {}
    for side, order in enumerate(band_order):
        regions = disk_regions(order, rows, chords[side], side)
        for band in order:
            lanes = range(len(rows[band]) + 1)
            for i in reversed(lanes) if side else lanes:
                d = (side, band, i)
                v = regions[band, i]
                owner[d] = v
                rotations.setdefault(v, []).append(d)
    return owner, rotations


def mate(d):
    side, band, i = d
    return 1 - side, band, i


def contours(rotations):
    rotation = {}
    for darts in rotations.values():
        rotation.update(zip(darts, darts[1:] + darts[:1]))
    return cycles({d: rotation[mate(d)] for d in rotation})


def make_graph(natural, outer, rows, chords):
    owner, rotations = ribbon(ordered_slots(natural, outer), rows, chords)
    cuffs = contours(rotations)
    face = {d: index for index, c in enumerate(cuffs) for d in c}
    assert len(cuffs) == 2 * len(natural) + 1
    # The two corners beside each green passage meet its two different cuffs.
    port_cuffs = {}
    for band, row in rows.items():
        for i, port in enumerate(row):
            pair = tuple(sorted((face[1, band, i], face[0, band, i + 1])))
            assert pair[0] != pair[1]
            port_cuffs[port] = pair
    for table in chords:
        assert all(port_cuffs[p] == port_cuffs[q] for p, q in table)
    matching = set(port_cuffs.values())
    assert len(matching) == len(natural)
    assert len({c for pair in matching for c in pair}) == 2 * len(natural)
    lanes = {
        (b, i): tuple(sorted((face[d], face[mate(d)])))
        for d in face
        for side, b, i in [d]
        if not side
    }
    weight = Counter()
    for (b, _), ends in lanes.items():
        weight[ends] += 1 + b % 2
    return owner, rotations, face, lanes, matching, weight


def extend_forest(cuffs, matching, weight, priority=None):
    # A forest after identifying each original pair lifts to protected cuff
    # components. Every bundle internal to such a component can also be kept.
    fold = Components(cuffs)
    separate = Components(cuffs)
    for u, v in matching:
        assert fold.join(u, v)
    order = (
        sorted(weight, key=lambda e: (-weight[e], e)) if priority is None else priority
    )
    for u, v in order:
        if fold.join(u, v):
            assert separate.join(u, v)
    return {e for e in weight if separate.root(e[0]) == separate.root(e[1])}


def exchange(natural, outer, rows, chords, priority=None):
    owner, rotations, face, lanes, matching, weight = make_graph(
        natural, outer, rows, chords
    )
    cuffs = set(face.values())
    protected = extend_forest(cuffs, matching, weight, priority)
    heavy = Components(cuffs)
    light = Components(rotations)
    for (band, lane), ends in lanes.items():
        if ends in protected:
            heavy.join(*ends)
        else:
            light.join(owner[0, band, lane], owner[1, band, lane])
    exposed = {
        v: [d for d in darts if lanes[d[1:]] not in protected]
        for v, darts in rotations.items()
    }
    circuits = contours(exposed)
    prices = [sum(1 + d[1] % 2 for d in c) for c in circuits]
    boundary = []
    for c in circuits:
        edges = {
            (("cuff", heavy.root(face[d])), ("region", light.root(owner[d]))) for d in c
        }
        assert len(edges) == 1
        boundary.append(edges.pop())
    for vertex, darts in exposed.items():
        if not darts:
            cuff = {heavy.root(face[d]) for d in rotations[vertex]}
            assert len(cuff) == 1
            boundary.append((("cuff", cuff.pop()), ("region", vertex)))
    nodes = {node for endpoints in boundary for node in endpoints}
    tree = Components(nodes)
    assert len(boundary) == len(nodes) - 1 and all(tree.join(*e) for e in boundary)
    completed = Components(nodes)
    for u, v in matching:
        assert completed.join(("cuff", heavy.root(u)), ("cuff", heavy.root(v)))
    omitted_costs = prices + [0] * (len(boundary) - len(circuits))
    selected = []
    for i in sorted(range(len(boundary)), key=omitted_costs.__getitem__, reverse=True):
        if not completed.join(*boundary[i]):
            assert i < len(circuits)
            selected.append(circuits[i])
    assert len(selected) == len(natural)
    used = sorted(d for c in selected for d in c)
    index = {d: i for i, d in enumerate(used)}
    next_rows = {
        b: [
            index[d]
            for j in range(len(row) + 1)
            for d in [(0, b, j), (1, b, j)]
            if d in index
        ]
        for b, row in rows.items()
    }
    next_chords = [[], []]
    for c in selected:
        for d, nxt in zip(c, c[1:] + c[:1]):
            next_chords[1 - d[0]].append((index[d], index[nxt]))
    for side, order in enumerate(ordered_slots(natural, outer)):
        disk_regions(order, next_rows, next_chords[side], side)
    paid = sum((1 + b % 2) * len(row) for b, row in next_rows.items())
    cut_weight = sum(w for e, w in weight.items() if e not in protected)
    assert sum(prices) == 2 * cut_weight and paid <= 2 * cut_weight
    return next_rows, next_chords, paid, cut_weight


def optimal_exchange(natural, outer, rows, chords):
    import networkx as nx

    owner, _rotations, face, _lanes, matching, weight = make_graph(
        natural, outer, rows, chords
    )
    graph = nx.Graph()
    graph.add_nodes_from(face.values())
    for (u, v), w in weight.items():
        if u != v:
            graph.add_edge(u, v, capacity=w)
    tree = nx.gomory_hu_tree(graph, capacity="capacity")
    cuffs = set(face.values())
    quotient = Components(cuffs)
    for u, v in matching:
        assert quotient.join(u, v)
    ranked = sorted(
        (
            (data["weight"], min(u, v), max(u, v))
            for u, v, data in tree.edges(data=True)
        ),
        reverse=True,
    )
    chosen = {}
    for value, u, v in ranked:
        if not quotient.join(u, v):
            chosen[u, v] = value
    assert len(chosen) == len(natural)

    # Every retained tree edge produces a fundamental cut circle. Its
    # crossings along one co-core segment follow the tree path between the
    # segment ends. Each face sees either zero or two ends of that circle.
    turns = defaultdict(list)
    next_rows = {}
    port = 0
    for band, row in rows.items():
        next_rows[band] = []
        for j in range(len(row) + 1):
            plus, minus = (0, band, j), (1, band, j)
            path = nx.shortest_path(tree, face[plus], face[minus])
            for u, v in pairwise(path):
                cut = tuple(sorted((u, v)))
                if cut in chosen:
                    next_rows[band].append(port)
                    for d in (plus, minus):
                        turns[owner[d], cut].append(port)
                    port += 1
    next_chords = [[], []]
    for (region, _), ends in turns.items():
        assert len(ends) == 2
        next_chords[region[0]].append(tuple(ends))
    for side, order in enumerate(ordered_slots(natural, outer)):
        disk_regions(order, next_rows, next_chords[side], side)
    paid = sum((1 + b % 2) * len(row) for b, row in next_rows.items())
    assert paid == sum(chosen.values())

    # Integrate the remaining cycle rank between successive cut values.
    thresholds = sorted({0, *(value for value, _, _ in ranked)})
    area = 0
    for start, stop in pairwise(thresholds):
        blocks = Components(cuffs)
        for value, u, v in ranked:
            if value > start:
                blocks.join(u, v)
        deficit = sum(not blocks.join(u, v) for u, v in matching)
        area += (stop - start) * deficit
    assert area == paid
    return next_rows, next_chords, paid


def exact_cut_basis(face, matching, weight):
    # Exhaust all bipartitions, disregarding geometry and laminarity.
    cuffs = sorted(set(face.values()))
    ids = sorted(matching)
    cheapest = {}
    for k in range(1, len(cuffs)):
        for subset in combinations(cuffs[1:], k):
            inside = set(subset)
            bits = sum(
                1 << j for j, (u, v) in enumerate(ids) if (u in inside) != (v in inside)
            )
            if bits:
                price = sum(
                    w for (u, v), w in weight.items() if (u in inside) != (v in inside)
                )
                cheapest[bits] = min(cheapest.get(bits, price), price)
    pivots = {}
    total = 0
    for bits, price in sorted(cheapest.items(), key=lambda entry: entry[1]):
        while bits:
            lead = bits.bit_length()
            if lead not in pivots:
                pivots[lead] = bits
                total += price
                break
            bits ^= pivots[lead]
    assert len(pivots) == len(matching)
    return total


def check_group(natural, rows, chords):
    from verify_two_tree_sphere_registrations import presentation

    partners = [
        {x: y for p, q in table for x, y in ((p, q), (q, p))} for table in chords
    ]
    bands = {x: b for b, row in rows.items() for x in row}
    unseen = set(bands)
    words = []
    while unseen:
        start = x = min(unseen)
        side = 0
        word = []
        while x in unseen:
            unseen.remove(x)
            b = bands[x]
            if b % 2:
                word.append((1 - 2 * side) * (1 + natural.index((b + 1) // 2)))
            side = 1 - side
            x = partners[side][x]
        assert x == start and side == 0
        words.append(word)
    assert len(words) == len(natural)
    group = presentation(len(natural), words)
    group.simplify()
    assert group.countGenerators() == 0


def exact_barrier(face, matching, weight):
    cuffs = set(face.values())
    edges = [e for e in weight if e[0] != e[1]]
    # Exhaust every possible skeleton in the contracted graphic matroid.
    best = sum(weight.values())
    for forest in combinations(edges, len(matching)):
        union = Components(cuffs)
        plain = Components(cuffs)
        for u, v in matching:
            union.join(u, v)
        if all(union.join(u, v) for u, v in forest):
            for u, v in forest:
                plain.join(u, v)
            best = min(
                best,
                sum(
                    w for (u, v), w in weight.items() if plain.root(u) != plain.root(v)
                ),
            )
    return best


def main():
    cases = 0
    for h in range(1, 6):
        natural = tuple(range(1, h + 1))
        for outer in permutations(natural):
            rows, chords, old_cost, _ = build_insertions(outer)
            _, _, face, _, matching, weight = make_graph(natural, outer, rows, chords)
            optimal, disks, value = optimal_exchange(natural, outer, rows, chords)
            check_group(natural, optimal, disks)
            assert value <= old_cost
            if h <= 4:
                assert value == exact_cut_basis(face, matching, weight)
            for order in (None, sorted(weight)):
                new, arcs, paid, barrier = exchange(natural, outer, rows, chords, order)
                check_group(natural, new, arcs)
                assert value <= paid
                if h <= 3:
                    optimum = exact_barrier(face, matching, weight)
                    assert optimum <= min(paid, barrier, old_cost)
                if h <= 4:
                    # Rebase again on the newly drawn system in the same physical bands.
                    again, disks, _, _ = exchange(natural, outer, new, arcs)
                    check_group(natural, again, disks)
                cases += 1
    print(f"{cases} geometric exchanges with the new normal generators checked")


if __name__ == "__main__":
    main()
