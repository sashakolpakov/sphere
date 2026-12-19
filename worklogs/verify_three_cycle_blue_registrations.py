"""Verify the sheet returns and the native words of the single-wrap square reduction."""

from argparse import ArgumentParser
from itertools import permutations, product
from random import Random

from verify_adjacent_cubic_clock_cuts import cycles, inverse, mul
from verify_three_cycle_transfer_of_squares import PORTS, V0, components, repeat


def length(p):
    return len(p) - len(cycles(p))


def lift_table(sigma, triples, seam, wrap):
    """Construct the lift in raw role-major coordinates for the original verifier."""
    q, k = len(triples), len(wrap)
    m = 3 * q * k
    tau = [0] * m
    normalized = [0] * (4 * m)
    for square, triple in enumerate(triples):
        for i, reg in enumerate(triple):
            index = 3 * square + i
            for s in range(k):
                tau[k * index + s] = k * (3 * square + (i + 1) % 3) + reg[s]
                for j in range(4):
                    # New C,D come from a,b on the preceding index.
                    normalized[(j * 3 * q + index) * k + s] = (
                        (4 * index + j) * k + (reg[s] if j >= 2 else s)
                    )
    ports = [12 * a + p for a in range(q) for p in PORTS]
    external = list(range(12 * q * k))
    for i, dest in enumerate(sigma):
        for s in range(k):
            external[ports[i] * k + s] = ports[dest] * k + (wrap[s] if dest == seam else s)
    v0 = tuple(dst * k + s for dst in repeat(V0, q) for s in range(k))
    v = mul(inverse(normalized), mul(mul(external, v0), normalized))
    pred = inverse(tau)
    w = tuple(
        role * m + target
        for targets, role in ((range(m), 3), (tau, 0), (range(m), 1), (pred, 2))
        for target in targets
    )
    nu = tuple(j * m + dest for j in range(4) for dest in (tau if j % 2 == 0 else pred))
    return tuple(tau), v, w, nu, tuple(normalized)


def exterior_returns(sigma, blue, seam, wrap, increments, blue_faces):
    """Sheet permutations with the seam multiplying on arrival at its named port."""
    perm = mul(sigma, blue) if blue_faces else sigma
    totals = []
    for cyc in cycles(perm):
        value = tuple(range(len(wrap)))
        for j in cyc:
            value = mul(increments[j], value)
            if perm[j] == seam:
                value = mul(wrap, value)
        totals.append(length(value))
    return totals


