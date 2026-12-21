"""Check the thirty roles before and after both insertion prescriptions.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_five_cyclic_lists.py
"""

from collections import Counter, defaultdict
from itertools import pairwise, permutations

from verify_pure_square_trees import (
    Forest,
    address,
    chart,
    cycles,
    expand,
    flag_matchings,
    inverse,
    orbit_labels,
    product,
    regina,
    residues,
    split_tree,
    transports,
)
from verify_second_crossing_joins import joins

NAMES = ["BD", "CD", "CD", "BD", "BC", "CD", "AC", "AC", "AD", "AB", "AB", "AB"]
ROLE_CYCLES = (
    (0, 26, 15),
    (1, 10),
    (2, 9),
    (3, 12, 29),
    (4, 23, 25),
    (5, 6),
    (7, 20, 27),
    (8, 28, 19),
    (11, 24, 16),
    (13, 22),
    (14, 21),
    (17, 18),
)
TYPE = {r: j for j, cyc in enumerate(ROLE_CYCLES) for r in cyc}
SEQUENCES = (
    (0, 5, 2, 1, 4, 3),
    (1, 2, 5, 8, 7, 6),
    (3, 11, 10, 9, 8, 0),
    (9, 10, 11, 4, 6, 7),
    (4, 3, 0, 8, 7, 6),
)
ROW_ROLES = (
    (0, 2, 3, 5, 10, 25),
    (1, 6, 8, 9, 11, 27),
    (12, 14, 15, 17, 22, 24),
    (13, 18, 20, 21, 23, 28),
    (4, 7, 16, 19, 26, 29),
)
ROW_TYPES = {r: j for seq, j in zip(ROW_ROLES, SEQUENCES) for r in seq}
MERGES = {
    23: [4, 10, 11],
    11: [2, 5, 8],
    5: [0, 3, 5],
    8: [1, 6, 7],
    26: [0, 7, 8],
    24: [0, 7, 8],
    1: [1, 2, 5],
    13: [9, 10, 11],
    4: [0, 3, 4],
    7: [6, 7, 8],
}
# (starting role, index within row, step, sign)
READINGS = (
    ((0, 0, 1, -1), (10, 3, -1, -1)),
    ((1, 4, -1, 1), (27, 1, 1, 1)),
    ((12, 5, -1, -1), (22, 4, 1, -1)),
    ((13, 5, 1, 1), (28, 0, -1, 1)),
)
ORDERED = (
    (0, 5, 2, 1, 4, 3),
    (7, 8, 5, 2, 1, 6),
    (0, 8, 9, 10, 11, 3),
    (7, 9, 10, 11, 4, 6),
)


def action(example, order=(3, 0, 2, 1)):
    r = flag_matchings(example)
    rows = (tuple(range(len(r[0]))), *r)
    return tuple(rows[i] for i in order)


def labels(rows):
    names = residues(rows)
    m = len(rows[0])
    match = [tuple(i + m for i in p) + inverse(p) for p in rows]
    for s in ("AD", "BC"):
        names[s] = [
            (s, i)
            for i in orbit_labels(
                *[p for p, col in zip(match, "ABCD") if col not in s]
            )[0]
        ]
    return names


def witnesses(names):
    ac, free_ac = split_tree(names, "AC")
    bd, free_bd = split_tree(names, "BD")
    lookup = defaultdict(list)
    for j, link in enumerate(zip(names["AC"], names["BD"])):
        lookup[link].append(j)
    mate = {}

    def augment(j, seen):
        for a in sorted(free_ac):
            if a in seen or len(lookup[a, j]) % 2 == 0:
                continue
            seen.add(a)
            if a not in mate or augment(mate[a], seen):
                mate[a] = j
                return True
        return False

    for j in sorted(free_bd):
        assert augment(j, set())
    assert set(mate) == free_ac
    return ac, bd, [lookup[x, y][0] for x, y in mate.items()]


