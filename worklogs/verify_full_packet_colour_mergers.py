"""Check the packet colour eliminations and the moving interface of hexagon strips.

Run python3 -B worklogs/verify_full_packet_colour_mergers.py
"""

from collections import Counter, defaultdict
from itertools import combinations, product

from verify_hexagon_strips import diagram, flags


def rank(rows):
    pivots = {}
    for v in rows:
        while v:
            j = v.bit_length()
            if j not in pivots:
                pivots[j] = v
                break
            v ^= pivots[j]
    return len(pivots)


def vector(names):
    out = 0
    for i in names:
        if i:
            out ^= 1 << (i - 1)
    return out


def coarsen(rows, a, b):
    """Identify b with a, permitting a=0."""
    assert b
    return [tuple(a if v == b else v for v in row) for row in rows]


def defect(rows):
    return len(rows) - rank(map(vector, rows))


def local_steps():
    """Check ordinary and exceptional mergers against independent auxiliary rows."""
    tests = Counter()
    for row in product(range(5), repeat=3):
        v = vector(row)
        if v.bit_count() > 2:
            continue
        names = [i for i in range(1, 5) if vector((i,)) & v]
        for other in product(range(5), repeat=3):
            aux = [other, (1, 4, 2), (1, 2)]
            after = aux
            if names:
                after = coarsen(aux, names[0] if len(names) == 2 else 0, names[-1])
            assert defect([row] + aux) == defect(after) + int(not names)
            tests["degree"] += 1
    for b, c, d, e in product(range(1, 5), repeat=4):
        # The two interior matches are by history. The fixed neighbours of
        # the two b ports and of the two c ports need not be one another.
        x, y = (d, b, c), (e, b, c)
        for aux in product(range(5), repeat=3):
            old = [x, y, aux, (1, 3, 4)]
            new = coarsen(old[1:], d, e)
            assert defect(old) == defect(new) + int(d == e)
            assert vector(coarsen([x], d, e)[0]) == vector(new[0])
            tests["splice"] += 1
            # A known terminal only removes a row. Its contribution can persist.
            assert defect(old[1:]) <= defect(old)
    for row in product(range(4), repeat=6):
        a, aa, b, bb, c, cc = row
        pairs = [(a, aa), (b, bb), (c, cc)]
        triples = [(a, b, c), (a, bb, cc), (aa, b, cc), (aa, bb, c)]
        vs = list(map(vector, triples))
        assert not (vs[0] ^ vs[1] ^ vs[2] ^ vs[3])
        paired = all(n % 2 == 0 for n in Counter(vs).values())
        assert paired == (len(set(map(vector, pairs))) < 3)
        if all(0 not in t and len(set(t)) == 3 for t in triples):
            assert any(
                len(set(u).intersection(v)) >= 2 for u, v in combinations(triples, 2)
            )
        tests["packet"] += 1
    print(dict(tests))


def tree_force(colours, packets, rows):
    # One tree on all token names, taking incidences on the left table
    # and one spoke from each of the right-hand private centres.
    grid = {frozenset(((i, 0), (i + 1, 0))) for i in range(3)} | {
        frozenset(((i, j), (i, j + 1))) for i in range(4) for j in range(3)
    }
    spokes = [
        {frozenset(((4 + b, j), (0, j) if not b else (j, 0))) for j in range(4)}
        for b in range(2)
    ]
    labels = {
        colour
        for (i, _, pair), colour in colours.items()
        if packets[i][3] < 0
        and ((not packets[i][2] and pair in grid) or pair in spokes[packets[i][2]])
    }
    assert len(labels) == 23, labels
    initial = [tuple(0 if a in labels else a for a in row) for row in rows]
    assert rank(map(vector, initial)) == len(packets) + 1

    # Compute congruence closure in bulk rounds. Each triangle with
    # a zero or an equal pair forces all three labels to sum to zero.
    names = {i: 0 if i in labels else i for i in set(colours.values()) | {0}}
    while True:
        new = names.copy()

        def root(a, new=new):
            while new[a] != a:
                a = new[a]
            return a

        for row in rows:
            cur = sorted(root(i) for i in row)
            a, b, c = cur
            if not a:
                new[c] = b
            elif a == b:
                new[c] = 0
            elif b == c:
                new[a] = 0
        updated = {a: root(a) for a in new}
        if updated == names:
            break
        names = updated
    assert set(names.values()) == {0}, set(names.values())


def check(length):
    packets, mates = diagram(length)
    n = len(packets)
    link, cross = flags(packets, mates)
    colours = {}
    interface = set()
    for start in link:
        if start in colours:
            continue
        label = 1 + max(colours.values(), default=0)
        x = start
        while x not in colours:
            i = x[0]
            j = cross[x][0]
            if packets[i][2] != packets[j][2]:
                interface.add(label)
            colours[x] = colours[cross[x]] = label
            x = link[cross[x]]
        assert x == start
    assert len(interface) == 48
    owners = defaultdict(dict)
    faces = defaultdict(list)
    for x, label in colours.items():
        packet, face, edge = x
        assert owners[packet].setdefault(edge, label) == label
        faces[packet, face].append(label)
    assert all(len(row) == 6 for row in owners.values())
    assert all(sorted(row) == sorted(faces[mates[f]]) for f, row in faces.items())
    rows = [row for f, row in faces.items() if f[0] < mates[f][0]]
    assert len(rows) == 2 * n
    assert rank(map(vector, rows)) == n + 1
    tree_force(colours, packets, rows)
    active = [[0 if a in interface else a for a in row] for row in rows]
    d = n + 1 - rank(map(vector, active))
    assert 0 <= d <= 48
    # Run the forcing rule in arbitrary order, without packet or strip data.
    killed = interface.copy()
    uses = defaultdict(list)
    for row in rows:
        for a in row:
            uses[a].append(row)
    todo = rows.copy()
    while todo:
        live = [a for a in todo.pop() if a not in killed]
        if len(live) == 1:
            killed.add(live[0])
            todo.extend(uses[live[0]])
    k = 0
    for i, slots in owners.items():
        values = set(slots.values())
        if packets[i][3] >= 0:
            assert values <= killed
        if len(values) == 6 and values.isdisjoint(killed):
            k += 1
    assert k <= 96
    print(
        f"N={n:4d}   tree d=k=0   interface d={d:2d}   k<={k:2d}   forced={len(killed) - 48}"
    )


if __name__ == "__main__":
    local_steps()
    for size in (0, 1, 2, 4, 8, 16):
        check(size)
