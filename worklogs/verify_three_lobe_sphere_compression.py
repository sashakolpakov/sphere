"""Compare both native sphere recognitions for the opposite full clocks."""
from itertools import permutations

from verify_opposite_clocks_on_two_lobes import compose, inv, length, orbits, planar
from verify_simultaneous_cube_insertions import material


def sew_lobes(rows):
    m = len(rows[0])
    return tuple(j * m + k for j, p in enumerate(rows) for k in p)


def check(m):
    q = tuple((i + 1) % m for i in range(m))
    sy = list(permutations(range(m)))
    total = spheres = 0
    for p in sy:
        if length(p) != m - 1:
            continue
        for u in sy:
            x = inv(compose(p, u))
            if length(x) + length(u) != m - 1 or not planar(u, q):
                continue
            for v in sy:
                y = inv(compose(v, q))
                if length(y) + length(v) != m - 1 or not planar(v, p):
                    continue
                if not planar(x, y) or orbits(x, y) != 1:
                    continue
                if orbits(u, v) != m - length(u) - length(v):
                    continue
                t = compose(inv(u), inv(v))
                assert planar(t, x) and planar(t, y)
                across = tuple((i + m) % (3 * m) for i in range(3 * m))
                a = sew_lobes((p, u, x))
                c = sew_lobes((v, q, y))
                big = material((across, a, c))
                small = material((t, x, y))
                assert big.homology() == small.homology()
                assert big.isSphere() == small.isSphere()
                spheres += int(big.isSphere())
                total += 1
    return total, spheres


if __name__ == '__main__':
    for size in range(1, 5):
        print(size, check(size))
