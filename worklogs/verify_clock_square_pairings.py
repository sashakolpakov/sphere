"""Compare the four positive cycle families with a 4h-tetrahedron table."""

from argparse import ArgumentParser
from itertools import permutations, product
from math import factorial, isqrt, lcm

from regina import engine as regina

from verify_ternary_square_triangle_test import compose, inverse, presentation


def cycles(permutation):
    seen = set()
    parts = []
    for i in range(len(permutation)):
        if i in seen:
            continue
        part = []
        while i not in seen:
            part.append(i)
            seen.add(i)
            i = permutation[i]
        parts.append(tuple(part))
    return tuple(parts)


def pages(h):
    step = tuple((i - 1) % h for i in range(h))
    return [p for p in permutations(range(h))
            if len(cycles(p)) + len(cycles(compose(inverse(p), step))) == h + 1]


def side_matchings(b, m):
    h = len(b)
    return tuple(range(h)), b, tuple((i - 1) % h for i in range(h)), m


def fan_types(sides):
    return [(0, j, j + 1, sides) for j in range(1, sides - 1)]


def polygon_table(sigma, matchings):
    sides = len(matchings)
    fans = fan_types(sides)
    tri = regina.Triangulation3()
    h = len(sigma)
    cells = tri.newTetrahedra(2 * len(fans) * h)

    def tetrahedron(shore, site, half):
        return cells[(shore * h + site) * len(fans) + half]

    def join(source, source_half, target, target_half, missing):
        src = fans[source_half]
        dst = fans[target_half]
        slot = src.index(missing)
        gluing = [dst.index(c) if j != slot else None for j, c in enumerate(src)]
        gluing[slot] = next(k for k in range(4) if k not in gluing)
        source.join(slot, target, regina.Perm4(*gluing))

    for shore, i, f in product(range(2), range(h), range(len(fans) - 1)):
        join(tetrahedron(shore, i, f), f, tetrahedron(shore, i, f + 1), f + 1, f + 1)
    for colour, matching in enumerate(matchings):
        endpoints = {colour, (colour + 1) % sides, sides}
        half = next(f for f, roles in enumerate(fans) if endpoints.issubset(roles))
        missing, = set(fans[half]) - endpoints
        for i, j in enumerate(matching):
            join(tetrahedron(0, i, half), half, tetrahedron(1, j, half), half, missing)
    for half, i in product(range(len(fans)), range(h)):
        join(tetrahedron(0, i, half), half, tetrahedron(1, sigma[i], half), half, sides)
    return tri


def square_table(sigma, b, m):
    return polygon_table(sigma, side_matchings(b, m))


def decode_polygon(tri, sides, first_triangle=0):
    """Propagate corner names from one tetrahedron using its known role assignment.

    This reader expects the root's local corner order as its one marking.
    """
    fans = fan_types(sides)
    types = {0: fans[first_triangle]}
    queue = [0]
    for i in queue:
        tet = tri.tetrahedron(i)
        src = types[i]
        for slot, missing in enumerate(src):
            j = tet.adjacentTetrahedron(slot).index()
            gluing = tet.adjacentGluing(slot)
            shared = set(src) - {missing}
            entering = missing
            for fan in fans:
                if shared.issubset(fan) and missing not in fan:
                    entering, = set(fan) - shared
            dst = [None] * 4
            for k, role in enumerate(src):
                dst[gluing[k]] = entering if k == slot else role
            dst = tuple(dst)
            if j in types:
                assert types[j] == dst
            else:
                types[j] = dst
                queue.append(j)

    def across(i, role):
        return tri.tetrahedron(i).adjacentTetrahedron(types[i].index(role)).index()

    def walk_fan(i, target):
        f = min(role for role in types[i] if 0 < role < sides) - 1
        for j in range(f, target):
            i = across(i, j + 1)
        for j in range(f, target, -1):
            i = across(i, j + 2)
        return i

    def neighbour(i, colour):
        shared = {colour, (colour + 1) % sides, sides}
        f = next(j for j, fan in enumerate(fans) if shared.issubset(fan))
        source = walk_fan(i, f)
        missing, = set(types[source]) - shared
        return walk_fan(across(source, missing), 0)

    left, right = [], []
    i = walk_fan(0, 0)
    while not left or i != left[0]:
        left.append(i)
        j = neighbour(i, 0)
        right.append(j)
        i = neighbour(j, 2)
    assert len(left) == tri.size() // (2 * len(fans))
    index = {j: k for k, j in enumerate(right)}
    sigma = tuple(index[across(i, sides)] for i in left)
    matchings = tuple(tuple(index[neighbour(i, c)] for i in left) for c in range(sides))
    return sigma, matchings


