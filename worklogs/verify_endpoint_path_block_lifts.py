"""Count imprimitive path registrations and check their native tetrahedral tables."""
from argparse import ArgumentParser
from collections import Counter
from functools import cache
from itertools import permutations, product
from math import comb

from regina import engine as regina

from verify_tree_incidence_transports import compose, cycles, inverse
from verify_triangular_partition_sphere_transfer import sphere_table


def shift(b):
    return tuple(range(1, b)) + (0,)


def orbit_count(*perms):
    seen = set()
    count = 0
    for x in range(len(perms[0])):
        if x in seen:
            continue
        todo = [x]
        seen.add(x)
        count += 1
        for u in todo:
            for perm in perms:
                v = perm[u]
                if v not in seen:
                    todo.append(v)
                    seen.add(v)
    return count


@cache
def noncrossing(a):
    b = len(a)
    return cycles(a) + cycles(compose(inverse(shift(b)), a)) == b + 1


def refines(d, e):
    return cycles(d) + cycles(compose(e, inverse(d))) == len(d) + cycles(e)


@cache
def planar(a, b):
    return cycles(a) + cycles(b) + cycles(compose(a, b)) == len(a) + 2 * orbit_count(a, b)


def block_table(levels):
    b = len(levels[0])
    r, v, t = [], [], []
    for j, perm in enumerate(levels):
        red = j + 1 if j % 2 == 0 else j - 1
        blue = j + 1 if j % 2 == 1 else j - 1
        if red >= len(levels):
            red = j
        if blue < 0 or blue >= len(levels):
            blue = j
        for i in range(b):
            r.append(red * b + i)
            v.append(blue * b + ((i + 1) % b if j == 0 else i))
            t.append(j * b + perm[i])
    # The helper's identity matching has colour 3; exchange colour names 2,3.
    return sphere_table((r, compose(t, v), t))


def canonical_rotation(perms):
    b = len(perms[0])
    for a in range(1, b):
        rotation = tuple(tuple((perm[(i - a) % b] + a) % b for i in range(b)) for perm in perms)
        if rotation < perms:
            return False
    return True


def two_three_count(b, length):
    perms = list(permutations(range(b)))
    identity = tuple(range(b))
    good = named = 0
    native = b <= (4 if length == 2 else 3)
    for x, y in product(perms, repeat=2):
        p = inverse(x)
        d = compose(p, inverse(y))
        first_two = noncrossing(p) and noncrossing(d)
        if not first_two and not native:
            continue
        for z in perms if length == 3 else [identity]:
            levels = (x, y, z) if length == 3 else (x, y)
            e = compose(compose(p, inverse(z)), inverse(y))
            passes = first_two and noncrossing(e) and refines(d, e)
            if native:
                assert block_table(levels).isSphere() == passes, levels
            if passes:
                good += 1
                named += canonical_rotation(levels)
    cat = comb(2 * b, b) // (b + 1)
    fuss = comb(3 * b, b) // (2 * b + 1)
    assert good == cat * (cat if length == 2 else fuss)
    return good, named


def check_fourth_seam(b):
    all_perms = list(permutations(range(b)))
    x = inverse(shift(b))
    checked = 0
    for y in filter(noncrossing, all_perms):
        for z in all_perms:
            w = compose(inverse(y), inverse(z))
            tri = block_table((x, y, z, w))
            components = orbit_count(y, z)
            vertex_links_ok = planar(y, z)
            assert tri.isClosed() == vertex_links_ok
            assert tri.isSphere() == (vertex_links_ok and components == cycles(y))
            expected_rank = b - cycles(z) - cycles(compose(z, y)) + components
            homology = tri.homology()
            assert homology.rank() == expected_rank and homology.countInvariantFactors() == 0
            checked += 1
    return checked


def residual_verdict(*perms):
    group = regina.GroupPresentation(len(perms[0]))
    for perm in perms:
        seen = set()
        for i in range(len(perm)):
            if i in seen:
                continue
            word = regina.GroupExpression()
            while i not in seen:
                seen.add(i)
                word.addTermLast(i, 1)
                i = perm[i]
            group.addRelation(word)
    group.simplify()
    if group.countGenerators() == 0:
        return True
    if not group.abelianisation().isTrivial():
        return False
    return None


def four_level_census(b, recognize_all=False):
    perms = list(permutations(range(b)))
    nc = list(filter(noncrossing, perms))
    counts = Counter()
    for p, d, e in product(nc, repeat=3):
        if not refines(d, e):
            continue
        x, y = inverse(p), compose(inverse(d), p)
        k = compose(compose(x, compose(d, inverse(e))), p)
        a = compose(x, shift(b))
        f = compose(compose(y, k), a)
        for z in perms:
            w = compose(k, inverse(z))
            if not planar(y, z) or not planar(z, w):
                continue
            j, h = compose(y, z), compose(inverse(z), k)
            if cycles(a) + cycles(j) + cycles(w) + cycles(f) != 2 * b + 2 * orbit_count(a, j, h):
                continue
            passes = residual_verdict(z, inverse(w), compose(z, y))
            if passes is None or recognize_all or b <= 3:
                tri = block_table((x, y, z, w))
                assert tri.isClosed() and tri.isValid()
                native = tri.isSphere()
                assert passes is None or passes == native
                passes = native
            counts['manifolds'] += 1
            if passes:
                counts['spheres'] += 1
                counts['named spheres'] += canonical_rotation((x, y, z, w))
    return counts


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--four-levels', action='store_true', help='recognize the full fourth-level stocks through b=4')
    parser.add_argument('--native-four', action='store_true', help='also run native recognition on every closed fourth-level table')
    args = parser.parse_args()
    for degree in range(1, 6):
        print(degree, two_three_count(degree, 2), two_three_count(degree, 3), flush=True)
    print('Native fourth-seam cases:', sum(check_fourth_seam(b) for b in range(1, 5)), flush=True)
    if args.four_levels or args.native_four:
        for degree in range(2, 5):
            print(degree, four_level_census(degree, args.native_four), flush=True)
