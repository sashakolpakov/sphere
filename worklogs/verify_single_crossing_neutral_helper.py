"""Verify a planar neutral-helper table on an Euler tour of K5 using stored rotations."""

from itertools import combinations


COLOURS = (0, 1, 2, 0, 3, 1, 4, 2, 3, 4, 0)
FOREST = (
    (0, 20), (20, 6), (6, 7), (7, 1), (1, 21),
    (3, 11), (11, 10), (10, 2),
    (4, 14), (14, 5), (5, 15),
    (17, 9), (9, 8), (8, 16),
    (18, 12), (12, 13), (13, 19),
)


def problem():
    slots = []
    for i in range(len(COLOURS)):
        for side in range(2):
            helper = [5, -2] if (i, side) == (4, 0) else []
            assert all(abs(x) <= i + 1 for x in helper)
            slots.append([-(i + side + 1), *helper, 13 + i])
    assert slots[8] == [-5, 5, -2, 17]
    rows = [[1]]
    neighbours = [set() for _ in slots]
    for a, b in FOREST:
        neighbours[a].add(b)
        neighbours[b].add(a)
        rows.append(slots[a] + [-x for x in reversed(slots[b])])
    for c in set(COLOURS):
        vertices = {s for s in range(len(slots)) if COLOURS[s // 2] == c}
        root = min(vertices)
        seen = {root}
        pending = [root]
        while pending:
            for v in neighbours[pending.pop()] - seen:
                seen.add(v)
                pending.append(v)
        assert seen == vertices
    assert len(FOREST) == len(slots) - len(set(COLOURS))
    assert {tuple(sorted(pair)) for pair in zip(COLOURS, COLOURS[1:])} == set(combinations(range(5), 2))
    return rows


def verify_plane(rows, orders):
    def pole(letter):
        return 2 * (abs(letter) - 1) + (letter < 0)

    assert len(orders) == 46
    across = {}
    offset = 0
    for row in rows:
        for i, letter in enumerate(row):
            j = (i + 1) % len(row)
            a = (pole(-letter), offset + i)
            b = (pole(row[j]), offset + j)
            assert a != b and a not in across and b not in across
            across[a], across[b] = b, a
        offset += len(row)
    around = {}
    for v, order in enumerate(orders):
        assert len(order) == len(set(order))
        for i, site in enumerate(order):
            around[v, site] = (v, order[(i + 1) % len(order)])
    assert around.keys() == across.keys()
    for a, b in zip(orders[::2], orders[1::2]):
        reverse = b[::-1]
        assert any(a == reverse[i:] + reverse[:i] for i in range(len(b)))

    components = 0
    remaining = set(around)
    while remaining:
        root = next(iter(remaining))
        darts = {root}
        pending = [root]
        while pending:
            dart = pending.pop()
            for nxt in (around[dart], across[dart]):
                if nxt not in darts:
                    darts.add(nxt)
                    pending.append(nxt)
        remaining -= darts
        vertices = len({v for v, site in darts})
        edges = len(darts) // 2
        faces = 0
        pending_darts = set(darts)
        while pending_darts:
            dart = next(iter(pending_darts))
            while dart in pending_darts:
                pending_darts.remove(dart)
                dart = around[across[dart]]
            faces += 1
        assert vertices - edges + faces == 2
        components += 1
    return components


ROTATIONS = (
    (0, 1),
    (1, 0),
    (17, 57, 32, 52, 16),
    (16, 52, 32, 57, 17),
    (33, 21),
    (21, 33),
    (9, 8, 40, 41),
    (41, 40, 8, 9),
    (13, 53, 54, 12, 55, 56),
    (56, 55, 12, 54, 53, 13),
    (29, 28, 48, 49),
    (49, 48, 28, 29),
    (64, 25, 24, 65),
    (65, 24, 25, 64),
    (68, 36, 37, 69),
    (69, 37, 36, 68),
    (60, 44),
    (44, 60),
    (61, 45),
    (61, 45),
    (4, 72, 5),
    (5, 72, 4),
    (20,),
    (20,),
    (2, 15, 18),
    (18, 15, 2),
    (22, 31),
    (31, 22),
    (34, 39, 42),
    (42, 39, 34),
    (10, 11, 14, 7),
    (7, 14, 11, 10),
    (50, 51, 58, 47),
    (47, 58, 51, 50),
    (26, 27, 30, 23),
    (23, 30, 27, 26),
    (66, 67, 70, 63),
    (63, 70, 67, 66),
    (35, 43, 38),
    (38, 43, 35),
    (46, 59),
    (59, 46),
    (71, 62),
    (71, 62),
    (3, 19, 6),
    (6, 19, 3),
)


SQUARE_VISITS = (0, 1, 2, 4, 6)
SQUARE_ROTATIONS = (
    (0, 1),
    (1, 0),
    (17, 57, 32, 52, 16),
    (16, 52, 32, 57, 17),
    (33, 21),
    (21, 33),
    (9, 8, 40, 41),
    (41, 40, 8, 9),
    (13, 53, 54, 12, 55, 56),
    (56, 55, 12, 54, 53, 13),
    (29, 28, 48, 49),
    (49, 48, 28, 29),
    (64, 25, 24, 65),
    (65, 24, 25, 64),
    (68, 36, 37, 69),
    (69, 37, 36, 68),
    (60, 44),
    (44, 60),
    (61, 45),
    (61, 45),
    (4, 72, 5),
    (5, 72, 4),
    (20,),
    (20,),
    (74, 73, 15, 18, 2),
    (2, 18, 15, 73, 74),
    (76, 75, 31, 22),
    (22, 31, 75, 76),
    (78, 77, 39, 42, 34),
    (34, 42, 39, 77, 78),
    (10, 11, 14, 7),
    (7, 14, 11, 10),
    (80, 79, 50, 51, 58, 47),
    (47, 58, 51, 50, 79, 80),
    (26, 27, 30, 23),
    (23, 30, 27, 26),
    (82, 81, 66, 67, 70, 63),
    (63, 70, 67, 66, 81, 82),
    (35, 43, 38),
    (38, 43, 35),
    (46, 59),
    (59, 46),
    (71, 62),
    (71, 62),
    (3, 19, 6),
    (6, 19, 3),
)

if __name__ == "__main__":
    base = problem()
    assert {COLOURS[i] for i in SQUARE_VISITS} == set(COLOURS)
    squared = base + [[13 + i, 13 + i] for i in SQUARE_VISITS]
    for rows, witness in ((base, ROTATIONS), (squared, SQUARE_ROTATIONS)):
        components = verify_plane(rows, witness)
        print(len(rows), "rows,", sum(map(len, rows)), "letters,", components, "planar link component(s)")
