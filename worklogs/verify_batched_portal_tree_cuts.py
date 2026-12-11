"""Realize peripheral batch cuts in the actual two portal disks."""

from collections import defaultdict, deque
from itertools import combinations_with_replacement, permutations, product
from math import comb

from verify_multiband_green_paths import build_insertions, disk_regions, ordered_slots


def add_terminals(order, gaps):
    """Negative entries are temporary sites, named separately on each shore."""
    by_gap = defaultdict(list)
    for j, gap in enumerate(gaps):
        by_gap[gap].append(-1 - j)
    result = []
    for i, old in enumerate(order):
        result.extend(by_gap[i])
        result.append(old)
    return result + by_gap[len(order)]


def noncrossing_pairs(points):
    if not points:
        yield ()
        return
    for i in range(1, len(points), 2):
        if points[i][0] == points[0][0]:
            continue
        for left, right in product(
            noncrossing_pairs(points[1:i]), noncrossing_pairs(points[i + 1 :])
        ):
            yield ((points[0], points[i]), *left, *right)


def cycles(successor):
    unused = set(successor)
    result = []
    while unused:
        start = min(unused)
        circuit = []
        d = start
        while d in unused:
            unused.remove(d)
            circuit.append(d)
            d = successor[d]
        assert d == start
        result.append(circuit)
    return result


def region_tree(natural, outer, strands, chords, neg_gaps, pos_gaps):
    # The fresh neutral sites have no green passages and need no terminal.
    natural_sites = add_terminals(natural, neg_gaps)
    outer_sites = add_terminals(outer, pos_gaps)
    plus = [
        0,
        *(2 * i for i in natural),
        *(2 * i - 1 if i > 0 else i for i in outer_sites),
    ]
    minus = [0]
    for i in reversed(natural_sites):
        minus.extend((2 * i, 2 * i - 1) if i > 0 else (i,))
    vertices = {}
    incident = defaultdict(list)
    for side, order in enumerate((plus, minus)):
        regions = disk_regions(order, strands, chords[side], side)
        for band in order:
            lanes = range(len(strands.get(band, [])) + 1)
            for lane in reversed(lanes) if side else lanes:
                dart = (side, band, lane)
                vertex = regions[band, lane]
                vertices[dart] = vertex
                incident[vertex].append(dart)

    terminals = [d for d in vertices if d[1] < 0]
    root = vertices[next(d for d in terminals if d[0] == 1)]
    parent = {root: None}
    todo = deque([root])
    while todo:
        vertex = todo.popleft()
        for d in incident[vertex]:
            s, b, j = d
            if b >= 0:
                other = vertices[1 - s, b, j]
                if other not in parent:
                    parent[other] = (vertex, (b, j))
                    todo.append(other)
    assert len(parent) == len(incident)
    edges = set()
    for d in terminals:
        v = vertices[d]
        while parent[v] is not None:
            v, edge = parent[v]
            if edge in edges:
                break
            edges.add(edge)
    rotation = {}
    crossing = {}
    for darts in incident.values():
        kept = [d for d in darts if d[1] < 0 or d[1:] in edges]
        rotation.update(zip(kept, kept[1:] + kept[:1]))
        for d in kept:
            s, b, j = d
            crossing[d] = d if b < 0 else (1 - s, b, j)
    boundary = cycles({d: rotation[crossing[d]] for d in rotation})
    assert len(boundary) == 1
    return (
        natural_sites,
        outer_sites,
        rotation,
        crossing,
        [d for d in boundary[0] if d[1] < 0],
        sum(1 + b % 2 for b, _ in edges),
    )


def check_leaf_relations(faces, omitted, band_for_terminal):
    words = [
        [band_for_terminal[d] for d in face if d in band_for_terminal]
        for i, face in enumerate(faces)
        if i != omitted
    ]
    killed = set()
    while words:
        for i, word in enumerate(words):
            residual = [x for x in word if abs(x) not in killed]
            if len(residual) == 1:
                killed.add(abs(residual[0]))
                words.pop(i)
                break
        else:
            raise AssertionError("peripheral relations have no fresh leaf pivot")
    assert len(killed) == len(faces) - 1


def batches(natural, outer, strands, chords, neg_gaps, pos_gaps):
    k = len(neg_gaps)
    assert k == len(pos_gaps) and k > 0
    ns, ps, rotation, crosses, terminals, weight = region_tree(
        natural, outer, strands, chords, neg_gaps, pos_gaps
    )
    new_label = {i: max(natural, default=0) - i for i in ns if i < 0}
    out_natural = [new_label.get(i, i) for i in ns]
    for matching in noncrossing_pairs(terminals):
        crossing = crosses.copy()
        pos_label = {}
        band_for_terminal = {}
        for d, e in matching:
            plus, minus = (d, e) if d[0] == 0 else (e, d)
            label = new_label[minus[1]]
            pos_label[plus[1]] = label
            band_for_terminal[plus] = label
            band_for_terminal[minus] = -label
            crossing[d], crossing[e] = e, d
        out_outer = tuple(pos_label.get(i, i) for i in ps)
        successor = {d: rotation[crossing[d]] for d in rotation}
        faces = cycles(successor)
        assert len(faces) == k + 1
        prices = [sum(2 if d[1] < 0 else 1 + d[1] % 2 for d in face) for face in faces]
        assert sum(prices) == 2 * weight + 4 * k
        omitted = prices.index(max(prices))
        for root_face in range(len(faces)):
            check_leaf_relations(faces, root_face, band_for_terminal)
        used = set(successor) - set(faces[omitted])
        first_port = 1 + max((p for row in strands.values() for p in row), default=-1)
        port = {d: first_port + i for i, d in enumerate(sorted(used))}
        next_chords = [list(c) for c in chords]
        for d in used:
            # Each outgoing passage reaches the opposite disk, then turns there.
            next_chords[crossing[d][0]].append((port[d], port[successor[d]]))
        next_strands = {}
        for old_band, row in strands.items():
            new_row = []
            for j in range(len(row) + 1):
                positive = (0, old_band, j)
                if positive in crossing:
                    new_row.extend(
                        port[d] for d in (positive, crossing[positive]) if d in used
                    )
                if j < len(row):
                    new_row.append(row[j])
            next_strands[old_band] = new_row
        for site, label in pos_label.items():
            positive = (0, site, 0)
            next_strands[2 * label - 1] = [
                port[d] for d in (positive, crossing[positive]) if d in used
            ]
            next_strands[2 * label] = []
        for side, order in enumerate(ordered_slots(out_natural, out_outer)):
            disk_regions(order, next_strands, next_chords[side], side)
        change = sum(
            (1 + b % 2) * (len(row) - len(strands.get(b, [])))
            for b, row in next_strands.items()
        )
        assert change == sum(prices) - prices[omitted]
        yield out_natural, out_outer, next_strands, next_chords, change


