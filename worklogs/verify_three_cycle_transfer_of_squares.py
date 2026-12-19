"""Check the three-cycle square transfer directly from its permutation return words."""

import argparse
from fractions import Fraction
from itertools import permutations
from random import Random

from verify_adjacent_cubic_clock_cuts import cycles, inverse, mul
from verify_four_meridians_on_product_trees import determinant
from verify_residual_comparison_rank import rank

PORTS = (10, 5, 8, 7)
V0 = (4, 3, 10, 1, 0, 11, 6, 9, 8, 7, 2, 5)


def repeat(block, q):
    return tuple(j * len(block) + i for j in range(q) for i in block)


def local_rotations():
    u, w, nu = [], [], []
    for i in range(3):
        prev, nxt = (i - 1) % 3, (i + 1) % 3
        u.extend((4 * i + 1, 4 * prev + 2, 4 * i + 3, 4 * nxt))
        w.extend((4 * i + 3, 4 * nxt, 4 * i + 1, 4 * prev + 2))
        nu.extend((4 * nxt, 4 * prev + 1, 4 * nxt + 2, 4 * prev + 3))
    return tuple(u), tuple(w), tuple(nu)


def components(f, g, cuts=()):
    graph = [set() for _ in f]
    for i in range(len(f)):
        for j in (g[i],) if f[i] in cuts else (g[i], f[i]):
            graph[i].add(j)
            graph[j].add(i)
    parts = []
    unseen = set(range(len(f)))
    while unseen:
        todo = [unseen.pop()]
        part = set(todo)
        while todo:
            new = graph[todo.pop()] & unseen
            unseen.difference_update(new)
            part.update(new)
            todo.extend(new)
        parts.append(part)
    return parts


def native_labels(site_names):
    """Compute all four factors in equation (1) of the original return test."""
    words = []
    for base in range(0, len(site_names), 12):
        for i in range(3):
            prev, nxt = (i - 1) % 3, (i + 1) % 3
            a, b, little_a, little_b = site_names[base + 4 * i:base + 4 * i + 4]
            prev_a = site_names[base + 4 * prev + 2]
            next_b, next_a, next_little_b = site_names[base + 4 * nxt + 1:base + 4 * nxt + 4]
            words.extend(([-next_a, little_b, -prev_a, a], [-a, b],
                          [-next_b, little_a], [-next_little_b, prev_a]))
    return words


def check_packet():
    u, w, nu = local_rotations()
    for f, g, expected in (
        (V0, u, {0, 1}), (V0, w, {0, 3}),
        (mul(V0, u), mul(inverse(u), nu), {0, 1}),
        (mul(V0, nu), mul(inverse(nu), w), {0, 3}),
    ):
        parts = components(f, g, PORTS)
        assert len(parts) == 2
        for part in parts:
            ports = {i for i, site in enumerate(PORTS) if site in part}
            assert ports == (expected if 0 in ports else set(range(4)) - expected)
            assert {f[i] for i in part} & set(PORTS) == {PORTS[i] for i in ports}

    # Free letters a,b,c,z are independent. Capitalization denotes inversion.
    # Set d=a b^-1 c z^2, u=a and h=v=c z as the three internal equations require.
    native_names = "udvbcha"
    values = ("a", "aBczz", "cz", "b", "c", "cz", "a")
    native_words = ("AdVcVbAu", "DaUd", "BvDa", "BvCb", "Hv", "ChHv", "VhVc")
    names = [0] * 12
    for k, cyc in enumerate(cycles(mul(V0, nu))):
        for i in cyc:
            names[i] = k + 1
    factors = native_labels(names)
    port_words = ("B c Z C b", "B c z C b", "Z", "z")

    def reduce_word(letters):
        out = []
        for letter in letters:
            if out and out[-1] == letter.swapcase():
                out.pop()
            else:
                out.append(letter)
        return "".join(out)

    for cyc, native in zip(cycles(V0), native_words, strict=True):
        port = next((p for p in PORTS if p in cyc), None)
        expected = ""
        if port is not None:
            start = cyc.index(port)
            cyc = cyc[start:] + cyc[:start]
            expected = port_words[PORTS.index(port)].replace(" ", "")
        word = []
        raw = []
        for site in reversed(cyc):
            for index in factors[site]:
                name = native_names[abs(index) - 1]
                raw.append(name if index > 0 else name.upper())
                val = values[abs(index) - 1]
                word.extend(val if index > 0 else val[::-1].swapcase())
        assert "".join(raw) == native
        assert reduce_word(word) == reduce_word(expected)


