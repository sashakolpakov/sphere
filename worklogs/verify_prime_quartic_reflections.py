"""Verify the 3,4-cycle prime registration and its native signed returns.

python3 -B worklogs/verify_prime_quartic_reflections.py
PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_prime_quartic_reflections.py --flags --gap
"""

import argparse
from collections import Counter
from random import Random
import subprocess

from verify_fixed_reflection_wreath_sphere_reduction import WALK, comparison, long_clock
from verify_parity_wreath_sphere_reduction import block_pair, gap_permutation
from verify_prime_symmetric_path_padding import least_prime_above, pad, remove
from verify_two_colour_tree_fibre_clock import circuit_visits, make_patches, recover, splice
from verify_two_rail_involution_path import after, cycles, inverse, product, word_class
from verify_universal_involutive_comparison import first_betti_mod_two


def lengths(row):
    return Counter(map(len, cycles(row)))


def prime(n):
    p = least_prime_above(72 * n + 3)
    while p % 8 != 3:
        p = least_prime_above(p)
    return p


def omit(row, sites):
    result = []
    keep = [i for i in range(len(row)) if i not in sites]
    index = {i: j for j, i in enumerate(keep)}
    for i in keep:
        j = row[i]
        while j in sites:
            j = row[j]
        result.append(index[j])
    return tuple(result)


