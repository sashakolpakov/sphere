"""Check all eight plane families of four-element packets."""

from itertools import combinations, product

from verify_four_column_mother import C, alt, intersections, orbits
from verify_gaussian_packets import anchors


def mul(a, v):
    """Multiply a vector in base-four notation by a scalar."""
    if not a or not v:
        return 0
    q, r = divmod(v, 4)
    return 4 * mul(a, q) + (1 + (a + r - 2) % 3 if r else 0)


def as_int(vec):
    return sum(a * 4**j for j, a in enumerate(vec))


def make(r):
    size = 4**r
    grid = range(size)
    small = range(4)
    first = 1 if r == 1 else 4
    direction = 0 if r < 2 else first
    domain = {mul(j, direction) for j in small}
    A = []
    B = {}
    for X, Y in product(grid, repeat=2):
        w = direction if X - X % 4 in domain and Y - Y % 4 in domain else 0
        for s, t in product(small, repeat=2):
            X1 = X ^ mul(s, w)
            Y1 = Y ^ mul(t, w)
            assert (s, t, X1, Y1) not in B
            l = [t ^ mul(j, s) for j in small]
            B[s, t, X1, Y1] = tuple(4 * (Y1 ^ mul(j, X1)) + l[j] for j in small)
            u = [v ^ mul(j, j) for j, v in enumerate(l)]
            row = tuple(4 * (Y ^ mul(j, X) ^ mul(u[j], w)) + u[j] for j in small)
            A.append(row)
            v1 = (row[1] >> 2) ^ (row[0] >> 2)
            v2 = (row[2] >> 2) ^ (row[0] >> 2)
            assert v2 ^ mul(2, v1) == w
    for s, lines in anchors(4, r):
        for line in lines:
            x0 = as_int(line[0])
            z = x0 ^ as_int(line[1])
            for p, t, Y1 in product(line, small, grid):
                X1 = as_int(p)
                key = s, t, X1, Y1
                B[key] = tuple(
                    v ^ (4 * mul(mul(j, j), z)) for j, v in enumerate(B[key])
                )
    return A, list(B.values())


def check(r):
    A, B = make(r)
    T = intersections(A, B)
    n = 4 ** (r + 1)
    for j, incident in product(range(4), [False, True]):
        P = [m for c, m in zip(C, T) if (j in c) == incident]
        a, b, c = [alt(x, y) for x, y in combinations(P, 2)]
        components = orbits([a, b], len(A))
        assert len(components) == n
        starts = [{q[0] for q in orbits([p], len(A))} for p in (a, b, c)]
        for group in components:
            assert len(group) == n
            assert sum(len(t.intersection(group)) for t in starts) == n + 2
        assert all(len(cyc) % 2 == 0 for p in (a, b, c) for cyc in orbits([p], len(A)))


if __name__ == "__main__":
    for r in range(1, 4):
        check(r)
    print("Eight local tests and recovery verified for n = 16, 64, 256.")
