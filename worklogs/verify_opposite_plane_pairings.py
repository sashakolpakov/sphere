"""Check native three-packet tables for the directed plane-map test."""

from verify_permutation_cycle_splits import barbell_wedge, native_table, planar
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def packet_chart(gamma, u, p):
    d = len(u)
    sites = tuple(range(d))
    v = compose(gamma, inverse(u))

    def pack(rows, step):
        return tuple((j + step) % 3 * d + i for j, row in enumerate(rows) for i in row)

    return pack((sites, sites, sites), 1), pack((u, v, sites), 1), pack((sites, p, p), -1)


def universal(alpha, beta, sigma):
    h = len(sigma)
    u = tuple(range(h, 2*h)) + tuple(range(h))
    gamma = tuple(alpha) + tuple(h+i for i in inverse(beta))
    p = tuple(h+i for i in sigma) + inverse(sigma)
    return gamma, u, p


def cubic(gamma, u, p):
    d = len(u)
    sites = tuple(range(d))
    triple = tuple(d + i for i in sites) + tuple(2*d + i for i in sites) + sites
    x = tuple(u) + tuple(d + i for i in sites) + tuple(2*d + i for i in inverse(gamma))
    paired = tuple(p) + tuple(2*d + i for i in sites) + tuple(d + i for i in sites)
    return triple, x, paired


def compare(old):
    alpha, beta, sigma = old
    gamma, u, p = universal(*old)
    assert planar(gamma, inverse(u))
    a, b, w = packet_chart(gamma, u, p)
    assert planar(a, inverse(b)) and planar(a, w)
    expected_plane = planar(alpha, sigma) and planar(beta, sigma)
    assert planar(b, w) == planar(gamma, compose(inverse(u), p)) == expected_plane
    old_table = native_table(*old)
    new_table = native_table(a, b, w)
    assert new_table.isSphere() == old_table.isSphere()
    g3, u3, p3 = cubic(gamma, u, p)
    assert planar(g3, inverse(u3))
    assert planar(g3, compose(inverse(u3), p3)) == expected_plane
    assert all(len(c) == 3 for c in cycles(g3))
    cubic_table = native_table(*packet_chart(g3, u3, p3))
    assert cubic_table.isSphere() == old_table.isSphere()
    if expected_plane:
        assert new_table.homology() == cubic_table.homology() == old_table.homology()


def loop_test():
    gamma = (1, 0, 3, 2)
    u = (0, 2, 1, 3)
    p = (1, 0, 3, 2)
    owner = {i: min(row) for row in cycles(gamma) for i in row}
    loops = {i for i in range(4) if owner[i] == owner[inverse(u)[i]]}
    assert loops == {0, 3}
    assert all(i in loops or p[i] in loops for i in range(4))
    assert planar(gamma, compose(inverse(u), p))
    assert native_table(*packet_chart(gamma, u, p)).isSphere()


if __name__ == "__main__":
    loop_test()
    compare(barbell_wedge(2))
    compare(((0, 2, 1), (1, 0, 2), (2, 1, 0)))
    compare(((1, 2, 0), (1, 2, 0), (1, 2, 0)))
    print("Verified the loop-pair example and the universal sphere, free-rank and nonplanar examples.")
