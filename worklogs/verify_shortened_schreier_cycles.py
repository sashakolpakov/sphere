"""Compare dense, shortened, and graph first-return presentations in mod two."""

from random import Random

from verify_two_stem_rotation_transfers import circuits, first_returns, rank


def return_dimension(p, q):
    return len(p) + 1 - rank(
        row for word in ((1,), (2,), (-2, -1, 2, 1))
        for row in first_returns([p, q], word)
    )


def make_table(rows, shorten):
    size = len(rows[0])
    table = []
    columns = [[] for _ in range(size)]
    for t, row in enumerate(rows):
        for cycle in circuits(row):
            if shorten and t and all(rows[t - 1][i] == row[i] for i in cycle):
                continue
            start = len(table)
            for j, i in enumerate(cycle):
                columns[i].append(len(table))
                table.append(start + (j + 1) % len(cycle))
    advance = [0] * len(table)
    for column in columns:
        for j, site in enumerate(column):
            advance[site] = column[(j + 1) % len(column)]
    return advance, table


def verify(edges, row_count, rng):
    rotations = [[] for _ in range(1 + max(max(edge) for edge in edges))]
    for i, (a, b) in enumerate(edges):
        rotations[a].append(2 * i)
        rotations[b].append(2 * i + 1)
    s = [0] * (2 * len(edges))
    for vertex in rotations:
        rng.shuffle(vertex)
        for j, dart in enumerate(vertex):
            s[dart] = vertex[(j + 1) % len(vertex)]
    intervals = []
    for _ in edges:
        low = rng.randrange(1, row_count)
        intervals.append((low, rng.randrange(low, row_count)))
    rows, relation_masks = [], []
    for t in range(row_count):
        active = [low <= t <= high for low, high in intervals]
        row = [s[dart ^ int(active[dart // 2])] for dart in range(len(s))]
        rows.append(row)
        for cycle in circuits(row):
            mask = 0
            for dart in cycle:
                if active[dart // 2]:
                    mask ^= 1 << (dart // 2)
            relation_masks.append(mask)
    expected = len(edges) - len(rotations) + 1 - rank(relation_masks)
    for shorten in (False, True):
        p, q = make_table(rows, shorten)
        assert return_dimension(p, q) == expected


if __name__ == "__main__":
    rng = Random(94323)
    for _ in range(100):
        verify([(0, 0), (0, 0), (0, 0)], 6, rng)
        verify([(0, 1), (1, 2), (1, 3), (2, 3), (2, 3), (3, 3)], 8, rng)
    print("Dense, shortened and graph presentations agree on 200 interval systems.")
