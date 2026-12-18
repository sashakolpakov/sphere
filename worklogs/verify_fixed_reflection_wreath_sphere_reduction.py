"""Verify the two fixed sheet reflections, clocks, padding inverse and signed monodromy."""

from itertools import permutations, product as cartesian_product
from math import lcm
from random import Random

from verify_prime_symmetric_path_padding import least_prime_above, pad, remove
from verify_two_colour_tree_fibre_clock import circuit_visits, make_patches, recover, splice
from verify_two_rail_involution_path import after, cycles, inverse, product
from verify_universal_involutive_comparison import first_betti_mod_two

WALK = (2, 0, 3, 1)


def prepare(original):
    patches = make_patches(original, WALK)
    if patches is None:
        return None
    expanded = splice(original, patches)
    assert recover(expanded, len(original[0]), patches) == original
    assert circuit_visits(expanded, WALK)[0] == 1
    return tuple(product(inverse(expanded[0]), row) for row in expanded)


def comparison(table):
    return product(inverse(table[3]), table[2])


def long_clock(table):
    ident, order, first, second = table
    return after(inverse(order), second, first)


def ensure_asymmetry(table, modulus):
    size = len(table[0])
    chosen = next(i for i, j in enumerate(table[1]) if i != j)
    for _ in range(4):
        table = splice(table, {(1, chosen): (0, 0, 1, 1)})
    assert len(cycles(long_clock(table))) == 1
    bad = [row[0] for row in cycles(comparison(table)) if not len(row) % 3]
    before = table
    for tail in bad:
        table = pad(table, 2, tail, 1)
    remainder = (modulus - 1) // 2 - len(table[0])
    assert remainder >= 0
    extra = int(remainder % 3 == 2)
    for tail, length in ((size, remainder - extra), (size + 1, extra)):
        if length:
            table = pad(table, 2, tail, length)
    assert remove(table, 2, set(range(size + 4, len(table[0])))) == before
    assert all(len(row) % 3 for row in cycles(comparison(table)))
    assert len(cycles(long_clock(table))) == 1
    assert table[2][size + 3] == table[3][size + 3] == chosen
    return table, size + 3, chosen


def check(original, homology=False):
    table = prepare(original)
    if table is None:
        return False
    h0 = len(table[0])
    p = least_prime_above(2 * (h0 + 4 + (h0 + 4) // 3) + 1)
    while p % 4 != 3:
        p = least_prime_above(p)
    padded, tail, destination = ensure_asymmetry(table, p)
    ident, order, first, second = padded
    h = len(ident)
    double_ident = tuple(range(2*h))
    d = tuple(range(h, 2*h)) + ident
    s = order + tuple(h + i for i in inverse(order))
    u = first + tuple(h + i for i in inverse(second))
    a0, b0, c0 = product(d, u), d, product(d, s)
    initial = (double_ident, a0, b0, c0)
    assert sorted(map(len, cycles(after(c0, inverse(a0), b0, a0)))) == [h, h]
    assert a0[tail] == h + destination and a0[h + destination] == tail
    ident, a, b, c = final = pad(initial, 1, tail, 1)
    assert len(ident) == p and remove(final, 1, {p-1}) == initial
    if homology:
        assert first_betti_mod_two(original) == first_betti_mod_two(final)
    t = after(c, inverse(a), b, a)
    names = list(cycles(t))
    assert len(names) == 1
    origin = names[0].index(p-1)
    named = names[0][origin:] + names[0][:origin]
    assert all(c[site] == named[-i % p] for i, site in enumerate(named))
    target = after(inverse(a), b, a)
    assert all(target[site] == named[(-i-1) % p] for i, site in enumerate(named))
    assert a[named[(p-1)//2]] == named[0]
    lengths = [len(row) for row in cycles(a)]
    assert lengths.count(3) == 1 and all(l == 3 or l % 2 == 0 and l % 3 != 0 for l in lengths)
    assert lcm(*(l for l in lengths if l != 3)) % 3
    # B and C both fix the origin and their old orbits are doubled L-cycles.
    assert b[p-1] == c[p-1] == p-1
    assert sum(destination in row and len(row) > 1 for row in cycles(order)) == 1
    assert order[tail] == tail
    return True


if __name__ == "__main__":
    count = 0
    for n in range(2, 4):
        ident = tuple(range(n))
        for order, first, second in cartesian_product(permutations(ident), repeat=3):
            if order != ident:
                count += check((ident, order, first, second), homology=True)
    rng = Random(27391)
    for n in range(4, 24):
        ident = tuple(range(n))
        for _ in range(3):
            rows = tuple(tuple(rng.sample(ident, n)) for _ in range(3))
            if rows[0] != ident:
                count += check((ident, *rows), homology=True)
    print(f"checked both fixed numerical reflections, all sheet insertions, Betti ranks and the prime certificates on {count} inputs")
