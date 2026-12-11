"""Check transverse disk factorizations, block marks and primitive Hopf gate monodromy."""

import argparse
from collections import Counter
from itertools import permutations, product
from math import comb, factorial, lcm
from subprocess import run


def cycles(p):
    unseen = set(range(len(p)))
    result = []
    while unseen:
        orbit = []
        x = min(unseen)
        while x in unseen:
            orbit.append(x)
            unseen.remove(x)
            x = p[x]
        result.append(orbit)
    return result


def compose(a, b):
    return tuple(a[i] for i in b)


def inverse(a):
    inv = [0] * len(a)
    for x, y in enumerate(a):
        inv[y] = x
    return tuple(inv)


def power(a, n):
    result = tuple(range(len(a)))
    while n:
        if n & 1:
            result = compose(result, a)
        a = compose(a, a)
        n //= 2
    return result


def disk_factors(n):
    w = tuple((i + 1) % n for i in range(n))
    catalog = []
    for a in permutations(range(n)):
        b = compose(inverse(a), w)
        if len(cycles(a)) + len(cycles(b)) == n + 1:
            catalog.append(a)
    return catalog


def check_disk_catalogues():
    for n in range(1, 8):
        catalog = disk_factors(n)
        assert len(catalog) == comb(2 * n, n) // (n + 1)
        marked = Counter(len(block) for a in catalog for block in cycles(a))
        assert all(marked[j] == comb(2 * n - j - 1, n - 1) for j in range(1, n + 1))
    print("All disk factorizations and marked block counts agree through size 7.")
    for n, arity in ((5, 3), (4, 4)):
        identity = tuple(range(n))
        w = tuple((i + 1) % n for i in range(n))
        per = list(permutations(range(n)))
        lengths = {p: n - len(cycles(p)) for p in per}
        count = 0
        for prefix in product(per, repeat=arity - 1):
            first = identity
            for p in prefix:
                first = compose(first, p)
            last = compose(inverse(first), w)
            if sum(lengths[p] for p in prefix) + lengths[last] == n - 1:
                count += 1
        assert count == comb(arity * n, n) // ((arity - 1) * n + 1)
        print(f"{arity} arc factors on {n} sheets give {count} disk choices.")


def fixture_rows(cycle_length, number, p):
    short = [a for a in disk_factors(cycle_length) if max(map(len, cycles(a))) < p]
    rest = disk_factors(cycle_length - p)[-1]
    anchored = tuple((x + 1) % p for x in range(p)) + tuple(p + x for x in rest)
    return [anchored] + [short[(11 * i) % len(short)] for i in range(1, number)]


def fixture(d, k, p):
    horizontal = fixture_rows(d, k, p)
    vertical = fixture_rows(k, d, p)
    w = tuple(y * d + (x + 1) % d for y in range(k) for x in range(d))
    ell = tuple(((y + 1) % k) * d + x for y in range(k) for x in range(d))
    a = tuple(y * d + horizontal[y][x] for y in range(k) for x in range(d))
    c = tuple(vertical[x][y] * d + x for y in range(k) for x in range(d))
    torsion = lcm(*range(1, p))
    for g in (a, c):
        survivor = [cycle for cycle in cycles(power(g, torsion)) if len(cycle) > 1]
        assert len(survivor) == 1 and len(survivor[0]) == p
    assert compose(w, ell) == compose(ell, w)
    return horizontal, vertical, (w, ell, a, c)


def check_group(generators):
    args = ["PermList([" + ",".join(str(x + 1) for x in a) + "])" for a in generators]
    group = "Group([" + ",".join(args) + "])"
    command = "Print(Size(" + group + '), "\\n");; QUIT;'
    result = run(
        ["gap", "-q", "-b"], input=command, text=True, capture_output=True, check=True
    )
    observed = int(result.stdout.strip())
    assert observed == factorial(len(generators[0]))
    print(f"GAP gives the full symmetric group of order {observed}.")


def transverse_page(row, shift, prefix, rim, split_outer=False):
    s = len(row)
    permutations_ = (tuple(range(s)), row, shift)
    backs = tuple(inverse(p) for p in permutations_)
    # Crossing the three successive diameter segments from the upper
    # polygon uses id, row, shift. The interior branch point between
    # two cuts identifies upper sites in cycles of the relative map.
    point_ids = []
    for j in range(2):
        labels = [None] * s
        for orbit in cycles(compose(backs[j + 1], permutations_[j])):
            for i in orbit:
                labels[i] = ("point", prefix, j, orbit[0])
        point_ids.append(labels)
    disk = []
    for half in range(2):
        for sheet in range(s):
            cuts = [back[sheet] if half else sheet for back in backs]
            vertices = [
                rim(cuts[0], 0),
                point_ids[0][cuts[0]],
                point_ids[1][cuts[1]],
                rim(cuts[2], 1),
            ]
            centre = ("polygon", prefix, half, sheet)
            for j, cut in enumerate(cuts):
                edge = ("diameter", prefix, j, cut)
                disk.extend(
                    [(centre, vertices[j], edge), (centre, edge, vertices[j + 1])]
                )
            if split_outer:
                edge = ("rim-mid", prefix, half, sheet)
                disk.extend([(centre, vertices[3], edge), (centre, edge, vertices[0])])
            else:
                disk.append((centre, vertices[3], vertices[0]))
    return disk


