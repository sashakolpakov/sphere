"""Read the square chart in consecutive-pair clock coordinates."""

from verify_complementary_packet_returns import component_count, exchange
from verify_complementary_positive_systems import positive_group
from verify_permutation_cycle_splits import barbell_wedge, native_table
from verify_square_bouquet_transfer import circle
from verify_tree_shore_positive_cycles import compose, cycles, inverse
from verify_two_packet_clock_trees import preceding
from verify_two_packet_transversal_matchings import doubled


def check(u, v, matching, expected):
    n = len(u)
    clock_order = circle(u, matching)
    assert preceding(matching, clock_order) and preceding(inverse(u), clock_order)
    names = tuple(range(n))
    clock = exchange(names, clock_order)
    r = exchange(names, names)
    t = exchange(matching, clock_order)
    q = exchange(u, inverse(v))
    assert preceding(r, clock) and preceding(t, clock)
    assert all(clock[i] == r[i] for i in names)
    assert component_count(cycles(r) + cycles(t), 2*n) == 1
    assert component_count(cycles(r) + cycles(q), 2*n) == 1

    a = clock_order + tuple(n + i for i in matching)
    w = tuple(u) + tuple(n + i for i in inverse(v))
    assert compose(a, r) == t
    rebased = [compose(inverse(t), row) for row in (t, a, tuple(range(2*n)), compose(a, w))]
    assert rebased == [tuple(range(2*n)), inverse(r), inverse(t), q]
    assert tuple(t[i] - n for i in names) == tuple(matching)
    assert tuple(q[i] - n for i in names) == tuple(u)
    assert inverse(q[n:]) == tuple(v)

    old = native_table(u, v, matching)
    square = native_table(a, r, w)
    inverse_t = inverse(t)
    positive = native_table(inverse_t, compose(r, inverse_t), compose(t, q))
    assert square.isoSig() == positive.isoSig()
    surviving = positive_group((inverse(v), compose(matching, inverse(v)), compose(u, inverse(v))))
    assert surviving.abelianisation() == square.homology()
    assert old.isSphere() == square.isSphere() == expected
    print(f"{n} paired sites, {square.size()} tetrahedra, sphere={expected}")


if __name__ == "__main__":
    check(*barbell_wedge(1), True)
    check(*barbell_wedge(2), True)
    check(*doubled((0, 2, 1), (1, 0, 2), (2, 1, 0)), False)
