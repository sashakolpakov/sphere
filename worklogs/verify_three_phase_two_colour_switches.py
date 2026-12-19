"""Check the fixed-degree switch, its nonabelian words, and the ring inverse."""

from itertools import combinations

from verify_cyclic_periodic_anchor import tietze_trivial
from verify_three_phase_full_contour import cycles, inverse, product
from verify_three_phase_planar_interpolations import orbits, perm, schreier


CORE_WORDS = [[1], [2], [3], [1, -2], [2, -3], [3, -1]]


def ring(bits):
    count = len(bits)
    rows = [[], [], []]
    for i, bit in enumerate(bits):
        base = 3 * i
        for row, local in zip(
            rows[:2],
            ((0, 1, 2), (1, 2, 0)) if bit else ((0, 2, 1), (1, 0, 2)),
        ):
            row.extend(base + k for k in local)
        rows[2].extend((3 * ((i + 1) % count) + 1, base + 2, base))
    return tuple(map(tuple, rows))


def decode(rows):
    modules = orbits(rows[:2])
    owner = {x: i for i, module in enumerate(modules) for x in module}
    bits = [all(rows[0][x] == x for x in module) for module in modules]
    if len(modules) == 1:
        return bits
    successor = []
    for module in modules:
        (dest,) = [owner[rows[2][x]] for x in module if rows[2][x] not in module]
        successor.append(dest)
    (order,) = cycles(successor)
    return [bits[i] for i in order]


def check_core(rows):
    matchings = (*rows, perm(len(rows[0])))
    for triple in combinations(matchings, 3):
        face_count = sum(
            len(cycles(product(a, inverse(b)))) for a, b in combinations(triple, 2)
        )
        components = orbits([product(a, inverse(triple[0])) for a in triple[1:]])
        assert face_count - len(rows[0]) == 2 * len(components)
    assert len(cycles(product(*rows))) == 1
    tietze_trivial(*schreier(rows, CORE_WORDS))


def test_switch(bits, index):
    rows = ring(bits)
    m = len(rows[0])
    u, v = 3 * index + 1, 3 * index + 2
    matchings = (*rows, perm(m))

    def contact(a, b):
        return any(
            u in orbit and v in orbit
            for orbit in cycles(product(matchings[a], inverse(matchings[b])))
        )

    assert [contact(2, 0), contact(2, 1), contact(3, 0), contact(3, 1)] == [
        False, True, True, False
    ]
    assert contact(0, 1)

    p = tuple((i + m) % (3 * m) for i in range(3 * m))
    s = tuple(h * m + x for h, row in enumerate(rows) for x in row)
    q = perm(3 * m, (2 * m + u, 2 * m + v))
    k = product(inverse(p), s, p, inverse(s))
    assert any(2 * m + u in orbit and 2 * m + v in orbit for orbit in cycles(k))
    r0 = product(p, s)
    (contour,) = cycles(r0)
    ends = {2 * m + u, 2 * m + v, u, v}
    layers = [x // m for x in contour if x in ends]
    assert layers in ([0, 2, 0, 2], [2, 0, 2, 0])

    b = product(p, inverse(q))
    r1 = product(inverse(b), inverse(b), s)
    assert r1 == product(q, inverse(p), q, p, r0)
    assert len(cycles(r1)) == 1
    s1 = product(p, p, r1)
    bits1 = bits[:]
    bits1[index] = 1
    rows1 = ring(bits1)
    assert s1 == tuple(h * m + x for h, row in enumerate(rows1) for x in row)
    if len(bits) <= 3:
        # Test the actual temporary four-return system before re-extraction.
        tietze_trivial(*schreier([p, q, s], [[1], [2], [3], [2, -1, 3, 1, -3]]))
    return bits1


def check_distant_pairs(k, pairs, planar):
    # A_i = i, D_i = k+i, O = 2k.
    n = 2 * k + 1
    a = list(range(k))
    d = list(range(k, 2 * k))
    bud = 2 * k
    s0 = perm(n, a + [bud])
    s1 = perm(n, *zip(a, d))
    s2 = perm(n, [x for pair in zip(d, a) for x in pair] + [bud])
    match = perm(n, *pairs)
    rows = [product(match, s0), product(match, s1), s2]
    contour = product(*rows)
    assert len(cycles(contour)) == 1
    assert tuple(rows[1][rows[1][i]] for i in a) == match[:k]
    expected = product(match[:k], perm(k, a), match[:k])
    for i in a:
        j = contour[i]
        while j >= k:
            j = contour[j]
        assert j == expected[i]
    comparison = product(rows[1], inverse(rows[2]))
    assert (len(cycles(rows[1])) + len(cycles(comparison)) == n + 1) == planar
    if planar:
        check_core(rows)


def main():
    for count in (1, 2, 3, 5, 8):
        bits = [0] * count
        check_core(ring(bits))
        for i in list(range(0, count, 2)) + list(range(1, count, 2)):
            bits = test_switch(bits, i)
            rows = ring(bits)
            check_core(rows)
            reading = decode(rows)
            assert any(reading == bits[i:] + bits[:i] for i in range(count))
    for pairs, planar in [
        ([], True), ([(0, 7)], True), ([(0, 7), (1, 4), (2, 3), (5, 6)], True),
        ([(0, 5), (1, 6)], False), ([(0, 4), (1, 5), (2, 6), (3, 7)], False),
    ]:
        check_distant_pairs(8, pairs, planar)
    print("All local switches, full contours, nonabelian group tests and ring readings verified.")


if __name__ == "__main__":
    main()