def signed_packets(a, b, c, t, n):
    p = len(a)
    f = after(inverse(a), c, a)
    y = [0] * p
    for i, j in enumerate(t):
        if i < j:
            y[i], y[j] = i + 1, -i - 1
    native = Counter()
    back = inverse(a)
    for orbit in cycles(product(c, b)):
        # The B-step at i traverses A backwards, T, then A forwards.
        word = [y[back[i]] for i in orbit if y[back[i]]]
        if word:
            native[word_class(word)] += 1
    fourth = Counter()
    for orbit in cycles(product(f, t)):
        word = [y[i] for i in orbit if y[i]]
        if word:
            fourth[word_class(word)] += 1
    assert native == fourth
    assert set(fourth.values()) == {2}
    names = [abs(letter) for word in fourth for letter in word]
    assert len(names) == len(set(names)) == (p - 1) // 2
    assert Counter(map(len, fourth)) == {1: (p - 1) // 2 - 12*n, 3: 4*n}


def compile_table(original, n):
    s = 12 * n
    assert lengths(original[1]) == {3: 4*n}
    assert lengths(comparison(original)) == {2: 6*n}
    selected = make_patches(original, WALK)
    if selected is None:
        return None
    split = (0, 0, 1, 1)
    marks = dict.fromkeys(selected, split)
    j = len(marks)
    assert j == circuit_visits(original, WALK)[0] - 1 and j % 2 == 1
    table = splice(original, marks)
    assert recover(table, s, marks) == original
    assert table[0] == tuple(range(s+j))
    assert lengths(table[1]) == {1: j, 3: 4*n}
    assert lengths(comparison(table)) == {1: j, 2: 6*n}
    p = prime(n)
    g = (p+1)//4 - 6*n - j
    assert g >= 2 and not g % 2
    i0 = next(i for i, target in enumerate(table[1]) if target != i)
    before_chain = table
    start = len(table[0])
    for _ in range(g):
        table = splice(table, {(1, i0): split})
    chain = set(range(start, start+g))
    x = start+g-1
    assert tuple(omit(row, chain) for row in table) == before_chain
    assert lengths(long_clock(table)) == {len(table[0]): 1}
    assert lengths(comparison(table)) == {1: j+g, 2: 6*n}
    before_pads = table
    for i, successor in enumerate(comparison(before_pads)):
        if i == successor and i != x:
            table = pad(table, 2, i, 1)
    h = len(table[0])
    assert remove(table, 2, set(range(len(before_pads[0]), h))) == before_pads
    ident, order, first, second = table
    assert h == (p-1)//2 and lengths(long_clock(table)) == {h: 1}
    assert lengths(comparison(table)) == {1: 1, 2: (h-1)//2}
    assert first[x] == second[x] == i0 and order[x] == x
    flip = tuple(range(h, 2*h)) + ident
    a0 = product(flip, block_pair(first, inverse(second)))
    c0 = product(flip, block_pair(order, inverse(order)))
    initial = (tuple(range(2*h)), a0, flip, c0)
    assert lengths(a0) == {2: 1, 4: (p-3)//4}
    assert lengths(after(c0, inverse(a0), flip, a0)) == {h: 2}
    ident, a, b, c = final = pad(initial, 1, x, 1)
    z = p-1
    assert remove(final, 1, {z}) == initial and a[x] == z and a[z] == h+i0
    assert lengths(a) == {3: 1, 4: (p-3)//4}
    assert b[z] == c[z] == z
    assert len({x, b[x], c[x]}) == 2
    y = a[z]
    assert len({y, b[y], c[y], b[c[y]], c[b[y]], b[c[b[y]]]}) == 6
    assert lengths(product(b, c)) == {1: p-24*n, 3: 8*n}
    t = after(inverse(a), b, a)
    clock = product(c, t)
    orbit = list(cycles(clock))
    assert len(orbit) == 1
    seq = orbit[0]
    o = seq.index(z)
    seq = seq[o:] + seq[:o]
    assert all(c[site] == seq[-i % p] and t[site] == seq[(-i-1) % p]
               for i, site in enumerate(seq))
    assert a[seq[(p-1)//2]] == seq[0]
    signed_packets(a, b, c, t, n)
    assert first_betti_mod_two(original) == first_betti_mod_two(final)
    return a, b, c


def shuffle_cycles(size, length, rng):
    sites = rng.sample(range(size), size)
    perm = list(range(size))
    for j in range(0, size, length):
        circle = sites[j:j+length]
        for i, target in zip(circle, circle[1:] + circle[:1]):
            perm[i] = target
    return tuple(perm)


def main(flags, gap):
    rng = Random(4141)
    samples, examples = [], []
    for n in range(1, 5):
        s = 12*n
        for _ in range(4):
            l, z = (shuffle_cycles(s, length, rng) for length in (3, 2))
            last = tuple(rng.sample(range(s), s))
            samples.append((n, (tuple(range(s)), l, product(last, z), last)))
    input_tris = []
    if flags:
        from verify_edge_orbit_sphere_registration import triangulation
        from verify_flag_origami_realization import flag_matchings, regina
        for tri in (regina.Example3.threeSphere(), regina.Example3.lens(5, 2),
                    regina.Example3.sphereBundle(), regina.Example3.threeTorus()):
            input_tris.append(tri)
            r1, r2, r3 = flag_matchings(tri)
            r0 = tuple(range(len(r1)))
            examples.append((tri.size(), (r0, product(inverse(r1), r2),
                                          inverse(r1), product(inverse(r1), r3))))
    results = [compile_table(table, n) for n, table in samples]
    native = [compile_table(table, n) for n, table in examples]
    assert all(native)
    for tri, (a, b, c) in zip(input_tris, native):
        output = triangulation((tuple(range(len(a))), a, b, c))
        assert output.isValid() and output.isClosed()
        output.simplifyToLocalMinimum()
        assert output.homology() == tri.homology()
        if tri.isSphere():
            assert output.isSphere()
    print(f"Verified the prime passport, inverse, seam and signed packets on "
          f"{sum(bool(result) for result in results)} permutation tables and "
          f"{len(native)} native flag tables.")
    if gap:
        a, b, c = next(table for table in native + results if table)
        p = len(a)
        flip = tuple(range(p, 2*p)) + tuple(range(p))
        perms = [flip, block_pair(a, inverse(a)), block_pair(b, inverse(c))]
        gens = ",".join(map(gap_permutation, perms))
        result = subprocess.run(["gap", "-q", "-b"],
                                input=f'Print(Size(Group([{gens}]))=Factorial({p})^2,"\\n");\nQUIT;\n',
                                capture_output=True, text=True, check=True)
        assert not result.stderr and result.stdout.strip() == "true", result
        print(f"GAP verified the exact wreath image order ({p}!)^2.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--flags", action="store_true", help="use four Regina flag inputs")
    parser.add_argument("--gap", action="store_true", help="check one exact monodromy order")
    args = parser.parse_args()
    main(args.flags, args.gap)
