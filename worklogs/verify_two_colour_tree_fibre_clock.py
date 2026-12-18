"""Verify the circuit splices and two-colour lift at the level of labelled matchings."""

from collections import Counter
from itertools import product as cartesian_product, combinations, permutations
from random import Random

from verify_folded_comparison_returns import cyclic, cycles, inverse, product, reverse

WALK = (1, 0, 2, 1, 0, 3)


def circuit_visits(maps, walk=WALK):
    b = len(maps[0])
    backwards = tuple(map(inverse, maps))
    owner = {}
    nc = 0
    for root in range(b):
        if (0, root) in owner:
            continue
        site, phase = root, 0
        while (phase, site) not in owner:
            owner[phase, site] = nc
            colour = walk[phase]
            site = (backwards if phase % 2 else maps)[colour][site]
            phase = (phase + 1) % len(walk)
        assert (phase, site) == (0, root)
        nc += 1
    assert len(owner) == len(walk) * b
    return nc, owner


def patch_bits(phases, selected, walk=WALK):
    for bits in cartesian_product(range(2), repeat=4):
        if {r for r in phases if bits[walk[r - 1]] != bits[walk[r]]} == selected:
            return bits
    raise AssertionError("turn incidence did not permit these switches")


def make_patches(maps, walk=WALK):
    n, owner = circuit_visits(maps, walk)
    root = {0}
    patches = {}
    while len(root) < n:
        old_size = len(root)
        for site in range(len(maps[0])):
            for shore in range(2):
                phases = range(shore, len(walk), 2)
                old = [r for r in phases if owner[r, site] in root]
                if not old:
                    continue
                selected = {old[0]}
                for r in phases:
                    if owner[r, site] not in root:
                        root.add(owner[r, site])
                        selected.add(r)
                if len(selected) > 1:
                    assert (shore, site) not in patches
                    patches[shore, site] = patch_bits(phases, selected, walk)
        if len(root) == old_size:
            return None  # disconnected input
    return patches


def splice(maps, patches):
    n = len(maps[0])
    new = {pair: n + j for j, pair in enumerate(patches)}
    expanded = []
    for c, table in enumerate(maps):
        def external(shore, site):
            key = shore, site
            return new[key] if key in patches and patches[key][c] else site

        column = [None] * (n + len(new))
        for i, j in enumerate(table):
            column[external(0, i)] = external(1, j)
        for (shore, i), fresh in new.items():
            inner = i if patches[shore, i][c] else fresh
            if shore:
                column[fresh] = inner
            else:
                column[inner] = fresh
        assert sorted(column) == list(range(len(column)))
        expanded.append(tuple(column))
    return tuple(expanded)


def recover(maps, n, patches):
    # Collapse the marked centres and both of their same-shore neighbours.
    count = len(maps[0])
    black = list(range(count))
    white = list(range(count))
    internal_black = set()
    internal_white = set()
    backwards = tuple(map(inverse, maps))
    for j, (shore, _) in enumerate(patches):
        centre = n + j
        if shore:
            internal_black.add(centre)
            neighbours = {p[centre] for p in maps}
            for x in neighbours:
                white[x] = min(neighbours)
        else:
            internal_white.add(centre)
            neighbours = {p[centre] for p in backwards}
            for x in neighbours:
                black[x] = min(neighbours)
        assert len(neighbours) == 2
    original = []
    for p in maps:
        q = [None] * n
        for i, j in enumerate(p):
            if i not in internal_black and j not in internal_white:
                q[black[i]] = white[j]
        original.append(tuple(q))
    return tuple(original)


def coloured_words(maps, labels):
    words = Counter()
    for i, j in combinations(range(4), 2):
        back = inverse(maps[j])
        successor = product(back, maps[i])
        for orbit in cycles(successor):
            word = tuple(letter for site in orbit
                         for letter in (labels[i][site], -labels[j][successor[site]]))
            key = min(cyclic(word), cyclic(reverse(word)))
            if key:
                words[key] += 1
    return words


def check_edge_words(a, b, c, d, s, u):
    n = len(a)
    ident = tuple(range(n))
    zero = (0,) * n
    aa, bb, cc = [tuple((j+1) + n*i for j in ident) for i in range(3)]
    original = coloured_words((ident, a, b, c), (zero, aa, bb, cc))
    for orbit in cycles(a):
        word = tuple(aa[i] for i in orbit)
        original[min(cyclic(word), cyclic(reverse(word)))] += 1
    reversed_a = tuple(-aa[i] for i in inverse(a))
    reversed_c = tuple(-cc[i] for i in inverse(c))
    doubled = coloured_words((tuple(range(2*n)), d, s, u),
                             (zero*2, zero*2, aa+reversed_a, bb+reversed_c))
    assert original == doubled


def check(maps):
    old_count, _ = circuit_visits(maps)
    patches = make_patches(maps)
    if patches is None:
        return False
    new = splice(maps, patches)
    assert len(patches) <= old_count - 1 and circuit_visits(new)[0] == 1
    assert recover(new, len(maps[0]), patches) == maps
    root = inverse(new[0])
    a, b, c = (product(root, q) for q in new[1:])
    n = len(a)
    d = tuple(range(n, 2 * n)) + tuple(range(n))
    s = a + tuple(n + z for z in inverse(a))
    u = b + tuple(n + z for z in inverse(c))
    clock = product(d, product(u, s))
    assert len(cycles(clock)) == 1
    check_edge_words(a, b, c, d, s, u)
    return True


if __name__ == "__main__":
    tested = 0
    for n in range(1, 5):
        ident = tuple(range(n))
        for cols in cartesian_product(permutations(ident), repeat=3):
            tested += check((ident, *cols))
    rng = Random(20261218)
    for n in range(5, 65):
        for _ in range(4):
            tested += check(tuple(tuple(rng.sample(range(n), n)) for _ in range(4)))
    print(f"verified clock merger, patch inverse and doubled full clock on {tested} connected inputs")
