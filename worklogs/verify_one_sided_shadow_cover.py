"""Check the one-block nonorientable shadow and its covered seam quotient.

Run: python3 -B worklogs/verify_one_sided_shadow_cover.py

Standard library only. This checks literal edge-germ walks, permutation
actions, and rational cellular-chain ranks. It is not a sphere-recognition
or Dehn-filling census.
"""

from __future__ import annotations

from collections import Counter
from itertools import combinations, permutations, product
from math import comb, gcd
from random import Random

FACE_MAPS = ((1, 0, 2, 3), (1, 0, 2, 3), (1, 0, 3, 2), (1, 0, 3, 2))
FACE_MATES = (1, 0, 3, 2)
FACE_WORDS = (1, -1, 2, -2)


def inverse(p):
    out = [0] * len(p)
    for i, x in enumerate(p):
        out[x] = i
    return tuple(out)


def cycles(p):
    seen = set()
    result = []
    for x in range(len(p)):
        if x in seen:
            continue
        orbit = []
        while x not in seen:
            seen.add(x)
            orbit.append(x)
            x = p[x]
        assert x == orbit[0]
        result.append(tuple(orbit))
    return result


def orbit_partition(*actions):
    size = len(actions[0])
    parent = list(range(size))

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for p in actions:
        for x, y in enumerate(p):
            x, y = root(x), root(y)
            if x != y:
                parent[y] = x
    return tuple(root(x) for x in range(size))


