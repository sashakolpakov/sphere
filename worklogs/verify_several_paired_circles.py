"""Check signed walks and free factors on several separate paired circles."""

from itertools import product
from random import Random

from verify_all_commuting_registers import invariants
from verify_alternating_paired_products import literal
from verify_arbitrary_paired_chords import chords
from verify_positive_three_letter_return import cycles, inv, mul, orbits, perm
from verify_repeating_paired_circle import rotations
from verify_single_group_walks import normalize


def positions(h):
    return {t: i for i, row in enumerate(orbits(h)) for t in row}


def tree(s, edges):
    owner = list(range(s))
    pins = []
    for i, (a, b) in enumerate(edges, 1):
        x, y = owner[a], owner[b]
        if x != y:
            pins.append([i])
            owner = [x if z == y else z for z in owner]
    assert len(pins) == s - 1
    return pins


def path_words(h, pairs):
    jumps = [0] * len(h)
    for i, (p, _, u, _) in enumerate(pairs, 1):
        jumps[p], jumps[u] = i, -i
    rows = []
    for i, (_, w, _, q) in enumerate(pairs, 1):
        row = []
        t = h[w]
        while t != q:
            if jumps[t]:
                row.append(jumps[t])
            t = h[t]
        rows.append(row + [-i])
    return rows


def signed_orders(s, edges, pairs, d):
    # Subdivide exactly as in the signed walk transfer, retaining both half-edges.
    split = [(v, s + i) for i, edge in enumerate(edges) for v in edge]
    slots = []
    orders = []
    halves = {}
    for i, (p, w, u, q) in enumerate(pairs):
        halves[p] = halves[u] = (2 * i + 1, 2 * i)
        halves[w] = halves[q] = (2 * i, 2 * i + 1)
    by_slot = {}
    count = 0
    for row in orbits(d):
        walk = []
        for t in row:
            for edge in halves[t]:
                by_slot[t, edge] = count
                count += 1
                walk.append(edge)
        slots.append(walk)
    for i, (p, w, u, q) in enumerate(pairs):
        orders.append([by_slot[t, 2 * i] for t in (w, p, q, u)])
        orders.append([by_slot[t, 2 * i + 1] for t in (u, q, p, w)])
    normalize(s + len(edges), split, slots, orders)


def check(h, pairs, exhaust=False):
    r = len(pairs)
    s = cycles(h)
    assert len(h) == 4 * r
    where = positions(h)
    edges = [(where[p], where[w]) for p, w, _, _ in pairs]
    assert all(where[p] == where[u] and where[w] == where[q] for p, w, u, q in pairs)
    pins = tree(s, edges)
    p, m, n = rotations(pairs)
    d = mul(p, h)
    assert mul(inv(p), d) == h
    assert cycles(mul(n, d)) == cycles(mul(m, d)) == r + s
    assert len(list(orbits(d, m, n))) == 1
    t_m = len(list(orbits(d, m)))
    t_n = len(list(orbits(d, n)))
    assert cycles(d) <= r - s + 2 * min(t_m, t_n)
    signed_orders(s, edges, pairs, d)
    signs = [0] * len(h)
    for i, (a, b, c, e) in enumerate(pairs, 1):
        signs[a] = signs[c] = -i
        signs[b] = signs[e] = i
    walks = [[signs[t] for t in row] for row in orbits(d)]
    qrank, qtorsion = invariants(r, walks + pins)
    assert qrank >= r - s + t_m + t_n - cycles(d)
    if cycles(d) == r - s + 2 * t_n:
        red = path_words(h, pairs)
        assert invariants(r, red) == (qrank + t_n - 1, qtorsion)
        if exhaust:

            def count(rows):
                return sum(literal(rows, x) for x in product(range(6), repeat=r))

            assert count(red) == count(walks + pins) * 6 ** (t_n - 1)
    return t_n, cycles(d), qrank, qtorsion


def example(r, bridge=False):
    pairs = [(i, i + 3, i + 2, i + 1) for i in range(0, 4 * r, 4)]
    if bridge:
        u = 4 * r
        pairs.append((u, u + 2, u + 1, u + 3))
        h = perm(u + 4, list(range(u + 2)), [u + 2, u + 3])
    else:
        h = perm(4 * r, list(range(4 * r)))
    assert check(h, pairs, len(pairs) <= 5) == (r + 1, 3 * r + 1, 0, [])


def mixed(edges, rng):
    s = 1 + max(max(e) for e in edges)
    pairs = [None] * len(edges)
    red = {}
    blue = {}
    first = 0
    blocks = []
    for v in range(s):
        out = [i for i, e in enumerate(edges) if e[0] == v]
        entering = [i for i, e in enumerate(edges) if e[1] == v]
        sites = list(range(first, first + 2 * (len(out) + len(entering))))
        first += len(sites)
        blocks.append(sites)
        a = sorted(rng.sample(sites, 2 * len(out)))
        b = sorted(set(sites) - set(a))
        rng.shuffle(out)
        rng.shuffle(entering)
        red.update(zip(out, chords(a, rng), strict=True))
        blue.update(zip(entering, chords(b, rng), strict=True))
    for i in range(len(edges)):
        p, u = red[i]
        w, q = blue[i]
        pairs[i] = (p, w, u, q)
    check(perm(first, *blocks), pairs)


def main():
    for r in (1, 2, 4, 8):
        example(r)
        example(r, True)
    # An unpinned free letter and a cyclic group of order two.
    assert check(perm(8, list(range(8))), [(0, 1, 2, 3), (4, 7, 6, 5)], True) == (
        2,
        5,
        0,
        [2],
    )
    # Distinct monochromatic circles.
    assert check(perm(4, [0, 1], [2, 3]), [(0, 2, 1, 3)], True) == (1, 1, 0, [])
    rng = Random(59231)
    for s in (1, 2, 5, 10):
        for extra in (0, 2, 8):
            edges = [(i, (i + 1) % s) for i in range(s)]
            edges += [(rng.randrange(s), rng.randrange(s)) for _ in range(extra)]
            mixed(edges, rng)
    print(
        "Verified the walk rotations, component inequalities and free-factor formula."
    )


if __name__ == "__main__":
    main()
