"""Direct native test for a simultaneous three-edge insertion with one cycle merge."""

from functools import cache
from itertools import permutations, product

from verify_full_wreath_native_doubling import triangulation
from verify_growing_common_power_roots import cycles, orbit_names, relative


def insert_after(row, source):
    extended = list(row) + [len(row)]
    extended[source], extended[-1] = extended[-1], extended[source]
    return tuple(extended)


@cache
def sphere(a, b, c):
    table = triangulation((tuple(range(len(a))), a, b, c))
    return table.isValid() and not table.isIdeal() and table.isSphere()


def cycle_names(row):
    return {site: i for i, cycle in enumerate(cycles(row)) for site in cycle}


def check(n):
    counts = [0, 0]
    rows = tuple(permutations(range(n)))
    for a, b, c in product(rows, repeat=3):
        if len(set(orbit_names(a, b).values())) != 1 or not sphere(a, b, c):
            continue
        k, f, g = map(cycle_names, (relative(a, b), relative(a, c), relative(b, c)))
        bc = orbit_names(b, c)
        for v, w, t in product(range(n), repeat=3):
            if k[v] != k[w] or f[v] != f[t] or g[w] == g[t]:
                continue
            result = sphere(insert_after(a, v), insert_after(b, w), insert_after(c, t))
            assert result == (bc[w] != bc[t]), (a, b, c, v, w, t)
            counts[int(result)] += 1
    return counts


if __name__ == "__main__":
    for n, expected in ((2, [4, 4]), (3, [306, 258]), (4, [28344, 20616])):
        counts = check(n)
        assert counts == expected
        print(f"Degree {n}: {counts[1]} spheres and {counts[0]} other outputs.")
