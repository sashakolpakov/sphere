"""Exhaust the boundary formula at small degree and one full symmetric library."""
from functools import cache
from itertools import permutations, product
from math import comb, factorial

from regina import engine as regina

from verify_clock_cycle_substitution import cycles, inverse
from verify_cut_ranks_of_sphere_restrictions import native_sphere, orbit_labels, restrict
from verify_flag_origami_realization import flag_matchings
from verify_one_variable_cycle_sphere_library import rooted_code
from verify_three_partition_sphere_fibres import joined_library, planar_pair


def boundary(row, opened, sites):
    back = inverse(row)
    mixed = tuple(back[j] for j in opened)
    return tuple(inverse(restrict((mixed,), sites)[0]))


def freeze(rows, sites):
    a, b, c = rows
    opened = list(b)
    for i in sites:
        opened[i] = i
    return a, tuple(opened), c


def ordered_rows(exterior, word):
    a, opened, c = exterior
    b = list(opened)
    for t, i in enumerate(word):
        b[i] = word[(t + 1) % len(word)]
    return a, tuple(b), c


def commute(row, perm):
    return all(row[perm[i]] == perm[row[i]] for i in range(len(row)))


@cache
def numerical_counts(alpha, gamma):
    h = len(alpha)
    numerical = tuple(range(1, h)) + (0,)
    centralizer = 0
    successful = set()
    for rename in permutations(range(h)):
        centralizer += commute(alpha, rename) and commute(gamma, rename)
        back = inverse(rename)
        pair = tuple(tuple(rename[row[i]] for i in back) for row in (alpha, gamma))
        if all(planar_pair(row, numerical) for row in pair):
            successful.add(pair)
    return centralizer, len(successful)


def small(n):
    stock = set()
    for rows in product(permutations(range(n)), repeat=3):
        if not native_sphere(rows):
            continue
        for part in cycles(rows[1]):
            sites = tuple(sorted(part))
            stock.add((freeze(rows, sites), sites))
    choices = 0
    for exterior, sites in stock:
        a, opened, c = exterior
        alpha, gamma = (boundary(row, opened, sites) for row in (a, c))
        outside = orbit_labels(exterior)
        inside = orbit_labels((alpha, gamma))
        assert len({(outside[i], inside[j]) for j, i in enumerate(sites)}) == len(set(outside)) == len(set(inside))
        count = 0
        for tail in permutations(range(1, len(sites))):
            order = (0, *tail)
            numerical = ordered_rows(((), tuple(range(len(sites))), ()), order)[1]
            new = ordered_rows(exterior, tuple(sites[i] for i in order))
            permitted = all(planar_pair(row, numerical) for row in (alpha, gamma))
            assert native_sphere(new) == permitted
            count += permitted
            choices += 1
        centralizer, images = numerical_counts(alpha, gamma)
        assert count * len(sites) == centralizer * images
    print("degree, witnessed data, tested cycle orders:", n, len(stock), choices, flush=True)


def library_example():
    library = [flag_matchings(regina.Triangulation3.fromIsoSig(sig)) for sig in ("bkaagj", "bkaagb")]
    base = joined_library(library)
    long_cycle, = [part for part in cycles(base[1]) if len(part) > 2]
    sites = tuple(sorted(long_cycle))
    frozen = freeze(base, sites)
    boundaries = [boundary(row, frozen[1], sites) for row in (base[0], base[2])]
    assert boundaries[0] == boundaries[1]
    h = len(sites)
    anchor, = [part for part in cycles(base[0]) if len(part) == 2]
    marker, = [i for i in anchor if i in sites]
    classes = set()
    named = 0
    for tail in permutations(sites[1:]):
        rows = ordered_rows(frozen, (sites[0], *tail))
        good = planar_pair(rows[0], rows[1]) and planar_pair(rows[2], rows[1])
        if good:
            named += 1
            classes.add(rooted_code(rows, marker))
    auto = []
    for donor in library:
        pair = (0, donor[1][0])
        exterior = freeze(donor, pair)
        auto.append(sum(rooted_code(exterior, i) == rooted_code(exterior, 0) for i in pair))
    d = len(library)
    q = h - 2*d
    catalan = comb(2*d, d) // (d + 1)
    assert len(classes) * h * auto[0] * auto[1] == q * comb(h, 2*d) * catalan * factorial(d) * 2**d
    print("prime, named sphere orders, inequivalent sphere orders, donor automorphisms:",
          len(base[0]), named, len(classes), auto, flush=True)


if __name__ == "__main__":
    for degree in range(1, 5):
        small(degree)
    library_example()
