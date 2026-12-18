"""Check the planar record and the complete local pole fiber."""

from itertools import permutations, product
from random import Random

from verify_negative_letter_returns import signed


def record(s):
    rows, cols, c_row = [], [], []
    for i in range(s):
        z = 8 * i
        rows.extend([[z, z + 4], [z + 6, z + 1, z + 5]])
        cols.extend([[z, z + 1, z + 2], [z + 3, z + 4, z + 5]])
        c_row.extend([z + 3, z + 7, z + 2])
    rows.append(c_row)
    cols.append([8 * i + 6 for i in range(s)] + [8 * i + 7 for i in reversed(range(s))])
    return rows, cols


def fixed(rows, cols, h):
    m = sum(map(len, rows))
    old, switch = {}, {}
    for i, row in enumerate(rows):
        ring = [m + i] + row
        old.update(zip(ring, ring[1:] + ring[:1]))
    for i, col in enumerate(cols):
        switch.update(zip(col, cols[h[i]]))
    used = set()
    for i in range(len(h)):
        j = old[m + i]
        ell = 0
        while j < m and j not in used:
            used.add(j)
            ell += 1
            j = old[switch[j]]
        if j != m + h[i] or ell < 2:
            return False
    return len(used) == m


def main():
    rng = Random(472)
    for s in range(1, 25):
        rows, cols = record(s)
        assert signed(rows, cols) == 6 * s + 1
        options = product(range(2), repeat=s) if s < 5 else [[rng.randrange(2) for _ in range(s)] for _ in range(12)]
        for mask in options:
            h = tuple(j ^ mask[j // 2] for j in range(2 * s)) + (2 * s,)
            assert fixed(rows, cols, h)
        if s <= 3:
            assert sum(fixed(rows, cols, p + (2 * s,)) for p in permutations(range(2 * s))) == 2**s
    print('Checked the face count, independent switches, and all nonlocal candidates through three positions.')


if __name__ == '__main__':
    main()
