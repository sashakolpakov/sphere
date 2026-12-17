"""Verify every intermediate and switch in the two-lobe register."""
from verify_clock_cycle_substitution import inverse, six_word_nullity
from verify_simultaneous_cube_insertions import material


def seed(n):
    across = [i + n if i < n else i - n for i in range(2 * n)]
    cycle = [(i + 1) % n if i < n else n + (i - n - 1) % n for i in range(2 * n)]
    return [across, list(range(2 * n)), list(range(2 * n)), cycle]


def native(rows):
    back = inverse(rows[0])
    return [[back[i] for i in row] for row in rows[1:]]


def add(rows, reference, sources):
    new = len(rows[0])
    for colour, row in enumerate(rows):
        row.append(new)
        if colour != reference:
            source = sources[colour]
            row[source], row[new] = new, row[source]
    return new


def check(n, x, q, origin):
    rows = seed(n)
    u = add(rows, 1, {0: q, 2: x, 3: q})
    assert material(native(rows)).isSphere()
    v = add(rows, 0, {1: x, 2: u, 3: u})
    assert material(native(rows)).isSphere()
    w = add(rows, 1, {0: u if origin == 1 else v, 2: x, 3: v})
    assert material(native(rows)).isSphere()
    for source in [x, u]:
        new = [row.copy() for row in rows]
        new[1][source], new[1][w] = new[1][w], new[1][source]
        sphere = (source == u) if origin == 1 else (source == x)
        observed = material(native(new))
        assert observed.isValid()
        assert observed.isSphere() == sphere
        assert observed.isIdeal() == (not sphere)
        assert six_word_nullity(native(new)) == int(not sphere)


if __name__ == '__main__':
    for order in range(5, 10):
        for x in range(2, order - 1):
            for origin in (1, 2):
                check(order, x, 0, origin)
    print('All two-lobe insertions and four alternative resets passed.')
