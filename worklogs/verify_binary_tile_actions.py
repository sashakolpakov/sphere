"""Recover Klein actions on binary tables and check the circuit and label ranks."""

from itertools import product

from verify_all_commuting_registers import based, invariants
from verify_five_directed_returns import parts
from verify_two_stem_rotation_transfers import rank
from verify_uniform_eight_cycle import eliminate, mul, perm, transitive


def coords(e):
    x, y = e
    return x, y, x ^ y


def chart(tiles, index):
    m = len(index)
    out = [[-1] * m for _ in range(3)]
    for tile in tiles:
        assert len(set(tile)) == 4
        for e in tile:
            for k in range(3):
                (mate,) = [v for v in tile if v != e and coords(v)[k] == coords(e)[k]]
                assert out[k][index[e]] == -1
                out[k][index[e]] = index[mate]
    a, b, c = map(tuple, out)
    assert all(-1 not in h and mul(h, h) == perm(m) for h in (a, b, c))
    assert mul(a, b) == c
    return a, b, c


def system(black, white):
    ix = {v: i for i, v in enumerate(sorted({e for t in black for e in t}))}
    m = len(ix)
    left = chart(black, ix)
    right = chart(white, ix)
    assert transitive(*left, *right)
    loops = []
    for a, b in zip(left, right, strict=True):
        for comp in parts(a, b):
            v = comp[0]
            row = []
            while not row or v != comp[0]:
                row.extend([v + 1, -(b[v] + 1)])
                v = a[b[v]]
            assert sorted(abs(x) - 1 for x in row) == sorted(comp)
            loops.append(row)
    # Vertex stars of the graph are the Klein orbits.
    parent = list(range(m // 2))
    pins = []
    for i, group in enumerate([*black, *white]):
        assert len(group) == 4
        if i < len(black):
            continue
        for e in group:
            j = next(k for k, t in enumerate(black) if e in t)
            a, b = parent[i], parent[j]
            if a != b:
                pins.append([ix[e] + 1])
                parent = [a if g == b else g for g in parent]
    assert len(pins) == m // 2 - 1
    # One binary unknown per circuit, one row per cell.
    bits = [0] * m
    for k, row in enumerate(loops):
        for i in row:
            bits[abs(i) - 1] |= 1 << k
    dim = len(loops) - rank(bits)
    free, torsion = invariants(m, loops + pins)
    b1 = free + sum(x % 2 == 0 for x in torsion)
    assert dim == len(loops) - m // 2 - 1 + b1
    return left, right, loops + pins, dim, (free, torsion)


def klein(left, right):
    # Independent traversal of a,b and c,d in the two Klein factors.
    return based(
        (left[0], left[1], right[0], right[1]),
        [
            (1, 1),
            (2, 2),
            (1, 2, 1, 2),
            (3, 3),
            (4, 4),
            (3, 4, 3, 4),
            (1, 3),
            (2, 4),
            (1, 2, 3, 4),
        ],
    )


def grid(a, b):
    # Ports of the two even cycles, numbered by the omitted parity.
    assert min(a, b) >= 4 and a % 2 == b % 2 == 0
    tilings = [[], []]
    for i, j in product(range(a), range(b)):
        z = [0] * 4
        for l in (i, (i + 1) % a):
            z[l % 2] = 1 << l
        for l in (j, (j + 1) % b):
            z[2 + l % 2] = 1 << (a + l)
        tile = [(z[k ^ 2] ^ z[k ^ 3], z[k ^ 1] ^ z[k ^ 3]) for k in range(4)]
        tilings[(i + j) % 2].append(tile)
    return tilings


def uniform(h):
    seen = set()
    tiles = []
    for x, y in product(range(4), repeat=2):
        if (x, y) not in seen:
            t = [(x, y), (x ^ h, y), (x, y ^ h), (x ^ h, y ^ h)]
            seen.update(t)
            tiles.append(t)
    return tiles


def main():
    for a, b in [(4, 4), (4, 6), (6, 6)]:
        left, right, rows, dim, ab = system(*grid(a, b))
        m = 2 * a * b
        assert ab == (0, []) and dim == a + b - 1
        eliminate(rows, m)
        if a == b == 4:
            eliminate(klein(left, right), 4 * m)
        print(f"{a} by {b} grid, {m} cells, trivial quotient, label dimension {dim}")
    left, right, rows, dim, ab = system(uniform(1), uniform(2))
    assert ab == (0, [2]) == invariants(64, klein(left, right))
    assert dim == 4
    print(f"Uniform distinct offsets have invariants {ab}, dimension {dim}")


if __name__ == "__main__":
    main()
