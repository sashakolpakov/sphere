"""Construct the native signed return table and verify its opposite pole rotations."""

from collections import defaultdict
from pathlib import Path

from syncplan_link_rotations import solve_corners


def inverse(word):
    return [-x for x in reversed(word)]


def slot_words(helpers):
    # The E_t generators occupy the first h+1 names, followed by the X_i.
    h = len(helpers)
    return [
        [-(i + side + 1), *helper, h + 2 + i]
        for i, helper in enumerate(helpers)
        for side in (0, 1)
    ]


def independent_slots(arms):
    """Visit i (zero-based) may use E_0,...,E_i in each of its six arms."""
    h = len(arms)
    words = []
    for i, pair in enumerate(arms):
        if len(pair) != 2:
            raise ValueError("each visit has two slots")
        for side, (left, middle, right) in enumerate(pair):
            if any(not 1 <= abs(x) <= i + 1 for arm in (left, middle, right) for x in arm):
                raise ValueError("an independent arm uses a future neutral generator")
            words.append([*left, -(i + side + 1), *middle, h + 2 + i, *right])
    return words


def path_rows(colours, helpers, forest=None):
    if len(helpers) != len(colours) or any(
        not 1 <= abs(x) <= len(colours) + 1 for word in helpers for x in word
    ):
        raise ValueError("use one word of neutral generators per colour occurrence")
    return rows_from_slots(colours, slot_words(helpers), forest)


def rows_from_slots(colours, slots, forest=None):
    if len(slots) != 2 * len(colours):
        raise ValueError("missing slot words")
    if forest is None:
        by_colour = defaultdict(list)
        for i, c in enumerate(colours):
            by_colour[c].extend((2 * i, 2 * i + 1))
        forest = [(u, v) for group in by_colour.values() for u, v in zip(group, group[1:])]
    parent = list(range(len(slots)))

    def root(i):
        while i != parent[i]:
            i = parent[i]
        return i

    rows = [[1]]
    for u, v in forest:
        if not (0 <= u < len(slots) and 0 <= v < len(slots)):
            raise ValueError("comparison endpoint outside the slot table")
        if colours[u // 2] != colours[v // 2] or root(u) == root(v):
            raise ValueError("each colour needs a tree on its slots")
        parent[root(u)] = root(v)
        rows.append(slots[u] + inverse(slots[v]))
    if len({root(i) for i in range(len(slots))}) != len(set(colours)):
        raise ValueError("missing comparison in a colour tree")
    return rows


def corners(rows):
    result = []
    offset = 0
    for row in rows:
        for i, x in enumerate(row):
            j = (i + 1) % len(row)
            y = row[j]
            result.append((2 * (abs(x) - 1) + (x > 0), offset + i,
                           2 * (abs(y) - 1) + (y < 0), offset + j))
        offset += len(row)
    return result


def check(colours, helpers, solver, forest=None):
    rows = path_rows(colours, helpers, forest)
    return solve_corners(2 * len(colours) + 1, corners(rows), solver)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("solver", type=Path)
    args = parser.parse_args()
    for seq in ((0, 0, 1, 1), (0, 1, 0, 1), (0, 1, 2, 0, 1, 2)):
        h = len(seq)
        crossed = [[2 * ((i // 2 + 1) % (h // 2)) + 2] for i in range(h)]
        print(seq, [(label, check(seq, helper, args.solver)["compatible"])
                    for label, helper in (("plain", [[] for _ in seq]), ("paired", crossed))])
