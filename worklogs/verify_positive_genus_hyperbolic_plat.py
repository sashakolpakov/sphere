"""Check the growing-genus sheet cactus, disk twists and fixed hyperbolic six-plat."""

from collections import deque
from itertools import permutations, product
from random import Random

from verify_symmetric_plat_sphere_covers import compose, cycles

if not __debug__:
    raise RuntimeError("Run without -O to enable the regression checks.")


def sheets(offsets, matching=None):
    m = len(offsets) + 2
    assert m >= 4 and m % 2 == 0 and all(1 <= k <= 8 for k in offsets)
    extra = 27 * m
    names = list(range(extra + 4))
    for i in range(m - 1):
        step = (0 if matching is None else 1) if i == 0 else offsets[i - 1]
        if i % 2 == 0:
            # Source centre step sends its C leaf to joint 0 of the next sink.
            names[27 * (i + 1) + 9] = 27 * i + 18 + step
        else:
            # At joints BA moves backwards along the numerical index.
            names[27 * (i + 1) + 18] = 27 * i + 9 + (-step) % 9
    if matching is not None:
        assert set(offsets) == {1}
        assert len({s for s, _ in matching}) == len({t for _, t in matching}) == len(matching)
        for source, sink in matching:
            assert 0 <= source < m // 2 and 0 <= sink < m // 2
            # Slot four is reached by (BA)^4 at either end.
            names[27 * (2 * sink + 1) + 9 + 5] = 27 * (2 * source) + 18 + 4
    # B takes joint 0 of the first sink to centre 1.
    names[extra + 2] = 27 + 18 + 1
    lookup = {v: i for i, v in enumerate(sorted(set(names), reverse=True))}
    names = [lookup[v] for v in names]
    rows = [list(range(len(lookup))) for _ in range(3)]

    def install(colour, x, y):
        a, b = names[x], names[y]
        assert a != b and rows[colour][a] == a and rows[colour][b] == b
        rows[colour][a], rows[colour][b] = b, a

    for i in range(m):
        start = 27 * i
        for j in range(9):
            install(0, start + j, start + 9 + j)
            install(1, start + 9 + j, start + (j + 1) % 9)
            install(2, start + j, start + 18 + j)
    for colour in range(3):
        install(colour, extra, extra + colour + 1)
    return tuple(map(tuple, rows))


def orbits(rows):
    unseen = set(range(len(rows[0])))
    result = []
    while unseen:
        queue = [unseen.pop()]
        reached = set(queue)
        while queue:
            v = queue.pop()
            for row in rows:
                w = row[v]
                if w in unseen:
                    unseen.remove(w)
                    reached.add(w)
                    queue.append(w)
        result.append(reached)
    return result


def decode(rows):
    a, b, c = rows
    rotation = compose(b, a)
    blocks = [block for block in orbits((a, b)) if len(block) == 18]
    owner = {v: i for i, block in enumerate(blocks) for v in block}
    exits = [{owner[c[v]]: v for v in block if c[v] in owner and owner[c[v]] != i}
             for i, block in enumerate(blocks)]
    ends = [i for i, ports in enumerate(exits) if len(ports) == 1]
    assert len(ends) == 2 and all(1 <= len(ports) <= 2 for ports in exits)
    # The source end has its contact on the BA orbit of nine C-moving centres.
    moving_centres = {v for orbit in cycles(rotation) if len(orbit) == 9 and all(c[x] != x for x in orbit)
                      for v in orbit}
    start, = [i for i in ends if next(iter(exits[i].values())) in moving_centres]
    previous, current = start, next(iter(exits[start]))
    restored = []
    while len(exits[current]) == 2:
        following, = exits[current].keys() - {previous}
        v = exits[current][previous]
        for distance in range(1, 9):
            v = rotation[v]
            if v == exits[current][following]:
                restored.append(distance)
                break
        else:
            raise AssertionError("The contacts have different BA orbits")
        previous, current = current, following
    return tuple(restored)


