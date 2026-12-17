"""Check the five-phase group elimination and the two cyclic slopes."""

from itertools import permutations

from verify_imprimitive_phase_schreier_group import construct
from verify_removed_exceptional_cycle import orbit_sets
from verify_ternary_square_triangle_test import compose, inverse, presentation


def check(size):
    identity = tuple(range(size))
    clock = tuple((j - 1) % size for j in identity)
    forward = inverse(clock)
    planar = 0
    for b in permutations(identity):
        f = compose(b, compose(b, compose(forward, b)))
        d = compose(inverse(f), clock)
        y = compose(inverse(f), b)
        cube = compose(y, compose(y, y))
        assert compose(y, compose(d, inverse(y))) == compose(cube, f)
        alpha = compose(b, forward)
        a3 = compose(forward, inverse(alpha))
        a2 = compose(b, compose(inverse(f), inverse(a3)))
        shifts, plane, native = construct((0, 3, 4, 1, 2), [identity, b, a2, a3, alpha])
        assert shifts == [clock, f, identity, inverse(f), forward]
        cycles = lambda p: len(orbit_sets([p]))
        assert plane == (cycles(f) + cycles(d) == size + 1)
        if not plane:
            continue
        planar += 1
        # The rows lift b^2 C^{-1} b=f with all comparison edges killed.
        ib = inverse(b)
        rows = [[(b[k], 1), (k, 1), (ib[clock[k]], 1)] for k in identity]
        reduced = presentation(size, rows)
        assert native.abelianisation() == reduced.abelianisation()
        t = len(orbit_sets([cube, f]))
        twice_genus = 2 * t - cycles(cube) - 1
        graph_rank = cycles(cube) - t - cycles(y) + 1
        assert twice_genus >= 0 and twice_genus % 2 == 0 and graph_rank >= 0
        assert native.abelianisation().rank() >= twice_genus + graph_rank
        y_orbits = orbit_sets([y])
        if len(y_orbits) == 1 and size % 3:
            assert native.countGenerators() == native.countRelations() == 1
            assert abs(native.relation(0).term(0).exponent) == 3
        else:
            free_product_summands = sum(len(orbit) % 3 != 0 for orbit in y_orbits)
            assert twice_genus + graph_rank > 0 or free_product_summands >= 2
    return planar


if __name__ == "__main__":
    values = [check(m) for m in range(1, 6)]
    assert values == [1, 2, 3, 6, 22]
    print(f"Checked every phase extension through five blocks, with planar counts {values}.")