def rational_rank(rows):
    """Fraction-free row elimination with primitive integer row reduction."""
    if not rows:
        return 0
    matrix = [list(row) for row in rows]
    height = 0
    for column in range(len(matrix[0])):
        pivot = next(
            (i for i in range(height, len(matrix)) if matrix[i][column]),
            None,
        )
        if pivot is None:
            continue
        matrix[height], matrix[pivot] = matrix[pivot], matrix[height]
        for i in range(height + 1, len(matrix)):
            value = matrix[i][column]
            if not value:
                continue
            coefficient = matrix[height][column]
            matrix[i] = [
                coefficient * x - value * y for x, y in zip(matrix[i], matrix[height])
            ]
            divisor = 0
            for x in matrix[i]:
                divisor = gcd(divisor, abs(x))
            if divisor:
                matrix[i] = [x // divisor for x in matrix[i]]
        height += 1
        if height == len(matrix):
            break
    return height


def edge_walk(a, b, sheet, edge, exit_face):
    """Walk the actual tetrahedral edge germs, including endpoint reversal."""
    ai, bi = inverse(a), inverse(b)
    actions = (a, ai, b, bi)
    initial = (sheet, tuple(sorted(edge)), exit_face)
    endpoints = tuple(edge)
    current = initial
    germs = []
    word = []
    while True:
        sheet, edge, face = current
        germs.append((sheet, edge))
        word.append(FACE_WORDS[face])
        image = FACE_MAPS[face]
        endpoints = tuple(image[x] for x in endpoints)
        sheet = actions[face][sheet]
        edge = tuple(sorted(image[x] for x in edge))
        incoming = FACE_MATES[face]
        next_face = next(x for x in range(4) if x not in edge and x != incoming)
        current = (sheet, edge, next_face)
        if current == initial:
            break
        assert len(germs) <= 6 * len(a)
    assert endpoints in (tuple(initial[1]), tuple(reversed(initial[1])))
    return tuple(germs), tuple(word), endpoints != tuple(initial[1])


def check_seed():
    identity = (0,)
    seams = []
    expected = (
        ((2, 3), 0, ((2, 3),), (1,), False),
        ((0, 1), 2, ((0, 1),), (2,), True),
        ((1, 2), 0, ((1, 2), (0, 2), (1, 3), (0, 3)), (1, -2, 1, 2), False),
    )
    for edge, face, germs_expected, word_expected, reversed_expected in expected:
        germs, word, reversed_edge = edge_walk(identity, identity, 0, edge, face)
        assert tuple(germ for _sheet, germ in germs) == germs_expected
        assert word == word_expected
        assert reversed_edge == reversed_expected
        seams.extend(germs)
    assert len(set(seams)) == 6
    assert {edge for _sheet, edge in seams} == set(combinations(range(4), 2))
    parity = [
        sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2
        for p in FACE_MAPS
    ]
    assert [1 - parity[0], 1 - parity[2]] == [0, 1]


def check(a, b):
    size = len(a)
    assert len(set(orbit_partition(a, b))) == 1
    bi = inverse(b)
    c = tuple(b[a[bi[i]]] for i in range(size))
    w = tuple(c[a[i]] for i in range(size))
    ac, bc, cc, wc = map(cycles, (a, b, c, w))

    # Actual lifted seam walks must have these cycle lengths and twists.
    native = Counter()
    seen = set()
    for sheet in range(size):
        for edge in combinations(range(4), 2):
            if (sheet, edge) in seen:
                continue
            face = next(x for x in range(4) if x not in edge)
            germs, _word, reversed_edge = edge_walk(a, b, sheet, edge, face)
            assert not (set(germs) & seen)
            seen.update(germs)
            family = "a" if edge == (2, 3) else "b" if edge == (0, 1) else "w"
            native[family, len(germs), reversed_edge] += 1
    expected = Counter(("a", len(orbit), False) for orbit in ac)
    expected.update(("b", len(orbit), bool(len(orbit) % 2)) for orbit in bc)
    expected.update(("w", 4 * len(orbit), False) for orbit in wc)
    assert native == expected and len(seen) == 6 * size

    # Direct C_2 -> C_1 -> C_0 chain calculation on the covered rose.
    d1 = [[0] * (2 * size) for _ in range(size)]
    for family, action in enumerate((a, b)):
        for i, target in enumerate(action):
            column = family * size + i
            d1[i][column] -= 1
            d1[target][column] += 1
    relations = []
    for orbit in ac:
        row = [0] * (2 * size)
        for i in orbit:
            row[i] += 1
        relations.append(row)
    for orbit in wc:
        row = [0] * (2 * size)
        for i in orbit:
            row[i] += 1
            j = bi[a[i]]
            row[size + j] -= 1
            row[j] += 1
            row[size + a[j]] += 1
        relations.append(row)
    for row in relations:
        assert all(sum(x * y for x, y in zip(boundary, row)) == 0 for boundary in d1)
    assert rational_rank(d1) == size - 1
    direct_betti = size + 1 - rational_rank(relations)

    # Components of the cut annulus are the <A,C> sheet orbits.
    components = orbit_partition(a, c)
    names = set(components)
    genus = 0
    for name in names:
        vertices = sum(x == name for x in components)
        boundaries = sum(components[orbit[0]] == name for orbit in ac + cc + wc)
        twice_genus = 2 + vertices - boundaries
        assert twice_genus >= 0 and twice_genus % 2 == 0
        genus += twice_genus // 2

    # Each a seam has one incoming and one outgoing side in the dual graph.
    incoming = Counter()
    outgoing = Counter()
    dual_actions = []
    for orbit in ac:
        source = components[orbit[0]]
        target = components[b[orbit[0]]]
        assert all(
            components[i] == source and components[b[i]] == target for i in orbit
        )
        outgoing[source] += 1
        incoming[target] += 1
        dual_actions.append((source, target))
    assert all(incoming[name] >= 1 and outgoing[name] >= 1 for name in names)
    reached = {next(iter(names))}
    while True:
        old = len(reached)
        for source, target in dual_actions:
            if source in reached or target in reached:
                reached.update((source, target))
        if len(reached) == old:
            break
    assert reached == names
    beta = len(ac) - len(names) + 1
    assert beta >= 1
    assert (size - len(wc)) % 2 == 0
    predicted = 1 + genus + (size - len(wc)) // 2
    assert predicted == 2 * genus + beta == direct_betti

    if size % 2 and len(bc) == 1:
        assert (direct_betti == 1) == (a == tuple(range(size)))
    return direct_betti, genus


def fixtures():
    result = set()
    for size in range(1, 5):
        ps = list(permutations(range(size)))
        for a in ps:
            for b in ps:
                if len(set(orbit_partition(a, b))) == 1:
                    result.add((a, b))
    for size in (5,):
        b = tuple(range(1, size)) + (0,)
        result.update((a, b) for a in permutations(range(size)))
    random = Random(731049)
    for size in (5, 6, 7, 8, 9, 11):
        identity = tuple(range(size))
        full = tuple(range(1, size)) + (0,)
        result.add((identity, full))
        result.add((full, full))
        for _ in range(24):
            a = list(range(size))
            b = list(range(size))
            random.shuffle(a)
            random.shuffle(b)
            a, b = tuple(a), tuple(b)
            if len(set(orbit_partition(a, b))) == 1:
                result.add((a, b))
            if size % 2:
                result.add((a, full))
    return sorted(result, key=lambda pair: (len(pair[0]), pair))


def check_section_roundings():
    """Count the distance-one fillings in different product-section frames."""
    tested = 0
    for one_sided in range(2, 13, 2):
        half = one_sided // 2
        for fibre_sign in (-1, 1):
            # t_i sum to zero, and the last two cusps are two-sided.
            offsets = [5] * half + [-5] * half + [14, -14]
            for shift in (0, 3):
                # Reframe a section by two opposite integral boundary twists.
                t = offsets.copy()
                t[0] += 2 * shift
                t[-1] -= 2 * shift
                candidates = []
                for offset in t:
                    # Each x represents the slope s_i + x*f. The transverse
                    # eigen-line is (2,-fibre_sign*offset), made primitive.
                    divisor = gcd(2, abs(offset))
                    numerator = -fibre_sign * offset
                    if divisor == 2:
                        candidates.append([numerator // 2])
                    else:
                        candidates.append(
                            [x for x in range(-20, 21) if abs(numerator - 2 * x) == 1]
                        )
                totals = Counter(sum(xs) for xs in product(*candidates))
                assert sum(totals.values()) == 2**one_sided
                assert totals[1] == totals[-1] == comb(one_sided, half + 1)
                tested += sum(totals.values())
    return tested


def main():
    check_seed()
    by_degree = Counter()
    odd_full = 0
    for a, b in fixtures():
        check(a, b)
        by_degree[len(a)] += 1
        odd_full += bool(len(a) % 2 and len(cycles(b)) == 1)
    print("PASS one-tetrahedron seams: a, b, a b^-1 a b; twists 0,1,0")
    print(
        f"PASS exact chain/genus formula on {sum(by_degree.values())} transitive actions"
    )
    print(f"Degrees and cases: {dict(sorted(by_degree.items()))}")
    print(f"PASS odd full-B identity criterion on {odd_full} actions")
    print(f"PASS {check_section_roundings()} planar-product rounding assignments")


if __name__ == "__main__":
    main()
