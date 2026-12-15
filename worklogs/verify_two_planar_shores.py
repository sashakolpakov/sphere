"""Check both shore rotations under the two spanning-tree surgeries."""

from math import isqrt

from verify_prime_block_symmetric_monodromy import (
    cycle_type, insert_melon, recover, signs_of_two_colour_returns, simplex_chambers,
)
from verify_rigid_plane_pair import check_plane, components, returns, splice_white


def invert(rows):
    result = []
    for row in rows:
        back = [0] * len(row)
        for b, w in enumerate(row):
            back[w] = b
        result.append(back)
    return result


def count_components(rows):
    r, v = returns(rows)
    check_plane(r, v)
    return len(set(components(r, v).values()))


def connect(rows):
    """The opposite dessin gains only a parallel edge at each substitution."""
    opposite = count_components(invert(rows))
    used = []
    for white in range(len(rows[0])):
        r, v = returns(rows)
        ids = components(r, v)
        if ids[rows[0].index(white)] != ids[rows[1].index(white)]:
            used.append(splice_white(rows, white))
            assert count_components(invert(rows)) == opposite
    assert count_components(rows) == 1
    return used


def check():
    rows = simplex_chambers()
    m = len(rows[0])
    blacks = connect(rows)
    # Also exercise the optional digon even when the real fixture has even parity.
    digon = [row.copy() for row in rows]
    opposite = count_components(invert(digon))
    splice_white(digon, blacks[-1])
    assert count_components(digon) == 1
    assert count_components(invert(digon)) == opposite
    back = invert(rows)
    whites = connect(back)
    d = len(blacks) + len(whites)
    if d % 2:
        if whites:
            splice_white(back, whites[-1])
        else:
            rows = invert(back)
            splice_white(rows, blacks[-1])
            back = invert(rows)
        d += 1
    rows = invert(back)
    assert d % 2 == 0 and count_components(rows) == count_components(back) == 1
    assert recover(rows)[0] == {}
    r, v = returns(rows)
    assert max(cycle_type(r)) <= 9 and max(cycle_type(v)) <= 9
    original = [row.copy() for row in rows]
    selected = {0}
    i = r[0]
    while i != 0:
        selected.add(i)
        i = r[i]
    n0 = 13 - len(selected)
    for _ in range(n0):
        insert_melon(rows, 0, 0)
    if n0 % 2 == 0:
        other = next(j for j in range(m + d) if j not in selected)
        insert_melon(rows, 0, other)
        n0 += 1
    p = next(i for i in range(2 * m + 34, 4 * m + 68) if all(i % j for j in range(2, isqrt(i) + 1)))
    n3 = p - m - d - n0 - 2
    for colour, count in ((1, 2), (3, n3)):
        for _ in range(count):
            insert_melon(rows, colour, 0)
    assert recover(rows) == ({0: n0, 1: 2, 3: n3}, original)
    assert signs_of_two_colour_returns(rows) == [1, 1, 1, 0, 0, 0]
    for table in (rows, invert(rows)):
        assert count_components(table) == 1
        r, v = returns(table)
        assert {l: c for l, c in cycle_type(r).items() if l % 13 == 0} == {13: 1}
        assert sum(cycle_type(r).values()) + sum(cycle_type(v).values()) == p - d
    print(f'{m} sites to {p}, bridges on the two shores: {len(blacks)}, {len(whites)}. Both maps planar.')


if __name__ == '__main__':
    check()
