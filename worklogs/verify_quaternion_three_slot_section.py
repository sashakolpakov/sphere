"""Check three sparse sections directly in the free cotree group of the quaternion cover."""

from verify_balanced_quaternion_free_basis import (
    TREE, inverse, reconstruct, reduce_word, substitute, trace_returns,
)


def named_projection(slots):
    rows = []
    for word in reconstruct():
        rows.append(reduce_word(
            slots[abs(t) - 25] * (1 if t > 0 else -1)
            for t in word if abs(t) - 25 in slots
        ))
    return [
        rows[h:h + 3] + [reduce_word(rows[h] + rows[h + 2] + rows[h + 1])]
        for h in range(0, 24, 3)
    ]


def verify_four_matching_section():
    # Letters 1, 2, 3 are a, b, c. Slots are indexed from zero.
    assert named_projection({0: 1, 1: 2, 23: -3}) == [
        [[1], [2], [-1, -2], []],
        [[], [], [], []],
        [[], [], [-2], [-2]],
        [[], [], [], []],
        [[], [], [], []],
        [[], [3, -2], [], [3, -2]],
        [[], [], [1], [1]],
        [[1, 3], [], [-3], [1]],
    ]
    assert named_projection({6: 1, 0: -2, 12: 3}) == [
        [[-2], [], [2, 1], [1]],
        [[], [], [], []],
        [[1], [], [3], [1, 3]],
        [[], [3], [], [3]],
        [[3], [], [], [3]],
        [[], [1], [], [1]],
        [[], [], [-2], [-2]],
        [[-2], [], [], [-2]],
    ]


def verify_connected_cycle_section():
    original, _ = trace_returns()
    rows = [reduce_word(x for x in w if abs(x) not in TREE) for w in original]
    remaining = set(range(1, 25)) - TREE
    killed = set()
    for j, edge in (
        (5, 18), (0, 13), (7, 1), (3, 17), (11, 22), (15, 4), (19, 8),
        (20, 7), (22, 11), (2, 12), (23, 10), (10, 5), (14, 23),
        (12, 6), (8, 19), (17, 9),
    ):
        assert j not in killed and edge in remaining
        word = rows[j]
        assert sum(abs(t) == edge for t in word) == 1
        pos = next(i for i, t in enumerate(word) if abs(t) == edge)
        replacement = inverse(word[:pos]) + inverse(word[pos + 1:])
        if word[pos] < 0:
            replacement = inverse(replacement)
        rows = [substitute(w, edge, replacement) for w in rows]
        killed.add(j)
        remaining.remove(edge)
    assert remaining == {24}
    assert all(w == ([] if j in killed else [24]) for j, w in enumerate(rows))
    assert [j for j, w in enumerate(rows) if w] == [1, 4, 6, 9, 13, 16, 18, 21]


if __name__ == "__main__":
    verify_four_matching_section()
    verify_connected_cycle_section()
    print("Verified both three-slot tables and all 16 connected-cycle eliminations.")