def mesh_side(rows, vertical):
    """Cone the two capped disk pages of each gate and retain their actual side annuli."""
    s, number = len(rows[0]), len(rows)
    side = int(vertical)

    def boundary(u, t):
        u, t = u % (2 * s), t % (2 * number)
        return ("torus", t, u) if vertical else ("torus", u, t)

    tetrahedra = []
    for row_id, row in enumerate(rows):
        mid = 2 * row_id
        shift = tuple((i + 1) % s for i in range(s))
        disk = transverse_page(
            row, shift, (side, row_id), lambda i, b, mid=mid: boundary(2 * i + b, mid)
        )
        for direction in (-1, 1):
            apex = ("star", side, row_id, direction)
            end = mid + direction
            cap = ("end", side, end % (2 * number))
            faces = list(disk)
            for u in range(2 * s):
                faces.append((cap, boundary(u, end), boundary(u + 1, end)))
                low = min(mid, end)
                v00, v10 = boundary(u, low), boundary(u + 1, low)
                v01, v11 = boundary(u, low + 1), boundary(u + 1, low + 1)
                faces.extend([(v00, v10, v11), (v00, v01, v11)])
            tetrahedra.extend((apex, *face) for face in faces)
    return tetrahedra


def native_triangulation(cells):
    from verify_edge_orbit_sphere_registration import regina

    tri = regina.Triangulation3()
    tets = [tri.newTetrahedron() for _ in cells]
    pending = {}
    for t, vertices in enumerate(cells):
        for j in range(4):
            key = frozenset(vertices[:j] + vertices[j + 1 :])
            assert len(key) == 3
            if key not in pending:
                pending[key] = t, j
                continue
            previous, opposite = pending.pop(key)
            other = cells[previous]
            mapping = [
                opposite if i == j else other.index(v) for i, v in enumerate(vertices)
            ]
            tets[t].join(j, tets[previous], regina.Perm4(*mapping))
    assert tri.isValid() and tri.isOrientable()
    return tri


def check_native(horizontal, vertical):
    cells = mesh_side(horizontal, False) + mesh_side(vertical, True)
    tri = native_triangulation(cells)
    assert tri.isClosed()
    size = tri.size()
    tri.simplify()
    assert tri.isSphere()
    print(
        f"Regina recognizes the actual {size}-tetrahedron transverse gate filling as S³."
    )


def split_fixture(generators, d, s):
    w, ell, a, c = generators
    size = len(w)
    extra = tuple(range(size, size + s))
    start = d
    branch_cycle = list(range(start, start + d)) + list(extra)
    extended = list(a + extra)
    for i, j in zip(branch_cycle, branch_cycle[1:] + branch_cycle[:1], strict=True):
        extended[i] = j
    return w + extra, ell + extra, tuple(extended), c + extra


def check_merger_plug(d, s):
    n = d + s
    row = tuple((i + 1) % n for i in range(n))
    shift = tuple((i + 1) % d if i < d else i for i in range(n))

    def rim(i, b):
        return "rim", i, b

    prefix = ("merger",)
    surface = transverse_page(row, shift, prefix, rim, split_outer=True)
    cells = []
    caps = []
    for side in range(2):
        apex = ("cone", side)
        cells.extend((apex, *triangle) for triangle in surface)
        for j, orbit in enumerate(cycles(shift)):
            vertices = []
            for i in orbit:
                vertices.extend(
                    [
                        rim(i, 0),
                        ("rim-mid", prefix, 0, i),
                        rim(i, 1),
                        ("rim-mid", prefix, 1, shift[i]),
                    ]
                )
            for i, u in enumerate(vertices):
                triangle = (("cap", side, j), u, vertices[(i + 1) % len(vertices)])
                cells.append((apex, *triangle))
                caps.append((("closing", j), *triangle))
    punctured = native_triangulation(cells)
    assert punctured.isConnected() and punctured.countBoundaryComponents() == s + 1
    assert all(c.eulerChar() == 2 for c in punctured.boundaryComponents())
    closed = native_triangulation(cells + caps)
    assert closed.isClosed()
    closed.simplify()
    assert closed.isSphere()
    print(
        f"Regina finds {s + 1} spherical boundaries on the merged gate and recognizes its capping as S³."
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gap", action="store_true")
    parser.add_argument("--regina", action="store_true")
    args = parser.parse_args()
    check_disk_catalogues()
    horizontal, vertical, generators = fixture(5, 4, 3)
    if args.gap:
        check_group(generators)
        check_group(split_fixture(generators, 5, 2))
    if args.regina:
        check_native(horizontal, vertical)
        check_merger_plug(5, 2)


if __name__ == "__main__":
    main()
