"""Verify the path-signing and spanning-tree facts for the quartet word test."""

from itertools import combinations, product
from random import Random

from verify_path_matching_free_words import choose
from verify_schreier_fibre_forests import ct, cycles, orbits


def path(g):
    m = 4 * g + 1
    a = [0] + [i + 1 if i % 2 else i - 1 for i in range(1, m)]
    u = [i ^ 1 for i in range(m - 1)] + [m - 1]
    return a, u


def change(b, left, right, flip):
    new = b[:]
    for d in (0, 1):
        i, j = 2 * left + d, 2 * right + (d ^ flip)
        new[i], new[j] = j, i
    return new


def greedy(a, u, pairs):
    b = u[:]
    for left, right in pairs:
        options = [change(b, left, right, flip) for flip in (0, 1)]
        connected = [new for new in options if ct(a, new) == 1]
        assert len(connected) == 1
        b = connected[0]
    return b


def tree(edges, g):
    reached = {0}
    for _ in range(g):
        for x, y in edges:
            if x in reached or y in reached:
                reached.update((x, y))
    return len(reached) == g + 1


def full_binary_rank(rows):
    basis = {}
    for w in rows:
        while w and w.bit_length() in basis:
            w ^= basis[w.bit_length()]
        if not w:
            return False
        basis[w.bit_length()] = w
    return True


def circuits(a, b, v, names):
    shifted = [b[a[k]] for k in b]
    result = []
    for comp in orbits(shifted, v):
        if any(shifted[i] == i or v[i] == i for i in comp):
            continue
        result.append([(names[i], names[v[i]]) for i in comp if i < v[i]])
    return result


def check_minors(rows, g):
    counts = []
    for chosen in combinations(rows, g):
        count = sum(tree(edges, g) for edges in product(*chosen))
        masks = []
        for row in chosen:
            mask = 0
            for x, y in row:
                mask ^= (1 << x) ^ (1 << y)
            masks.append(mask >> 1)
        assert full_binary_rank(masks) == bool(count % 2)
        counts.append(count)
    return counts


def noncrossing(v, order):
    pos = {site: j for j, site in enumerate(order)}
    pairs = [sorted((pos[i], pos[j])) for i, j in enumerate(v) if i < j]
    return all(not (a < c < b < d) for a, b in pairs for c, d in pairs)


def check_compression(a, u, b, v):
    y = [b[v[j]] for j in b]
    # The common fixed site is retained even when its two fixed steps agree.
    sites = [i for i in range(len(a)) if u[i] == i or y[i] != u[i]]
    local = {i: j for j, i in enumerate(sites)}
    # Directly assemble the neutral path components, including an initial
    # segment ending at the old A-fixed site.
    effective = list(range(len(sites)))
    neutral = list(range(len(a)))
    for i in range(len(a)):
        if i not in local:
            neutral[i] = u[i]
    for comp in orbits(a, neutral):
        ends = sorted(comp.intersection(local))
        assert len(ends) in (1, 2)
        if len(ends) == 2:
            i, j = [local[k] for k in ends]
            effective[i], effective[j] = j, i
    u0 = [local[u[i]] for i in sites]
    y0 = [local[y[i]] for i in sites]
    assert ct(effective, u0) == 1
    assert ct(effective, y0) == ct(a, y)
    h = len(sites) // 2
    delta = h + 1 - ct(effective, y0)
    assert ct(u0, y0) <= delta + 1


def verify_boundary(g, flips):
    a, u = path(g)
    b = u[:]
    for i, bit in enumerate(flips):
        b = change(b, i, i + g, bit)
    if ct(a, b) != 1:
        return False
    y = u[:]
    y[: 2 * g] = a[: 2 * g]
    y[2 * g - 1], y[-1] = len(a) - 1, 2 * g - 1
    v = [b[y[j]] for j in b]
    if not noncrossing(v, next(cycles([u[j] for j in a]))):
        return False
    names = [1 + i // 2 % g for i in range(4 * g)] + [0]
    rows = circuits(a, b, v, names)
    active = [[(i, j) for i, j in row if i != j] for row in rows]
    assert len(active) == g and all(len(es) == 1 for es in active)
    assert tree([es[0] for es in active], g)
    return True


if __name__ == "__main__":
    rng = Random(80521)
    for g in (1, 2, 3, 4, 9, 20):
        a, u = path(g)
        for _ in range(12):
            order = rng.sample(range(2 * g), 2 * g)
            greedy(a, u, zip(order[::2], order[1::2]))
    for g in range(1, 5):
        for _ in range(24):
            a, u, b, v, c = choose(g, rng)
            names = [abs(row[0]) if row else 0 for row in c]
            check_minors(circuits(a, b, v, names), g)
            check_compression(a, u, b, v)
    a, u = path(2)
    b = [5, 4, 7, 6, 1, 0, 3, 2, 8]
    v = [0, 7, 8, 5, 6, 3, 4, 1, 2]
    assert ct(a, b) == 1 and noncrossing(v, next(cycles([u[i] for i in a])))
    names = [1, 1, 2, 2, 1, 1, 2, 2, 0]
    assert check_minors(circuits(a, b, v, names), 2) == [2]
    for g in range(1, 7):
        assert any(verify_boundary(g, bits) for bits in product((0, 1), repeat=g))
    print("Path signings, tree parities, the counterexample and the boundary inverse agree.")