def check_split_regions(initial_size, natural, outer, strands, chords):
    rotations = ordered_slots(natural, outer)
    sides = [
        disk_regions(order, strands, chords[i], i) for i, order in enumerate(rotations)
    ]
    regions = set(sides[0].values()) | set(sides[1].values())
    fibres = defaultdict(set)
    for v in regions:
        side, enclosing = v
        fibres[side, tuple(j for j in enclosing if j < initial_size)].add(v)
    added = sum(len(c) - initial_size for c in chords)
    assert len(regions) - len(fibres) == added
    split = {v for group in fibres.values() if len(group) > 1 for v in group}
    assert 0 < len(split) <= 2 * added
    neutral = defaultdict(set)
    for lane, u in sides[0].items():
        b, _ = lane
        if b <= 2 * initial_size and b % 2 == 0:
            v = sides[1][lane]
            neutral[u].add(v)
            neutral[v].add(u)
    reached = set(split)
    for _ in range(4):
        reached |= {v for u in reached for v in neutral[u]}
    assert reached == regions


def main():
    cases = histories = repeated = 0
    for h, k in ((1, 3), (2, 3), (3, 2), (4, 1)):
        natural = tuple(range(1, h + 1))
        placements = list(combinations_with_replacement(range(h + 1), k))
        for outer in permutations(natural):
            strands, chords, _, _ = build_insertions(outer)
            for neg in placements:
                recovered = set()
                for pos in placements:
                    readings = list(batches(natural, outer, strands, chords, neg, pos))
                    assert readings
                    for ns, os, lines, arcs, _ in readings:
                        assert tuple(x for x in os if x <= h) == outer
                        assert (
                            tuple(
                                i - j
                                for j, i in enumerate(
                                    ix for ix, x in enumerate(os) if x > h
                                )
                            )
                            == pos
                        )
                        assert os not in recovered
                        recovered.add(os)
                    if h <= 2 and pos == neg:
                        second = next(
                            batches(ns, os, lines, arcs, (1, 1), (0, len(os)))
                        )
                        assert len(second[0]) == h + k + 2
                        repeated += 1
                    cases += 1
                    histories += len(readings)
                assert len(recovered) >= comb(h + k, k)
    print(
        f"{cases} pairs of gap multisets, {histories} planar matchings, {repeated} second batches"
    )

    # In the reverse seed every old gap has a specific neutral spoke to the
    # same negative region. Trace the two ends in the opposing disk rotations.
    for h in range(1, 40):
        strands = {b: [b] for b in range(1, 2 * h + 1)}
        strands[0] = []
        chords = [(2 * i, 2 * i - 1) for i in range(1, h + 1)]
        natural = tuple(range(1, h + 1))
        outer = natural[::-1]
        plus, minus = ordered_slots(natural, outer)
        p = disk_regions(plus, strands, chords, 0)
        m = disk_regions(minus, strands, chords, 1)
        hub = m[0, 0]
        assert all(m[2 * i, 1] == hub for i in natural)
        assert all(p[2 * i, 1] == p[2 * i - 1, 0] for i in natural)
        assert p[0, 0] == p[1, 1]
        if h < 9:
            k = 3
            for gaps in combinations_with_replacement(range(h + 1), k):
                *_, weight = region_tree(
                    natural, outer, strands, (chords, chords), (h,) * k, gaps
                )
                assert weight <= len(set(gaps))
    print("reverse-seed neutral lanes checked through 39 handles")

    h, block = 6, 2
    starting = tuple(range(1, h + 1))
    schedules = {
        tuple(tuple(sorted(p[i : i + block])) for i in range(0, h, block))
        for p in permutations(starting)
    }
    outcomes = set()
    for schedule in schedules:
        natural, outer = starting, starting[::-1]
        strands = {b: [b] for b in range(1, 2 * h + 1)}
        strands[0] = []
        local = [(2 * i, 2 * i - 1) for i in natural]
        chords = [local, local]
        for group in schedule:
            gaps = tuple(sorted(outer.index(site) for site in group))
            natural, outer, strands, chords, _ = next(
                batches(natural, outer, strands, chords, [len(natural)] * block, gaps)
            )
            check_split_regions(h, natural, outer, strands, chords)
        decoded = [set() for _ in schedule]
        for old in starting:
            child = outer[outer.index(old) - 1]
            assert child > h
            decoded[(child - h - 1) // block].add(old)
        assert [set(group) for group in schedule] == decoded
        outcomes.add(outer)
    assert len(outcomes) == len(schedules) == 90
    print("all 90 ordered batches recovered after three successive cuts")


if __name__ == "__main__":
    main()
