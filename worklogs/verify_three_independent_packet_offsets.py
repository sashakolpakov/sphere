"""Verify the native four-letter quotient for the three independently chosen offsets."""

from verify_balanced_quaternion_free_basis import TREE, inverse, reduce_word, substitute, trace_returns


def verify():
    original, _ = trace_returns()
    rows = [reduce_word(t for t in w if abs(t) not in TREE) for w in original]
    free = set(range(1, 25)) - TREE
    for j, edge in (
        (7, 1), (3, 17), (11, 22), (22, 11), (2, 12), (23, 10), (12, 6),
        (14, 23), (19, 8), (17, 4), (15, 5), (10, 9), (20, 7),
    ):
        w = rows[j]
        assert edge in free and sum(abs(t) == edge for t in w) == 1
        pos = next(i for i, t in enumerate(w) if abs(t) == edge)
        replacement = inverse(w[:pos]) + inverse(w[pos + 1:])
        if w[pos] < 0:
            replacement = inverse(replacement)
        rows = [substitute(w, edge, replacement) for w in rows]
        free.remove(edge)
    assert free == {13, 18, 19, 24}
    # u = E18 E13, v = E18, w = E24 E19^-1, t = E19.
    rename = {13: [-2, 1], 18: [2], 19: [4], 24: [3, 4]}
    rows = [
        reduce_word(x for s in row for x in (rename[s] if s > 0 else inverse(rename[-s])))
        for row in rows
    ]
    packets = [
        rows[h:h + 3] + [reduce_word(rows[h] + rows[h + 2] + rows[h + 1])]
        for h in range(0, 24, 3)
    ]
    alpha, beta, gamma = [-2, 1, 3, 4], [3, 4, -2, 1], [-4, 3, 4, 4]
    assert packets == [
        [[1], [4], [], [1, 4]],
        [[], [3, 4, -2], [2], [2, 3, 4, -2]],
        [[4, -2, 1], [], [3], [4, -2, 1, 3]],
        [gamma, [], [], gamma],
        [[], alpha, [], alpha],
        [[], beta, [], beta],
        [alpha, [], [], alpha],
        [beta, [], [], beta],
    ]


if __name__ == "__main__":
    verify()
    print("Verified the four-letter presentation and all 32 based words.")