def insertions(rows, names, involutive):
    m = len(rows[0])
    ac, bd, w = witnesses(names)
    if involutive:
        # Move black witnesses through a, exchanging the selected AC incidence.
        for j, t in enumerate(w):
            if t < m:
                w[j] = rows[0][t] + m
                ac.remove(names["AC"][w[j]])
                ac.add(names["AC"][t])
        # Choose disjoint b paths for all requested CD and tree AC labels.
        used = {}

        def place(label, seen):
            if label in seen:
                return False
            seen.add(label)
            for i, current in enumerate(names[label[0]][:m]):
                if label == current and (i not in used or place(used[i], seen)):
                    used[i] = label
                    return True
            return False

        for label in sorted(set(names["CD"]) | ac):
            assert place(label, set())
        chosen = [(11 if label[0] == "CD" else 8, i) for i, label in used.items()]
        todo = ((5, bd), (23, set(names["AB"])))
    else:
        chosen = []
        todo = ((1, set(names["CD"])), (13, set(names["AB"])), (4, bd), (7, ac))
    for role, classes in todo:
        for label in sorted(classes):
            chosen.append((role, names[label[0]].index(label)))
    chosen.extend((24 if j < m else 26, j) for j in w)
    return ac, bd, w, [(address(r, t, m), r == 24) for r, t in chosen]


def outline(b, c):
    k, z, _, _, o = chart(b, c)
    w = product(inverse(product(k, inverse(c))), z)
    labels = {i: j for j, cc in enumerate(cycles(w)) for i in cc}
    data = [[i, c[i], k[i], c[k[i]], c[z[i]], z[i]] for i in range(len(c))]
    return k, w, labels, data, o


def partition(mapping):
    groups = defaultdict(set)
    for i, j in mapping.items():
        groups[j].add(i)
    return frozenset(frozenset(g) for g in groups.values())


def closure(vertices, edges):
    f = Forest()
    for x, y in edges:
        f.add(x, y)
    return {x: f.root(x) for x in vertices}


def join_step(data, blocks):
    links = [(x, y) for x, y in blocks.items()]
    links.extend((v[i], v[j]) for v, i, j in joins(data, blocks))
    return closure(blocks, links)


def cross_graph(ac, bd, w, names, occurrence):
    links = []

    def val(j, t):
        return occurrence[j, names[NAMES[j]][t]]

    for t, p in enumerate(names["BD"]):
        if p in bd:
            links.extend([(val(4, t), val(1, t)), (val(9, t), val(8, t))])
        if names["AC"][t] in ac:
            links.extend([(val(1, t), val(8, t)), (val(9, t), val(4, t))])
    base = {val(j, t) for j in (1, 4, 8, 9) for t in range(len(names["AB"]))}
    raw = closure(base, links)
    for t in w:
        a = val(8, t)
        for x in range(len(names["AB"])):
            if val(8, x) == a:
                if names["BD"][x] == names["BD"][t]:
                    links.append((val(9, x), val(3, t)))
                if names["AC"][x] == names["AC"][t]:
                    links.append((val(1, x), val(6, t)))
    return raw, closure(set(occurrence.values()), links)


def square_joins(common, local):
    r, s = common
    x, y = local
    if r == x:
        yield s, y
    if s == y:
        yield r, x
    if r == s:
        yield x, y
    if x == y:
        yield r, s


def directed_step(names, occurrence, blocks, shortcuts=True):
    edges = list(blocks.items())
    for t in range(len(names["AB"])):

        def val(j, t=t):
            return blocks[occurrence[j, names[NAMES[j]][t]]]

        a, b, d, e, r, s, u, v = map(val, (8, 9, 1, 4, 0, 3, 7, 6))
        for x, y in ((a, b), (d, e)):
            edges.extend(square_joins((r, s), (x, y)))
        for x, y in ((a, d), (b, e)):
            edges.extend(square_joins((u, v), (x, y)))
        if shortcuts and (e, a) == (s, r):
            edges.append((u, v))
        if shortcuts and (a, e) == (u, v):
            edges.append((r, s))
    return closure(blocks, edges)


def stable(blocks, step):
    while True:
        nxt = step(blocks)
        if partition(blocks) == partition(nxt):
            return blocks
        blocks = nxt


def check_chords(w, final, old_cycles, pins, k, c):
    index = {i: t for cyc in cycles(w) for t, i in enumerate(cyc)}
    assert len(index) == len(w)

    def nc(lists):
        pairs = []
        for seq in lists:
            assert len({final[x] for x in seq}) == 1
            order = [index[x] for x in seq]
            start = order.index(min(order))
            assert order[start:] + order[:start] == sorted(order)
            for x, y in pairwise(seq):
                a, b = sorted([index[x], index[y]])
                assert not any(
                    cyc == final[x] and (a < i < b < j or i < a < j < b)
                    for i, j, cyc in pairs
                )
                pairs.append((a, b, final[x]))

    nc(old_cycles)
    # In both types the new position joins three old positions.
    y = product(k, inverse(c))
    yi = inverse(y)
    graph = defaultdict(set)
    chords = []
    for j, (i, left) in enumerate(pins, len(c)):
        for h in (i, c[i], yi[i] if left else k[i]):
            chords.append((h, j))
            graph[j].add(h)
            graph[h].add(j)
    nc(chords)
    return graph


