"""Check packet joins, quadratic recovery, and Gaussian lattice recurrences."""

from itertools import combinations, product

from verify_four_column_mother import C, alt, intersections, orbits


def packet_maps(p, i):
    assert i**2 % p == p - 1
    a = [pow(i, j, p) for j in range(4)]
    b = [pow(x, -1, p) for x in a]
    return a, b


def combine(p, *terms):
    coeff, vectors = zip(*terms)
    return tuple(sum(c * v for c, v in zip(coeff, col)) % p for col in zip(*vectors))


def line_tree(p, r):
    if not r:
        return [], ()
    old, endpoint = line_tree(p, r - 1)
    lines = [
        (tuple(q + (j,) for q in line), color) for j in range(p) for line, color in old
    ]
    used = {color for line, color in old if endpoint in line}
    lines.append((tuple(endpoint + (j,) for j in range(p)), min({0, 1} - used)))
    count = {}
    for line, _ in lines:
        for point in line:
            count[point] = count.get(point, 0) + 1
    assert max(count.values()) <= 2
    return lines, next(v for v, degree in count.items() if degree == 1)


def anchors(p, r):
    sets = list(product(range(p), repeat=r - 1))
    first = [tuple((x,) + s for x in range(p)) for s in sets]
    rest = [tuple((color,) + v for v in line) for line, color in line_tree(p, r - 1)[0]]
    for steps in (first, rest):
        assert len(set().union(*steps)) == len(steps) * p
    return [(1, first), (2, rest)]


def make(p, i, r, w):
    a, b = packet_maps(p, i)
    W = list(product(range(p), repeat=r))
    A = []
    B = {}
    for X, Y in product(W, repeat=2):
        f = w(X, Y)
        for t, s in product(range(p), repeat=2):
            s0 = [(t + j * s - j * j) % p for j in a]
            row = tuple((combine(p, (1, Y), (j, X), (l, f)), l) for j, l in zip(b, s0))
            # The negative quadratic coefficient is minus w.
            quadratic = combine(
                p, *[(pow(4 * j * j, -1, p), v) for j, (v, _) in zip(b, row)]
            )
            assert combine(p, (-1, quadratic)) == f
            Y1 = combine(p, (1, Y), (t, f))
            X1 = combine(p, (1, X), (s, f))
            assert (s, t, X1, Y1) not in B
            B[s, t, X1, Y1] = tuple(
                (combine(p, (1, Y1), (j, X1)), (t + j * s) % p) for j in b
            )
            A.append(row)
    changed = set()
    for s, lines in anchors(p, r):
        for line in lines:
            x0 = line[0]
            z = combine(p, (1, line[1]), (-1, x0))
            for t in range(p):
                for X1 in line:
                    for Y1 in W:
                        x = line.index(X1)
                        idx = (s, t, X1, Y1)
                        assert idx not in changed
                        changed.add(idx)
                        # Keep y fixed, in each coset of F_p z.
                        B[idx] = tuple(
                            (
                                combine(p, (1, Y1), (j, x0), (l * x + j * j, z)),
                                (t + j * s) % p,
                            )
                            for j, l in zip(b, a)
                        )
    return A, list(B.values())


def check_lines(A, B):
    shifts = intersections(A, B)
    for j in range(4):
        P = [p for c, p in zip(C, shifts) if j in c]
        a, b, c = [alt(x, y) for x, y in combinations(P, 2)]
        components = orbits([a, b], len(A))
        n = len({row[j] for row in A})
        assert len(components) == n
        cycles = [{q[0] for q in orbits([m], len(A))} for m in (a, b, c)]
        for group in components:
            assert len(group) == n
            assert sum(len(g.intersection(group)) for g in cycles) == n + 2


def check_tables(p, i):
    a, _ = packet_maps(p, i)

    def pair(k, z, t, j):
        x, y = a[j % 4], a[(j + 1) % 4]
        s = a[k % 4] * z
        return (
            (t + (x + y) * s - x * x - x * y - y * y) % p,
            (-x * y * (s - x - y)) % p,
        )

    for z, k, t in product(range(p), range(4), range(p)):
        e = (-1) ** k
        hi, lo = z - 1 + i, z - 1 - i
        # Upper t-coordinates of (6) refer to g at the matched A row.
        assert pair(k, z, t, k - 1) == (
            (t + e * (1 - i) * (z - 1) + e) % p,
            a[(1 - k) % 4] * hi % p,
        )
        assert pair(k, z, t, k) == (
            (t + e * (1 + i) * (z - 1) + e) % p,
            a[(-1 - k) % 4] * lo % p,
        )
        target = ((t + e) % p, a[(2 - k) % 4] * z % p)
        assert pair(k + 1, lo, t - e * (1 + i) * (z - 1), k - 1) == target
        assert pair(k - 1, hi, t - e * (1 - i) * (z - 1), k) == target
        diff = 2 * e * (1 - i) * (z - 1)
        assert (diff % p == 0) == (z == 1)


def check_tilings():
    p = 5
    W = list(product(range(p), repeat=2))
    nonzero = (1, 2)
    zero = (0, 0)
    line = {combine(p, (j, nonzero)) for j in range(p)}

    def fill(x, y):
        return nonzero if x in line and y in line else zero

    for t, s in product(range(p), repeat=2):
        assert (
            len(
                {
                    (
                        combine(p, (1, x), (s, fill(x, y))),
                        combine(p, (1, y), (t, fill(x, y))),
                    )
                    for x, y in product(W, repeat=2)
                }
            )
            == len(W) ** 2
        )


if __name__ == "__main__":
    check_tilings()
    for p, i in [(5, 2), (13, 5), (17, 4), (29, 12), (37, 6)]:
        check_tables(p, i)
    for r in [1, 2]:
        check_lines(*make(5, 2, r, lambda x, y, r=r: (0,) + (1,) * (r - 1)))
    print("Gaussian packet joins, tilings, and propagation checked.")