def check_numbers(sigma, triples, seam, wrap):
    q, k = len(triples), len(wrap)
    blue = repeat((3, 2, 1, 0), q)
    yports, zports = [], []
    yin = zin = 0
    for x, y, z in triples:
        delta = mul(y, z)
        yin += 2 * length(mul(x, x)) + 2 * length(delta)
        zin += length(x) + 2 * length(delta)
        yports.extend((inverse(z), y, z, inverse(y)))
        zports.extend((x, mul(inverse(x), inverse(x)), delta, inverse(delta)))
    yl = yin + sum(exterior_returns(sigma, blue, seam, wrap, yports, True))
    zl = zin + sum(exterior_returns(sigma, blue, seam, wrap, zports, False))
    _, v, w, nu, _ = lift_table(sigma, triples, seam, wrap)
    assert yl == k * (4 * q + len(cycles(mul(sigma, blue)))) - len(cycles(mul(v, w)))
    assert zl == k * (3 * q + len(cycles(sigma))) - len(cycles(mul(v, nu)))
    if yl == zl == k - 1:
        distinguished = next(cyc for cyc in cycles(sigma) if seam in cyc)
        for square, (x, y, z) in enumerate(triples):
            assert z == inverse(y) and x == inverse(x)
            if length(x):
                assert 4 * square in distinguished
        # Compare the actual exterior cycle identifications before changing frames.
        cleared = []
        toggles = []
        for i, dest in enumerate(sigma):
            for j in range(k):
                cleared.append(k * dest + (wrap[j] if dest == seam else j))
                x = triples[i // 4][0]
                toggles.append(k * i + (x[j] if i % 4 == 0 else j))
        joined = components(mul(cleared, toggles), toggles)
        assert {frozenset(c) for c in joined} == {frozenset(c) for c in cycles(cleared)}
        return True
    return False


def check_port_transports(triple):
    x, y, z = triple
    unit = tuple(range(len(x)))
    _, v, w, nu, normalized = lift_table((0, 1, 2, 3), [triple], 0, unit)
    raw = inverse(normalized)
    delta = mul(y, z)
    for rot, destination, transport in (
        (w, (3, 2, 1, 0), (inverse(z), y, z, inverse(y))),
        (nu, (0, 1, 2, 3), (x, mul(inverse(x), inverse(x)), delta, inverse(delta))),
    ):
        step = mul(v, rot)
        for i, site in enumerate(PORTS):
            for j in unit:
                target = step[raw[len(x) * site + j]]
                while normalized[target] // len(x) not in PORTS:
                    target = step[target]
                assert divmod(normalized[target], len(x)) == (PORTS[destination[i]], transport[i][j])


def check_native_words(x):
    """Read a cut packet in the general four-cycle word formula with symbolic letters."""
    k = len(x)
    unit = tuple(range(k))
    tau, _, _, _, normalized = lift_table((0, 1, 2, 3), [(x, unit, unit)], 0, unit)
    raw = inverse(normalized)
    pred = inverse(tau)
    m = len(tau)
    names = [None] * (4 * m)
    orbit = [min(j, x[j]) for j in range(k)]

    def neg(t):
        return t[0].swapcase(), t[1]

    for j in range(k):
        for site, name in enumerate("udvbcbvdchah"):
            index = orbit[j] if name == "u" else (x[j] if site == 3 else j)
            names[raw[k * site + j]] = (name, index)
    assert all(names)
    a, b, small_a, small_b = (names[r * m:(r + 1) * m] for r in range(4))
    factors = [[neg(small_a[pred[t]]), small_b[i], neg(small_a[t]), a[i]]
               for i, t in enumerate(pred)]
    factors += [[neg(a[i]), b[i]] for i in range(m)]
    factors += [[neg(b[tau[i]]), small_a[i]] for i in range(m)]
    factors += [[neg(small_b[tau[i]]), small_a[t]] for i, t in enumerate(pred)]
    segments = ((0, 4), (1, 3), (6,), (10, 2), (5, 11), (8,), (7, 9))
    patterns = ("AdVcVbAu", "DaUd", "Hv", "BvDa", "BvCb", "VhVc", "ChHv")
    for j in range(k):
        for row, (seg, pattern) in enumerate(zip(segments, patterns, strict=True)):
            read = [w for site in reversed(seg) for w in factors[raw[k * site + j]]]
            expected = [(letter, orbit[j] if letter.lower() == "u" else j) for letter in pattern]
            if row == 0:
                expected[0] = ("A", x[j])
            if row == 1:
                expected[1] = ("a", x[j])
            assert read == expected, (j, seg, read, expected)


def ordinary_transfer(sigma, ys, seam, wrap):
    """The old port permutation in packet frames with all index arrows trivial."""
    k = len(wrap)
    yinv = list(map(inverse, ys))
    registered = [0] * (len(sigma) * k)
    for i, dest in enumerate(sigma):
        for j in range(k):
            original = ys[i // 4][j] if i % 4 >= 2 else j
            landed = wrap[original] if dest == seam else original
            sheet = yinv[dest // 4][landed] if dest % 4 >= 2 else landed
            source = 4 * ((i // 4) * k + j) + i % 4
            registered[source] = 4 * ((dest // 4) * k + sheet) + dest % 4
    return tuple(registered)


def check_expanded():
    from verify_four_cycle_rotations import check

    k = 3
    sigma0, unit, swap, wrap = (1, 2, 0, 3), (0, 1, 2), (1, 0, 2), (1, 2, 0)
    cases = ((sigma0, 0, swap, unit, True),
             (sigma0, 3, unit, unit, True),
             (sigma0, 0, (0, 2, 1), swap, True),
             ((2, 3, 0, 1), 0, unit, unit, False))
    for sigma, seam, x, y, expected in cases:
        triples = [(x, y, inverse(y))]
        assert check_numbers(sigma, triples, seam, wrap)
        tau, v, *_ = lift_table(sigma, triples, seam, wrap)
        old = ordinary_transfer(sigma, [y], seam, wrap)
        t0, v0, *_ = lift_table(old, [((0,),) * 3] * k, 0, (0,))
        assert check(tau, v) == check(t0, v0) == expected
        yield seam


def main():
    args = ArgumentParser(description=__doc__)
    args.add_argument("--expanded", action="store_true", help="compare group tests with Regina")
    expanded = args.parse_args().expanded
    sigma, wrap = (1, 2, 0, 3), (1, 2, 0)
    perms = tuple(permutations(range(3)))
    passes = 0
    for triple in product(perms, repeat=3):
        check_port_transports(triple)
        for seam in range(4):
            passes += check_numbers(sigma, [triple], seam, wrap)
    assert passes
    # Join two copies of the planar base along the port 0 cycles.
    double = list(repeat(sigma, 2))
    double[0], double[4] = double[4], double[0]
    rng = Random(1941)
    for _ in range(30):
        triples = [tuple(rng.choice(perms) for _ in range(3)) for _ in range(2)]
        check_numbers(tuple(double), triples, rng.randrange(8), wrap)
    for x in ((0,), (1, 0), (1, 0, 2), (3, 2, 1, 0)):
        check_native_words(x)
    print(f"Verified the numerical reduction in 894 lifts and the symbolic words on four "
          f"involutions ({passes} exact budgets on one square).")
    if expanded:
        n = len(list(check_expanded()))
        assert n == 4
        print(f"Verified {n} original and reduced group tests in the expanded mother.")


if __name__ == "__main__":
    main()