def decode(tri):
    sigma, matchings = decode_polygon(tri, 4)
    return sigma, matchings[1], matchings[3]


def rows_for(sigma, b, m):
    backward = inverse(sigma)
    return tuple(row for p in side_matchings(b, m) for row in cycles(compose(backward, p)))


def masks(rows):
    return tuple(sum(1 << i for i in row) for row in rows)


def peel(row_masks, h):
    remaining = (1 << h) - 1
    while remaining:
        before = remaining
        for mask in row_masks:
            live = remaining & mask
            if live and not (live & (live - 1)):
                remaining ^= live
        if before == remaining:
            return False
    return True


def exhaustive_tables(h):
    tested = spheres = 0
    choices = pages(h)
    for sigma, b, m in product(permutations(range(h)), choices, choices):
        tri = square_table(sigma, b, m)
        assert tri.size() == 4 * h and tri.isOrientable() and tri.isValid()
        assert decode(tri) == (sigma, b, m)
        rows = rows_for(sigma, b, m)
        group = presentation(h, [[(i, 1) for i in row] for row in rows])
        assert str(group.abelianisation()) == str(tri.homology())
        group.simplify()
        is_sphere = tri.isSphere()
        assert is_sphere == (group.countGenerators() == 0)
        if peel(masks(rows), h):
            assert is_sphere
        spheres += is_sphere
        tested += 1
    return tested, spheres


def witness_count(h):
    choices = pages(h)
    step = tuple((i - 1) % h for i in range(h))
    hits = 0
    for sigma in permutations(range(h)):
        back = inverse(sigma)
        base = masks(cycles(back) + cycles(compose(back, step)))
        extra = sorted((masks(cycles(compose(back, p))) for p in choices),
                       key=len, reverse=True)
        found = False
        for j, first in enumerate(extra):
            if len(base) + 2 * len(first) < h + 3:
                break
            for second in extra[j:]:
                if len(base) + len(first) + len(second) < h + 3:
                    break
                if peel(base + first + second, h):
                    found = True
                    break
            if found:
                break
        hits += found
    return hits


FIVE_SIGMA = (3, 2, 4, 0, 1)
FIVE_B = (2, 1, 0, 4, 3)
FIVE_M = (0, 3, 1, 2, 4)


def five_block_lift(sigma, b, m):
    back = inverse(sigma)
    h = len(sigma)
    partner = tuple(5 * (sigma[s] if i < 3 else back[s]) + FIVE_SIGMA[i]
                    for s in range(h) for i in range(5))

    def lift_page(base, fibre):
        return tuple(5 * (s if i else fibre[s]) + base[i]
                     for s in range(h) for i in range(5))

    return partner, lift_page(FIVE_B, b), lift_page(FIVE_M, m)


