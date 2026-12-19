"""Check the paired-loop calculation directly from wires, rotations and programs."""

from random import Random


def dependencies(rows):
    pivots = {}
    for j, val in enumerate(rows):
        mask = 1 << j
        while val:
            key = val.bit_length()
            if key not in pivots:
                pivots[key] = (val, mask)
                break
            v, m = pivots[key]
            val ^= v
            mask ^= m
        if not val:
            yield mask


def rank(rows):
    return len(rows) - len(list(dependencies(rows)))


def cycles_and_form(rotations, edges):
    vertex = {p: i for i, row in enumerate(rotations) for p in row}
    edge = {p: i for i, pair in enumerate(edges) for p in pair}
    assert len(edge) == len(vertex) == 2 * len(edges)
    basis = list(dependencies((1 << vertex[u]) ^ (1 << vertex[v]) for u, v in edges))

    def coefficients(x):
        value = x
        for row in rotations:
            parity = 0
            for p in row:
                j = edge[p]
                value ^= parity << j
                parity ^= (x >> j) & 1
            assert parity == 0
        return value

    def signature(x):
        value = coefficients(x)
        return sum(((value & b).bit_count() % 2) << i for i, b in enumerate(basis))

    rows = [signature(x) for x in basis]
    for i, x in enumerate(rows):
        assert not (x >> i & 1)
        assert all((x >> j & 1) == (y >> i & 1) for j, y in enumerate(rows))

    # Independently count cycles of sigma alpha.
    sigma = {a: b for row in rotations for a, b in zip(row, row[1:] + row[:1])}
    step = {u: sigma[v] for e in edges for u, v in (e, e[::-1])}
    faces = 0
    while step:
        p = next(iter(step))
        while p in step:
            p = step.pop(p)
        faces += 1
    components = len(basis) - len(edges) + len(rotations)
    r = rank(rows)
    assert r == 2 * components - len(rotations) + len(edges) - faces
    return len(basis), r, signature, coefficients


def trace(wires, programs, inputs, outputs):
    w = {a: (b, 1 << j) for j, (a, b) in enumerate(wires)}
    t = {a: (b, 1 << j) for j, (a, b) in enumerate(programs)}
    retained, phi, circuits = [], [], []

    def walk(p, closed):
        x = y = 0
        while p in w:
            p, e = w.pop(p)
            x |= e
            if p in outputs:
                assert not closed
                phi.append(p)
                return
            p, f = t.pop(p)
            y |= f
            if not closed:
                retained.append(f)
        assert closed
        circuits.append((x, y))

    for p in inputs:
        walk(p, False)
    while w:
        walk(next(iter(w)), True)
    assert not t and sorted(phi) == outputs
    return phi, circuits, retained


def trial(rng, m, d):
    n = m * d
    inputs = list(range(2 * n, 2 * n + m))
    outputs = list(range(2 * n + m, 2 * n + 2 * m))
    destinations = list(range(n)) + outputs
    rng.shuffle(destinations)
    wires = list(zip(list(range(n, 2 * n)) + inputs, destinations))
    inventory = [rng.sample(range(d), d) for _ in range(m)]
    assignment = rng.sample(range(m), m)
    programs = []
    orders = []
    for i, j in enumerate(assignment):
        programs.extend((i * d + u, n + i * d + v) for u, v in enumerate(inventory[j]))
        row = [i * d + u + offset for offset in (0, n) for u in range(d)]
        rng.shuffle(row)
        orders.append(row)

    def check(rotations, w, t):
        left = [[p] + row for p, row in zip(inputs, rotations)] + [[p] for p in outputs]
        right = [row[::-1] for row in rotations]
        h, a, so, co = cycles_and_form(left, w)
        r, b, si, ci = cycles_and_form(right, t)
        phi, circuits, retained = trace(w, t, inputs, outputs)
        rows = [so(x) | (si(y) << h) for x, y in circuits]
        for u, v in circuits:
            left_form, right_form = co(u), ci(v)
            for x, y in circuits:
                assert (
                    (left_form & x).bit_count() + (right_form & y).bit_count()
                ) % 2 == 0
        # Each program edge is a loop, so si uses the single-edge basis.
        matrix = [
            sum(((si(y) & f).bit_count() % 2) << j for j, (_, y) in enumerate(circuits))
            for f in retained
        ]
        jrank = rank(
            [
                sum(((si(e) & f).bit_count() % 2) << j for j, f in enumerate(retained))
                for e in retained
            ]
        )
        deficit = (a + b) // 2 - rank(rows)
        assert deficit >= 0 and jrank <= 2 * (rank(matrix) + deficit)
        ports = {p for j, pair in enumerate(t) if (1 << j) in retained for p in pair}
        extra = 0
        for row in rotations:
            runs = sum(
                x in ports and y not in ports for x, y in zip(row, row[1:] + row[:1])
            )
            extra += max(runs - 1, 0)
        assert rank(matrix) <= extra
        return h, r, a, b, phi, rows, len(retained), rank(matrix)

    h, r, _, _, phi, old, used, _ = check(orders, wires, programs)
    start = 2 * n + 2 * m
    brackets = [(start + 2 * j, start + 2 * j + 1) for j in range(2 * n)]
    expanded = [
        [p for u in row for p in (brackets[u][0], u, brackets[u][1])] for row in orders
    ]
    hw, rt, a, b, new_phi, rows, kept, c = check(
        expanded, wires + [e[::-1] for e in brackets], programs + brackets
    )
    assert (hw, rt, a, b) == (h + 2 * n, r + 2 * n, 2 * h, 2 * r)
    assert new_phi == phi and kept == used == c
    assert len(rows) == len(old) + 2 * n
    assert rank(rows[len(old) :]) == h + r - len(old)
    assert rank(rows) == h + r


if __name__ == "__main__":
    rng = Random(112358)
    for m in range(1, 5):
        for d in range(1, 5):
            for _ in range(20):
                trial(rng, m, d)
    print("Paired-loop ranks and terminal paths verified on 320 deterministic trials.")
