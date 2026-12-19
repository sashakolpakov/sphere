"""Check opposite-pair restrictions, vertex splicing and cycle-space losses."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_common_four_cycle_square import product_plane, rotations
from verify_four_cycle_rotations import cycles, inverse, mul, orbit_labels, permutation


def binary_rank(vectors):
    basis = {}
    for value in vectors:
        while value:
            pivot = value.bit_length()
            if pivot not in basis:
                basis[pivot] = value
                break
            value ^= basis[pivot]
    return len(basis)


def check(tau, m, local):
    n = len(tau)
    assert n >= 3 and len(cycles(m)) == 1
    prev, before = inverse(tau), inverse(m)
    u, _ = rotations(tau)
    opposite = mul(u, u)
    j = permutation(4 * n, [(v, v + 2 * n) for v in range(2 * n)])
    slots = [
        (i, 2 * n + prev[i], n + before[i], 3 * n + prev[before[i]]) for i in range(n)
    ]
    x = [-1] * (4 * n)
    for darts, order in zip(slots, local, strict=True):
        for a, b in enumerate(order):
            x[darts[a]] = darts[b]
    components, h = orbit_labels(x, opposite)
    assert h == n and all(len({components[v] for v in row}) == 1 for row in slots)

    vertex, g = orbit_labels(x)
    split_component, o = orbit_labels(x, j)
    eta = mul(m, mul(tau, before))
    block, b = orbit_labels(tau, eta)
    colour, ell = orbit_labels(tau)
    blue_colour, _ = orbit_labels(eta)
    filters = [0] * g
    red_bridge, blue_bridge = [], []
    for i, (red, red_end, blue, blue_end) in enumerate(slots):
        r = {vertex[red], vertex[red_end]}
        s = {vertex[blue], vertex[blue_end]}
        red_bridge.append(len(r) == 2 and r != s)
        blue_bridge.append(len(s) == 2 and r != s)
        for v in (red, red_end):
            filters[vertex[v]] ^= 1 << colour[i]
        for v in (blue, blue_end):
            filters[vertex[v]] ^= 1 << (ell + blue_colour[i])
        assert components[j[red]] == components[tau[i]]
        assert components[j[blue]] == components[eta[i]]
    loss = g - n + b - o
    pure_loss = binary_rank(filters)
    assert pure_loss <= loss

    plane = product_plane(x, inverse(u))
    if plane:
        step = inverse(u)
        walks = cycles(mul(step, x))
        for walk in walks:
            selected = set(walk)
            e = [(i in selected) ^ (step[i] in selected) for i in range(4 * n)]
            assert all(sum(e[i] for i in row) % 2 == 0 for row in cycles(x) + cycles(u))
        assert all(red_bridge[i] or blue_bridge[m[i]] for i in range(n))
        assert pure_loss >= ell
    equal = len(cycles(mul(x, j))) == g
    if equal:
        assert loss <= b <= ell
    if not (equal and plane):
        return False

    assert pure_loss == loss == ell == b and n + o == g
    assert eta == tau and (tau == tuple(range(n)) or len(cycles(tau)[0]) == 2)
    assert sum(red_bridge) + sum(blue_bridge) == n and g == 2 * n
    if tau != tuple(range(n)):
        assert all(len(row) == 2 for row in cycles(mul(x, j)))
    registered = [None] * n
    for name in range(n):
        target = name
        for _ in range(n // 2):
            target = m[target]
        registered[name] = target
    assert tau in (tuple(range(n)), tuple(registered))
    for label in range(b):
        indices = [i for i in range(n) if block[i] == label]
        darts = [v for i in indices for v in slots[i]]
        vertices = {vertex[v] for v in darts}
        pieces = {split_component[v] for v in darts}
        local_loss = len(vertices) - len(indices) + 1 - len(pieces)
        assert local_loss == binary_rank(filters[v] for v in vertices)
        assert len(indices) <= 2 and local_loss <= 2
    return True


def bridge_flags(edges):
    result = []
    for skip, (a, b) in enumerate(edges):
        seen = {a}
        previous = set()
        while previous != seen:
            previous = seen.copy()
            for i, (tail, head) in enumerate(edges):
                if i != skip and (tail in seen or head in seen):
                    seen.update((tail, head))
        result.append(b not in seen)
    return result


def check_general(tau, x):
    n = len(tau)
    u, _ = rotations(tau)
    step = inverse(u)
    square = mul(u, u)
    j = permutation(4 * n, [(i, 2 * n + i) for i in range(2 * n)])
    vertex, g = orbit_labels(x)
    common, h = orbit_labels(x, square)
    block, b = orbit_labels(x, square, j)
    piece, _ = orbit_labels(x, j)
    face = orbit_labels(mul(x, j))[0]
    colour, ell = orbit_labels(tau)
    edges = [(vertex[i], vertex[square[i]]) for i in range(2 * n)]
    bridges = bridge_flags(edges)
    contacts = [tuple(sorted((common[i], common[n + i]))) for i in range(n)]
    frequencies = Counter(contacts)

    # Join the original vertex rotations by splicing inside each common orbit.
    merged = list(x)
    anchor = {}
    for cycle in cycles(x):
        mark = cycle[0]
        component = common[mark]
        if component in anchor:
            other = anchor[component]
            merged[mark], merged[other] = merged[other], merged[mark]
        else:
            anchor[component] = mark
    assert orbit_labels(merged)[1] == h and orbit_labels(merged, j)[1] == b
    merged_face = orbit_labels(mul(merged, j))[0]
    z = sum(
        len({i // n for i in range(2 * n) if common[i] == component}) == 1
        for component in range(h)
    )
    t = n - h + 1
    if not product_plane(x, step):
        return
    pins = {}
    exceptional = 0
    for i, edge in enumerate(contacts):
        if edge[0] == edge[1] or frequencies[edge] != 1:
            exceptional += 1
        else:
            assert bridges[i] or bridges[n + i]
            dart = i if bridges[i] else n + i
            pins.setdefault(colour[i], block[dart])
    assert exceptional <= 2 * t and len(pins) >= ell - 2 * t
    if len(cycles(mul(x, j))) != g:
        return
    assert ell - b + 1 <= 3 * t
    genus_excess = 0
    for d in range(b):
        darts = [i for i in range(4 * n) if block[i] == d]
        o_d = len({piece[i] for i in darts})
        h_d = len({common[i] for i in darts})
        g_d = len({vertex[i] for i in darts})
        edges_d = len(darts) // 2
        split_deficit = 2 * o_d - g_d + edges_d - len({face[i] for i in darts})
        chart_deficit = 2 - h_d + edges_d - len({merged_face[i] for i in darts})
        loss = g_d - h_d + 1 - o_d
        assert loss >= sum(where == d for where in pins.values())
        assert chart_deficit <= split_deficit + 2 * loss
        assert chart_deficit % 2 == 0
        genus_excess += max(0, chart_deficit // 2 - 2)
    assert genus_excess <= 9 * t + z


def main():
    orders = [
        p for p in permutations(range(4)) if orbit_labels(p, (1, 0, 3, 2))[1] == 1
    ]
    rng = Random(71539)
    for n in (3, 4, 6, 9):
        unit = tuple(range(n))
        full = tuple((i + 1) % n for i in range(n))
        u, _ = rotations(unit)
        for x in (mul(u, u), full_star(n), mul(full_star(n), u)):
            check_general(unit, x)
        tree_edges = [(n + i, i + 1) for i in range(n - 1)]
        loops = [(2 * n + i, 3 * n + i) for i in range(0, n, 2)]
        v = permutation(4 * n, tree_edges + loops)
        x = mul(v, u)
        assert product_plane(x, inverse(u)) and len(cycles(x)) == len(
            cycles(mul(v, inverse(u)))
        )
        check_general(unit, x)
        # A prescribed sequence of three-cycles satisfies both necessary tests.
        flags = (0, *([2] * (n - 2)), 3)
        local = [
            permutation(4, [(flag % 2, (flag + 1) % 2, 2 + flag // 2)])
            for flag in flags
        ]
        assert check(unit, full, local)
        for rotation in orders:
            check(full, full, [rotation] * n)
        if n % 2 == 0:
            # Pair opposite local charts by inversion. XJ is a perfect
            # involution here, so the cycle test is exercised separately.
            half = tuple((i + n // 2) % n for i in range(n))
            reflection = (1, 0, 3, 2)
            triad = permutation(4, [(0, 1, 2)])
            partner = mul(reflection, mul(inverse(triad), reflection))
            check(half, full, [triad] * (n // 2) + [partner] * (n // 2))
        for _ in range(90):
            names = rng.sample(range(n), n)
            m = permutation(n, [names])
            tau = tuple(rng.sample(range(n), n))
            check(tau, m, rng.choices(orders, k=n))
            check_general(tau, tuple(rng.sample(range(4 * n), 4 * n)))
    print("Checked opposite-pair bridges, monochrome ranks and block registrations.")


def full_star(n):
    return permutation(4 * n, [tuple(range(n))])


if __name__ == "__main__":
    main()
