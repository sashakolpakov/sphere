"""Verify a planar neutral-helper table on an Euler tour of K5 using stored rotations."""

from itertools import combinations

from syncplan_link_rotations import verify
from verify_neutral_helpers_for_interval_colours import corners, independent_slots, rows_from_slots


COLOURS = (0, 1, 2, 0, 3, 1, 4, 2, 3, 4, 0)
FOREST = (
    (0, 20), (20, 6), (6, 7), (7, 1), (1, 21),
    (3, 11), (11, 10), (10, 2),
    (4, 14), (14, 5), (5, 15),
    (17, 9), (9, 8), (8, 16),
    (18, 12), (12, 13), (13, 19),
)


def problem():
    arms = [[([], [], []), ([], [], [])] for _ in COLOURS]
    arms[4][0] = ([], [5, -2], [])
    slots = independent_slots(arms)
    assert slots[8] == [-5, 5, -2, 17]
    rows = rows_from_slots(COLOURS, slots, FOREST)
    assert {tuple(sorted(pair)) for pair in zip(COLOURS, COLOURS[1:])} == set(combinations(range(5), 2))
    return rows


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


if __name__ == "__main__":
    rows = problem()
    components = verify(23, corners(rows), ROTATIONS)
    print(len(rows), "rows,", sum(map(len, rows)), "letters,", components, "planar link components")