def check_lift(sigma):
    q = len(sigma) // 4
    ports = [12 * s + i for s in range(q) for i in PORTS]
    external = list(range(12 * q))
    for i, j in enumerate(sigma):
        external[ports[i]] = ports[j]
    v = mul(external, repeat(V0, q))
    u, w, nu = (repeat(block, q) for block in local_rotations())
    red, blue = repeat((1, 0, 3, 2), q), repeat((3, 2, 1, 0), q)
    vertex_cycles = cycles(sigma)
    assert len(cycles(v)) == len(cycles(mul(v, nu))) == 3 * q + len(vertex_cycles)
    for rot, other, first, second in (
        (red, u, mul(v, u), mul(inverse(u), nu)),
        (blue, w, mul(v, nu), mul(inverse(nu), w)),
    ):
        assert len(cycles(mul(v, other))) == 4 * q + len(cycles(mul(sigma, rot)))
        count = len(components(sigma, rot))
        assert len(components(v, other)) == len(components(first, second)) == count

    # Build the native integer matrix before any substitutions. Pin the cycle
    # of port 0 as a generator and drop its exterior row after abelianization.
    names = [0] * len(v)
    for k, cyc in enumerate(cycles(mul(v, nu)), start=1):
        for i in cyc:
            names[i] = k
    factors = native_labels(names)
    native = []
    for cyc in cycles(v):
        if ports[0] in cyc:
            continue
        row = [0] * max(names)
        for site in reversed(cyc):
            for letter in factors[site]:
                row[abs(letter) - 1] += 1 if letter > 0 else -1
        row.pop(names[ports[0]] - 1)
        native.append(row)

    vertex = {i: k for k, cyc in enumerate(vertex_cycles) for i in cyc}
    matrix = []
    p = len(vertex_cycles) - 1
    for start in range(0, 4 * q, 4):
        row = [0] * (p + 1)
        for j, sign in enumerate((-1, 1, -1, 1)):
            row[vertex[start + j]] += sign
        matrix.append(row[1:])
    gram = [[sum(row[i] * row[j] for row in matrix) for j in range(p)] for i in range(p)]
    assert abs(determinant(native)) == Fraction(2) ** (q - p) * determinant(gram)
    assert len(native) - rank(native, 2) == p + q - 2 * rank(matrix, 2)


def check_expanded_fixtures():
    from verify_four_cycle_rotations import check

    for sigma, expected in (((1, 2, 0, 3), True), ((2, 3, 0, 1), False)):
        external = list(range(12))
        for i, j in enumerate(sigma):
            external[PORTS[i]] = PORTS[j]
        # The expanded verifier groups by role. Our packet groups by index.
        order = [3 * (k % 4) + k // 4 for k in range(12)]
        lifted = mul(order, mul(mul(external, V0), inverse(order)))
        assert check((1, 2, 0), lifted) == expected


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--expanded", action="store_true", help="also run the Regina-backed verifier")
    args = parser.parse_args()
    check_packet()
    for sigma in permutations(range(4)):
        check_lift(sigma)
    rng = Random(731)
    for q in (2, 3, 5):
        for _ in range(12):
            check_lift(rng.sample(range(4 * q), 4 * q))
    print("Verified the packet words, four chart registrations and 60 native matrices.")
    if args.expanded:
        check_expanded_fixtures()
        print("Verified one passing and one failing fixture in the expanded mother table.")
