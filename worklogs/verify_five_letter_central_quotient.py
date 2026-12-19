"""Verify the five-letter slot and quotient formulas on lifted permutation actions."""

from math import gcd


def compose(left, right):
    return tuple(left[i] for i in right)


def inverse(p):
    out = list(range(len(p)))
    for i, target in enumerate(p):
        out[target] = i
    return tuple(out)


def classes(*perms):
    degree = len(perms[0])
    block = [-1] * degree
    sizes = []
    for i in range(degree):
        if block[i] >= 0:
            continue
        block[i] = len(sizes)
        queue = [i]
        for v in queue:
            for p in perms:
                w = p[v]
                if block[w] < 0:
                    block[w] = block[i]
                    queue.append(w)
        sizes.append(len(queue))
    return tuple(block), sizes


def xor_row(*items):
    row = 0
    for item in items:
        row ^= 1 << item
    return row


def basis(rows):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length()
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    return pivots


def double_lift(rotation, edge, modulus):
    # Use two opposite copies of the same rotation. Central exponents
    # +2 and -3 make u^3=w^-2; the h=u^-1 w^-1 lift has unit transport.
    size = len(edge)
    assert gcd(size, modulus) == 1
    reverse = inverse(rotation)

    def index(i, lane, fibre):
        return (lane * size + i) * modulus + fibre % modulus

    u, w, j = [], [], []
    for lane in (0, 1):
        sign = 1 - 2 * lane
        local_u = (rotation, reverse)[lane]
        for i in range(size):
            for fibre in range(modulus):
                u.append(index(local_u[i], lane, fibre + sign * 2))
                w.append(index(edge[i], lane, fibre - sign * 3))
                j.append(index(i, 1 - lane, fibre))
    return tuple(u), tuple(w), tuple(j)


def verify(rotation, edge, modulus):
    u, w, j = double_lift(rotation, edge, modulus)
    total = len(u)
    points = range(total)
    ident = tuple(points)
    ui, wi = inverse(u), inverse(w)
    u2 = compose(u, u)
    c = compose(u, u2)
    assert c == compose(wi, wi)
    assert compose(j, compose(w, j)) == wi
    assert compose(j, compose(u, j)) == ui
    h = compose(ui, wi)
    x = compose(inverse(u2), j)
    a = compose(u, x)
    hi = inverse(h)
    assert compose(x, x) == compose(a, a) == ident
    assert all(x[p] != p and a[p] != p for p in points)
    assert compose(a, compose(h, a)) == hi
    assert compose(hi, compose(x, h)) == compose(x, compose(a, x))
    lanes, sizes = classes(h)
    assert sizes == [total // 2] * 2
    assert all(lanes[a[p]] != lanes[p] for p in points)

    def step(p, direction):
        # The numerical clock has the opposite h direction in the other lane.
        return h[p] if direction == 1 - 2 * lanes[p] else hi[p]

    raw_rows = []
    translated_rows = []
    for p in points:
        # Trace slots directly. At p, 0 means the straight pin,
        # +/-1 means a numerical slot. Reversing direction enters
        # the other tetrahedron along that numerical edge.
        start, slot = p, 0
        visits = []
        while True:
            d = 1 - 2 * lanes[start]
            dest = x[start]
            e = 1 - 2 * lanes[dest]
            arrival = {0: e, d: 0, -d: -e}[slot]
            visits.append(start)
            if arrival == 0:
                assert dest == a[p]
                break
            assert len(visits) <= 2
            start, slot = step(dest, arrival), -arrival
        assert visits == [p, h[x[p]], x[a[p]]]
        raw_rows.extend((xor_row(*visits), xor_row(p, x[p])))
        # The f label at p equals g_(up).
        translated_rows.extend((xor_row(wi[p], u[p], u2[p]), xor_row(j[p], p)))
    relabelled_rows = [
        sum(1 << u[i] for i in points if row & (1 << i)) for row in raw_rows
    ]
    original_rank = len(basis(relabelled_rows))
    assert original_rank == len(basis(translated_rows))
    assert original_rank == len(basis(relabelled_rows + translated_rows))

    fibre, fibre_sizes = classes(c)
    assert fibre_sizes == [modulus] * (total // modulus)
    reps = [fibre.index(i) for i in range(len(fibre_sizes))]
    pu, pw, pj = (tuple(fibre[p[i]] for i in reps) for p in (u, w, j))
    vertex, vertices = classes(pu, pj)
    letters, edges = classes(pw, pj)
    projected = [
        xor_row(letters[p], letters[pu[p]], letters[pu[pu[p]]])
        for p in range(len(reps))
    ]
    assert len({(vertex[p], row) for p, row in enumerate(projected)}) == len(vertices)
    projected_dimension = len(edges) - len(basis(projected))
    assert total - original_rank >= projected_dimension >= len(edges) - len(vertices)
    return len(edges), len(vertices), total - original_rank


if __name__ == "__main__":
    # A single edge, a three-leaf star, and two triples linked by three edges.
    # The last chart has two independent cycles and supplies a failing quotient.
    stocks = (
        ((0, 1), (1, 0)),
        ((1, 2, 0, 3, 4, 5), (3, 4, 5, 0, 1, 2)),
        ((1, 2, 0, 4, 5, 3), (3, 4, 5, 0, 1, 2)),
    )
    for i, (rotation, edge) in enumerate(stocks):
        for modulus in (1, 5, 7, 11):
            edges, vertices, corank = verify(rotation, edge, modulus)
            print(
                f"chart {i}, central order {modulus}, E−V {edges - vertices}, binary corank {corank}"
            )
