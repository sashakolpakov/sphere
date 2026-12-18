"""Build the common full cycle from an anchor's transposition factorization."""

from verify_cycle_restriction_returns import cycles, permutation


def after(p, q):
    return tuple(q[j] for j in p)


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def transposition(n, i, j):
    return permutation([(i, j)], n)


def transposition_length(p):
    return len(p) - len(cycles(p))


def build_clock(u, v):
    n = len(u)
    old_cycles = cycles(u)
    relative = after(inverse(u), v)
    assert len(old_cycles) + len(cycles(v)) + len(cycles(relative)) == n + 2
    factors = []
    for orbit in cycles(relative):
        factors.extend((orbit[0], j) for j in orbit[1:])
    test = tuple(range(n))
    for i, j in factors:
        test = after(test, transposition(n, i, j))
    assert test == relative

    # Union the actual u-cycles. Factors that merge two forest components
    # are exactly the unchanged transpositions to be moved to the front.
    component = {x: i for i, orbit in enumerate(old_cycles) for x in orbit}
    z = u
    for a, b in factors:
        old, new = component[a], component[b]
        if old == new:
            continue
        z = after(z, transposition(n, a, b))
        component = {i: new if current == old else current
                     for i, current in component.items()}
    assert len(cycles(z)) == 1
    for p in (u, v):
        assert transposition_length(p) + transposition_length(after(inverse(p), z)) == n - 1
    return z


if __name__ == "__main__":
    # Each case uses a connected planar pair, with long cycles, repeated
    # edges or several mergers as applicable.
    for n, left, right in [
        (1, [], []),
        (4, [(0, 1), (2, 3)], [(0, 3), (1, 2)]),
        (6, [(0, 2, 4)], [(0, 1), (2, 3), (4, 5)]),
        (7, [(0, 1, 2, 3, 4, 5, 6)], [(0, 2, 4), (5, 6)]),
        (8, [(0, 1), (2, 3), (4, 5), (6, 7)], [(1, 2), (3, 4), (5, 6)]),
    ]:
        build_clock(permutation(left, n), permutation(right, n))
    print("Constructed one full cycle above both anchor permutations in every case.")