def rank(bits):
    basis = {}
    for row in bits:
        while row:
            i = row.bit_length()
            if i not in basis:
                basis[i] = row
                break
            row ^= basis[i]
    return len(basis)


def check_forests(rows, names, ac, bd, b, c, old, old_name, oldrows):
    """Choose each reference end independently and verify both projections."""
    k, _, u, g, o = chart(b, c)
    yi = inverse(product(k, inverse(c)))
    by_name = {val: j for j, val in old_name.items()}
    vertex = (
        {old[i]: x for i, x in enumerate(u)},
        {old[i]: x for i, x in enumerate(g)},
    )
    assert all((vertex[0][old[i]], vertex[1][old[i]]) == (u[i], g[i]) for i in old)

    def at(j, t):
        return by_name[j, names[NAMES[j]][t]]

    for bank, table in enumerate(
        (
            "BD C CD BD C CD C A A A AB AB",
            "D CD CD B B D AC AC D AB AB B",
        )
    ):
        ids = {}
        for j, key in enumerate(table.split()):
            for i, v in enumerate(names[key]):
                assert (
                    ids.setdefault(v, vertex[bank][at(j, i)]) == vertex[bank][at(j, i)]
                )
        assert len(set(ids.values())) == len(ids) == o
    available = [
        {frozenset((old[i], old[h])) for i, h in enumerate(arrows)}
        for arrows in (c, yi)
    ]
    references = {}
    links = []
    trees = [Forest(), Forest()]

    def select(bank, i, x, y):
        a, b = at(x, i), at(y, i)
        assert frozenset((a, b)) in available[bank]
        assert trees[bank].add(vertex[bank][a], vertex[bank][b])
        links.append((a, b))

    for key, x, y in (("AB", 9, 11), ("CD", 1, 5)):
        for v in sorted(set(names[key])):
            i = names[key].index(v)
            select(0, i, x, x + 1)
            select(1, i, x + 1, y)
    for bank, (key, tree, sites, colors) in enumerate(
        (("BD", bd, (0, 3), (0, 2)), ("AC", ac, (7, 6), (1, 3)))
    ):
        for j, v in enumerate(sorted(set(names[key]))):
            candidates = [i for i, name in enumerate(names[key]) if name == v]
            i = candidates[(3 * j + bank + 1) % len(candidates)]
            color = colors[j // 2 % 2]
            head = j % 2
            arc = ((5, 4), (8, 1), (8, 11), (9, 4))[color]
            select(bank, i, sites[head], arc[head])
            if v in tree:
                select(1 - bank, i, *sites)
            else:
                references[v] = i, color, head
    assert len(links) == 2 * o - 2
    start = closure(old_name, links)
    occurrence = {name: start[i] for i, name in old_name.items()}
    role = {
        address(r, t, len(rows[0])): r for r in range(30) for t in range(len(rows[0]))
    }
    data = [[start[old[x]] for x in row] for row in oldrows]
    data = [row for i, row in enumerate(data) if role[i] not in ROW_ROLES[4]]
    current = join_step(data, {x: x for x in set(start.values())})
    raw, _ = cross_graph(ac, bd, [], names, occurrence)
    check_splits(rows, names, occurrence, raw, current, ac, bd, references)
    assert partition(join_step(data, current)) == partition(
        directed_step(names, occurrence, current, False)
    )


def check_splits(rows, names, occurrence, raw, first, ac, bd, sites):
    """Independently cut each omitted star and test its circulation space."""
    m = len(rows[0])
    match = [tuple(m + i for i in r) + inverse(r) for r in rows]
    free = (set(names["AC"]) - ac) | (set(names["BD"]) - bd)
    if isinstance(sites, dict):
        refs = sites
    else:
        refs = {
            names[key][i]: (i, col, 0)
            for i in sites
            for key, col in (("AC", 1), ("BD", 2))
        }
    assert refs.keys() == free
    places = [
        (z, t)
        for t in range(2 * m)
        for z in (names["AC"][t], names["BD"][t])
        if z in free
    ]
    ports = set()
    for z, t in places:
        for color in range(4):
            if "ABCD"[color] not in z[0]:
                ports.add((z, color, min(t, match[color][t])))
    cut = set()
    for z, color, i in ports:
        t, col, head = refs[z]
        key = (("CD", "BC"), ("AD", "CD"), ("AD", "AB"), ("AB", "BC"))[color][head]
        if color == col and names[key][i] == names[key][t]:
            cut.add((z, color, i))

    def values(t, blocks):
        return tuple(blocks[occurrence[j, names[NAMES[j]][t]]] for j in (8, 9, 1, 4))

    def compare(blocks, cuts):
        surviving = [((z, t), (z, match[color][t])) for z, color, t in ports - cuts]
        stars = closure(places, surviving)
        adjacency = []
        divergence = defaultdict(int)
        mapping = {x: k for k, x in enumerate(set(blocks.values()))}
        images = []
        for t in range(2 * m):
            row = 0
            for x in values(t, blocks):
                row ^= 1 << mapping[x]
            p, q = names["BD"][t], names["AC"][t]
            if p not in free or q not in free:
                assert row == 0
                continue
            left, right = stars[p, t], stars[q, t]
            divergence[left] ^= row
            divergence[right] ^= row
            images.append(row)
            adjacency.append((left, right))
        assert not any(divergence.values())
        vertices = set(stars.values())
        parts = closure(vertices, adjacency)
        beta = len(adjacency) - len(vertices) + len(set(parts.values()))
        assert rank(images) == len(mapping) - 1 == beta

    compare(raw, set())
    for shortcuts in (False,) if isinstance(sites, dict) else (False, True):
        cuts = cut.copy()
        current = first
        while True:
            compare(current, cuts)
            for z, color, i in ports - cuts:
                a, b, d, e = values(i, current)
                x, y = ((d, e), (a, d), (a, b), (b, e))[color]
                t, col, _ = refs[z]
                ar, br, dr, er = values(t, current)
                r, s = ((dr, er), (ar, dr), (ar, br), (br, er))[col]
                if r == x or s == y or r == s or x == y:
                    cuts.add((z, color, i))
            if shortcuts:
                for i in range(2 * m):
                    a, _, _, e = values(i, current)
                    r, s, u, v = (
                        current[occurrence[j, names[NAMES[j]][i]]] for j in (0, 3, 7, 6)
                    )
                    for key, col, trigger in (
                        ("AC", 1, (e, a) == (s, r)),
                        ("BD", 0, (a, e) == (u, v)),
                    ):
                        z = names[key][i]
                        if z in free and trigger:
                            cuts.add((z, col, min(i, match[col][i])))
            nxt = directed_step(names, occurrence, current, shortcuts)
            if partition(nxt) == partition(current):
                compare(nxt, cuts)
                break
            current = nxt


def verify_signs():
    """All six rows per list give its same signed cyclic word."""
    rows = action(regina.Example3.threeSphere())
    b, c = transports(rows)
    m = len(rows[0])
    *_, oldrows, _ = outline(b, c)
    types = {address(r, t, m): TYPE[r] for r in range(30) for t in range(m)}
    for j, seq in enumerate((*ORDERED, SEQUENCES[-1])):
        for r in ROW_ROLES[j]:
            arr = tuple(types[x] for x in oldrows[address(r, 0, m)])
            signs = {
                direction * (-1 if offset % 2 == 0 else 1)
                for direction in (1, -1)
                for offset in range(6)
                if tuple(arr[(offset + h * direction) % 6] for h in range(6)) == seq
            }
            assert signs == {1 if j % 2 else -1}


def check(rows, involutive=False):
    m = len(rows[0])
    names = labels(rows)
    ac, bd, witnesses, pins = insertions(rows, names, involutive)
    b, c = transports(rows)
    k, w, old, oldrows, old_count = outline(b, c)
    rmap = {
        address(r, t, m): (r, t if r < 26 else t + m)
        for r in range(30)
        for t in range(m)
    }

    def name(j, t):
        return (j, names[NAMES[j]][t])

    old_name = {old[i]: name(TYPE[r], t) for i, (r, t) in rmap.items()}
    assert (
        len(set(old_name.values()))
        == len(old_name)
        == sum(len(set(names[s])) for s in NAMES)
    )
    bb, cc = expand(b, c, pins, k)
    _, ww, final, newrows, count = outline(bb, cc)
    assert count == 1 and len(pins) == old_count - 1
    assert len(set(final.values())) == len(old_name) - 2 * len(pins)
    marked = check_chords(ww, final, cycles(w), pins, k, c)
    if involutive:
        assert all(len(t) in (2, 3) for t in cycles(cc))
    occurrence = {old_name[old[i]]: final[i] for i in range(len(c))}
    pos = {i: j for j, (i, _) in enumerate(pins, len(c))}
    for i in pos:
        r, t = rmap[i]
        assert len({occurrence[name(x, t)] for x in MERGES[r]}) == 1
        assert len({final[x] for x in newrows[i]}) == 1
    for i, (r, t) in rmap.items():
        assert old_name[old[i]] == name(TYPE[r], t)
        assert occurrence[old_name[old[i]]] == final[i]
        if r in (4, 10, 16, 22):
            t = m + rows[r // 6][t]
        before = [old_name[old[x]] for x in oldrows[i]]
        expected = [name(j, t) for j in ROW_TYPES[r]] * 2
        assert any(expected[j : j + 6] in (before, before[::-1]) for j in range(6))
        for x, h in zip(oldrows[i], newrows[pos.get(i, i)]):
            assert final[x] == final[h]
            assert h == x or h in marked[x] or marked[x] & marked[h]

    data = [[final[x] for x in row] for row in newrows]
    blocks = {v: v for v in set(final.values())}
    first = join_step(data, blocks)
    odd = []
    for row in data:
        ends = [x for x, num in Counter(row).items() if num % 2]
        if len(ends) == 2:
            odd.append(ends)
    raw, graph = cross_graph(ac, bd, witnesses, names, occurrence)
    assert partition(first) == partition(closure(blocks, odd)) == partition(graph)
    one = len(set(first.values()))
    if involutive:
        assert one == len(set(raw.values()))
        return one
    verify_readings(rows, rmap, old, oldrows, old_name, pos, newrows, final)
    check_forests(rows, names, ac, bd, b, c, old, old_name, oldrows)
    check_splits(rows, names, occurrence, raw, first, ac, bd, witnesses)
    current = first
    while True:
        nxt = join_step(data, current)
        assert partition(nxt) == partition(directed_step(names, occurrence, current))
        if partition(nxt) == partition(current):
            break
        current = nxt
    assert partition(current) == partition(
        stable(first, lambda d: directed_step(names, occurrence, d, False))
    )
    return one, len(set(raw.values())), len(set(current.values()))


def verify_readings(rows, rmap, old, oldrows, old_name, pos, newrows, final):
    m = len(rows[0])
    # The two local arc positions of every chamber are present with
    # one orientation per label and the same two old endpoint cycles.
    by_label = {}
    classes = defaultdict(set)
    for j, choices in enumerate(READINGS):
        for role, offset, direction, sign in choices:
            for i, (r, t) in rmap.items():
                if role != r:
                    continue
                if r in (10, 22):
                    t = m + rows[r // 6][t]
                classes[j].add(t)
                order = [(offset + direction * h) % 6 for h in range(6)]
                assert (-1 if offset % 2 == 0 else 1) * direction == sign
                ids = [old[oldrows[i][h]] for h in order]
                assert tuple(old_name[v][0] for v in ids) == ORDERED[j]
                left, right = ids[0], ids[-1]
                label = old_name[left][1]
                assert old_name[right][1] == label
                val = (sign, left, right)
                assert by_label.setdefault(label, val) == val
                new = [final[newrows[pos.get(i, i)][h]] for h in order]
                assert len(set(new[1:4] if j in (0, 3) else new[2:5])) == 1
    assert len(classes) == 4 and all(len(q) == 2 * m for q in classes.values())


if __name__ == "__main__":
    verify_signs()
    print("packets reference orders extra-witness-identifications later-folds")
    for example in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        expected = 4 if example.size() == 1 else 1
        assert check(action(example), True) == expected
        assert check(action(example))[:2] == (expected, expected)
        tests = [check(action(example, p)) for p in permutations(range(4))]
        print(
            example.size(),
            expected,
            len(tests),
            sum(a != b for a, b, _ in tests),
            sum(a != c for a, _, c in tests),
        )