def canonical_cycle(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


def check_lift(sigma, b, m):
    partner, blue, magenta = five_block_lift(sigma, b, m)
    n = len(partner)
    back = inverse(sigma)
    step = tuple((i - 1) % n for i in range(n))
    for page in (blue, magenta):
        assert len(cycles(page)) + len(cycles(compose(inverse(page), step))) == n + 1

    for old, new in zip(side_matchings(b, m), side_matchings(blue, magenta)):
        expected = sorted(canonical_cycle(tuple(s + 1 for s in row))
                          for row in cycles(compose(back, old)))
        found = []
        bigons = 0
        for row in cycles(compose(inverse(partner), new)):
            assert len(row) != 1
            word = []
            for site in row:
                s, i = divmod(site, 5)
                letter = s + 1 if i < 3 else -(back[s] + 1)
                if word and word[-1] == -letter:
                    word.pop()
                else:
                    word.append(letter)
            while len(word) >= 2 and word[0] == -word[-1]:
                word = word[1:-1]
            if len(row) == 2:
                bigons += 1
                assert not word
            else:
                assert word and len(row) == 3 * len(word)
                found.append(canonical_cycle(tuple(word)))
        assert bigons == len(sigma) and sorted(found) == expected
    return partner, blue, magenta


def check_native_lift(sigma, b, m):
    lifted = check_lift(sigma, b, m)
    before = square_table(sigma, b, m)
    after = square_table(*lifted)
    assert decode(after) == lifted and after.size() == 20 * len(sigma)
    assert before.isSphere() == after.isSphere()
    assert str(before.homology()) == str(after.homology())


def rigid_padding(sigma, b, m):
    h = len(sigma)
    order = lcm(*(len(c) for c in cycles(m)))
    primes = []
    q = 4
    while sum(primes) <= h:
        q += 1
        if all(q % d for d in range(2, isqrt(q) + 1)):
            primes.append(q)
    p = next(v for v in primes if order % v)
    total = h + q + 2
    tail = tuple(range(h, total))
    padded = list(m + tail)
    for j in range(p):
        padded[h + j] = h + (j - 1) % p
    if (h - len(cycles(m))) % 2 == 0:
        padded[-2], padded[-1] = padded[-1], padded[-2]
    return sigma + tail, b + tail, tuple(padded)


def check_padding(sigma, b, m):
    padded = rigid_padding(sigma, b, m)
    h = len(sigma)
    larger = len(padded[0])
    for perm in padded[1:]:
        step = tuple((i - 1) % larger for i in range(larger))
        assert len(cycles(perm)) + len(cycles(compose(inverse(perm), step))) == larger + 1
    for old, new in zip(side_matchings(b, m), side_matchings(*padded[1:])):
        rows = cycles(compose(inverse(padded[0]), new))
        retained = [tuple(i for i in row if i < h) for row in rows]
        expected = cycles(compose(inverse(sigma), old))
        assert sorted(canonical_cycle(r) for r in retained if r) == sorted(
            canonical_cycle(r) for r in expected)
    return padded


def check_wreath(sigma, b, m):
    from sympy.combinatorics import Permutation, PermutationGroup

    padded = check_padding(sigma, b, m)
    p, b, m = check_lift(*padded)
    h = len(padded[0])
    clock = tuple((i - 1) % (5 * h) for i in range(5 * h))
    fixed = PermutationGroup([Permutation(g) for g in (m, clock)])
    assert fixed.order() == factorial(h) ** 5 * factorial(5) // 2
    group = PermutationGroup([Permutation(g) for g in (b, m, clock, p)])
    assert group.order() == factorial(h) ** 5 * factorial(5)
    for t in range(1, len(p)):
        assert any((m[i] + t) % len(p) != m[(i + t) % len(p)] for i in range(len(p)))
    print(f"Checked the full wreath image and rigid pages on {5 * h} sites", flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--census", type=int, default=6)
    parser.add_argument("--wreath", action="store_true", help="check group orders with SymPy")
    args = parser.parse_args()
    for h in range(1, 5):
        choices = pages(h)
        for case in product(permutations(range(h)), choices, choices):
            check_lift(*case)
            check_padding(*case)
    for case in [((0,), (0,), (0,)), ((1, 2, 0), (0, 1, 2), (0, 1, 2)),
                 (FIVE_SIGMA, FIVE_B, FIVE_M)]:
        check_native_lift(*case)
        if args.wreath:
            check_wreath(*case)
    print("Verified lifted words on 4,863 inputs and three native lifts", flush=True)
    for h in range(1, 4):
        print(f"h={h}: native tables and spheres {exhaustive_tables(h)}", flush=True)
    for h in range(1, args.census + 1):
        count = witness_count(h)
        if h <= 7:
            assert count == factorial(h)
        print(f"h={h}: {count} distinct partners with deletion certificates", flush=True)