def decode_matching(rows):
    a, b, c = rows
    rotation = compose(b, a)
    blocks = [block for block in orbits((a, b)) if len(block) == 18]
    owner = {v: i for i, block in enumerate(blocks) for v in block}
    moving_centres = {v for orbit in cycles(rotation) if len(orbit) == 9 and all(c[x] != x for x in orbit)
                      for v in orbit}
    ports = []
    for i, block in enumerate(blocks):
        contacts = {v for v in block if c[v] in owner and owner[c[v]] != i}
        assert 1 <= len(contacts) <= 3
        source = contacts <= moving_centres
        assert source or contacts.isdisjoint(moving_centres)
        starts = [v for v in contacts if rotation[v] in contacts]
        if starts:
            incoming, = starts
            assigned = {0: incoming, 1: rotation[incoming]}
        else:
            # At the two ends only one backbone slot is populated.
            slot = 1 if source else 0
            if len(contacts) == 1:
                contact, = contacts
            else:
                step = power(rotation, 4 - slot)
                contact, = [v for v in contacts if step[v] in contacts]
            incoming = contact if slot == 0 else inverse(rotation)[contact]
            assigned = {slot: contact}
        if contacts - set(assigned.values()):
            assigned[4] = power(rotation, 4)[incoming]
        assert set(assigned.values()) == contacts
        ports.append(assigned)

    order = []
    current, = [i for i, slots in enumerate(ports) if 0 not in slots]
    while True:
        assert current not in order
        order.append(current)
        if 1 not in ports[current]:
            break
        entry = c[ports[current][1]]
        current = owner[entry]
        assert ports[current][0] == entry
    assert len(order) == len(blocks)
    rank = {block: i for i, block in enumerate(order)}
    recovered, cuts = [], []
    for at, block in enumerate(order):
        if at % 2 == 0 and 4 in ports[block]:
            v = ports[block][4]
            following = owner[c[v]]
            target = rank[following]
            assert target % 2 == 1 and ports[following][4] == c[v]
            recovered.append((at // 2, target // 2))
            cuts.append((v, c[v]))
    assert 2 * len(cuts) == sum(4 in slots for slots in ports)
    return tuple(recovered), cuts


def plat_rows():
    for level in range(13):
        if level == 0:
            yield ((2, 9), (4, 105))
        elif level % 2:
            yield ((1, 12), (3, -12), (5, 12))
        else:
            yield ((2, 18 if level <= 6 else -18), (4, 210))


def check_plat(rows):
    initial = tuple(row for row in rows for _ in range(2))
    boundary = list(initial)
    strands = list(range(6))
    for i, boxes in enumerate(plat_rows()):
        assert [j for j, _ in boxes] == ([2, 4] if i % 2 == 0 else [1, 3, 5])
        for j, exponent in boxes:
            assert abs(exponent) >= 6 and exponent % 2 == (i == 0)
            left = j - 1
            if exponent % 2:
                strands[left], strands[j] = strands[j], strands[left]
            x, y = boundary[left:j + 1]
            for _ in range(abs(exponent)):
                if exponent > 0:
                    x, y = compose(x, compose(y, x)), x
                else:
                    x, y = y, compose(y, compose(x, y))
            boundary[left:j + 1] = (x, y)
            assert tuple(boundary) == initial
    lower_pair = {strands[i]: strands[i ^ 1] for i in range(6)}
    # One alternating top/bottom component has exactly two orientation orbits.
    assert sorted(map(len, cycles(tuple(lower_pair[i ^ 1] for i in range(6))))) == [3, 3]


def check_moving_tuple(rows, genus):
    a, b, c = rows
    d = len(a)
    moved = compose(c, compose(b, c))
    assert compose(c, compose(moved, c)) == b
    for first, second in ((a, moved), (a, c), (moved, c)):
        for component in orbits((first, second)):
            edges = sum(v < row[v] for row in (first, second) for v in component)
            assert edges == len(component) - 1
    nodes = len(orbits((a, moved))) + len(orbits((moved, c)))
    assert len(orbits((a, moved, c))) == 1
    assert len(cycles(moved)) - nodes + 1 == genus

    old_tuple = (a, a, b, b, c, c)
    new_tuple = (a, a, moved, moved, c, c)
    # Use top-to-bottom order P,W,P^{-1}; check_plat replays the unchanged middle W.
    for initial, final, word in ((new_tuple, old_tuple, (3, 4) * 3),
                                 (old_tuple, new_tuple, (-4, -3) * 3)):
        boundary = list(initial)
        changes = []
        for letter in word:
            left = abs(letter) - 1
            x, y = boundary[left:left + 2]
            new_x, new_y = (compose(x, compose(y, x)), x) if letter > 0 else (y, compose(y, compose(x, y)))
            changes.append(sum(i != j for old, new in ((x, new_x), (y, new_y))
                               for i, j in zip(old, new, strict=True)))
            boundary[left:left + 2] = new_x, new_y
        assert tuple(boundary) == final
        assert sorted(changes) == [0, 0] + [2 * (d - 1)] * 4


def power(permutation, exponent):
    result = tuple(range(len(permutation)))
    for _ in range(exponent):
        result = compose(permutation, result)
    return result


def inverse(permutation):
    result = [0] * len(permutation)
    for source, target in enumerate(permutation):
        result[target] = source
    return tuple(result)


def check_monodromy(rows, m, surplus):
    a, b, c = rows
    d = len(a)
    assert d == 26 * m + 4 - surplus and len(orbits(rows)) == 1
    swaps = [sum(v < row[v] for v in range(d)) for row in rows]
    assert swaps == [9 * m + 1] * 3 and 1 - (d - sum(swaps)) == m + surplus
    ab = orbits((a, b))
    assert sorted(len(o) for o in ab if len(o) != 1) == [3] + [18] * m
    assert set(map(len, cycles(compose(a, b)))) == {1, 3, 9}
    for orbit in orbits((b, c)):
        edges = sum(v < row[v] for row in (b, c) for v in orbit)
        assert edges == len(orbit) - 1 and edges in (0, 2, 4, 6)
    isolated = power(compose(b, c), 15)
    selected, = [set(o) for o in cycles(isolated) if len(o) > 1]
    assert len(selected) == 7 and any(a[v] == v for v in selected)
    assert all(any(v != row[v] and row[v] in selected for v in selected) for row in (b, c))
    # Its normal orbit meets its A-, B-, C-translates, hence is the full transitive set.
    # A 7-cycle cannot permute nontrivial blocks nontrivially on just seven points.
    # Jordan's prime-cycle criterion applies, and an odd generator gives S_d.
    assert 7 <= d - 3 and swaps[0] % 2 == 1
    return isolated, selected


def check_path_commutator(rows, isolated, selected):
    # Additional regression for the original paths. The matching proof uses only the 7-cycle above.
    a, b, c = rows
    rotation = compose(b, a)
    for exponent in (3, 6):
        g = compose(rotation, compose(c, power(rotation, exponent)))
        if len(selected.intersection(g[v] for v in selected)) == 1:
            conjugate = compose(g, compose(isolated, inverse(g)))
            commutator = compose(compose(isolated, conjugate), inverse(compose(conjugate, isolated)))
            assert [len(o) for o in cycles(commutator) if len(o) > 1] == [3]
            break
    else:
        raise AssertionError("Missing the one-point intersection")


def check_twists(rows, m, chord_cuts):
    # Remove hanging trees from the actual sheet graph. What remains carries every essential co-core.
    graph = {v: {row[v]: i for i, row in enumerate(rows) if v != row[v]} for v in range(len(rows[0]))}
    leaves = deque(v for v, neighbours in graph.items() if len(neighbours) < 2)
    while leaves:
        v = leaves.popleft()
        for w in graph.pop(v):
            del graph[w][v]
            if len(graph[w]) == 1:
                leaves.append(w)
    assert len(graph) == 18 * m
    surplus = len(chord_cuts)
    assert sum(colour == 2 for neighbours in graph.values() for colour in neighbours.values()) == 2 * (m - 1 + surplus)
    cuts = []
    for orbit in orbits(rows[:2]):
        if len(orbit) != 18:
            continue
        ports = {v for v in orbit if len(graph[v]) == 3}
        assert 1 <= len(ports) <= 3
        seen = set()
        for entrance in ports:
            for first in (0, 1):
                v, colour = entrance, first
                segment = []
                while True:
                    w = rows[colour][v]
                    edge = (min(v, w), max(v, w))
                    if edge in seen:
                        assert not segment
                        break
                    seen.add(edge)
                    segment.append(colour)
                    if w in ports:
                        break
                    v, colour = w, 1 - colour
                assert sum(12 if colour == 0 else -12 for colour in segment) == 0
        assert len(seen) == 18
        v = min(orbit)
        cuts.append((v, rows[0][v]))
    # Cutting the co-core dual to each twisted annulus leaves a connected graph of rank j.
    assert len(cuts) == m
    for v, w in cuts:
        del graph[v][w], graph[w][v]
    assert sum(map(len, graph.values())) == 2 * (len(graph) - 1 + surplus)
    # The j additional co-cores are C-edges, disjoint from all AB twist curves.
    # They complete the disk system, preserving j identity-paired meridians in the double.
    for v, w in chord_cuts:
        assert graph[v][w] == 2
        del graph[v][w], graph[w][v]
    assert sum(map(len, graph.values())) == 2 * (len(graph) - 1)
    reached = {next(iter(graph))}
    queue = list(reached)
    while queue:
        for w in graph[queue.pop()]:
            if w not in reached:
                reached.add(w)
                queue.append(w)
    assert reached == graph.keys()
    # Each covered annulus boundary has degree nine. Signed twists at sigma_2 add to one unit.
    exponents = [e for boxes in plat_rows() for j, e in boxes if j == 2]
    assert all(e % 9 == 0 for e in exponents) and sum(e // 9 for e in exponents) == 1


def check(offsets, replay, matching=None):
    rows = sheets(offsets, matching)
    m = len(offsets) + 2
    chord_cuts = []
    if matching is None:
        assert decode(rows) == offsets
    else:
        recovered, chord_cuts = decode_matching(rows)
        assert recovered == tuple(sorted(matching))
    isolated, selected = check_monodromy(rows, m, len(chord_cuts))
    if matching is None:
        check_path_commutator(rows, isolated, selected)
    check_twists(rows, m, chord_cuts)
    check_moving_tuple(rows, m + len(chord_cuts))
    if replay:
        check_plat(rows)


if __name__ == "__main__":
    count = 0
    for offsets in product(range(1, 9), repeat=2):
        check(offsets, offsets[0] == offsets[1])
        count += 1
    for m in (6, 8, 12):
        for seed in range(8):
            offsets = tuple(1 + (seed + 3 * i) % 8 for i in range(m - 2))
            check(offsets, seed == 0)
            count += 1
    print(f"{count} decoded sheet actions, genera 4,6,8,12; 11 complete signed 13-row braid replays passed")
    for perm in permutations(range(3)):
        check((1,) * 4, True, tuple(enumerate(perm)))
    check((1,) * 4, True, ((0, 0),))
    check((1,) * 6, True, ((0, 3), (3, 0)))
    rng = Random(15212)
    large = tuple(zip(rng.sample(range(12), 9), rng.sample(range(12), 9), strict=True))
    check((1,) * 22, True, large)
    print("9 decoded matching charts, surplus 1,2,3,9; all 6 three-chord permutations and 9 braid replays passed")
    print("All 97 conjugated charts have three acyclic colour pairs, full component rank, and 16(d-1) changed entries")
