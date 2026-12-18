"""Check the two-packet transfer on a proper immersion and two failing gates."""

from verify_permutation_cycle_splits import barbell_wedge, native_table, planar
from verify_tree_shore_positive_cycles import compose, inverse


def doubled(alpha, beta, sigma):
    h = len(sigma)
    other_packet = tuple(range(h, 2 * h))
    return (
        other_packet + tuple(alpha),
        other_packet + tuple(beta),
        tuple(h + j for j in sigma) + inverse(sigma),
    )


def check(alpha, beta, sigma, expected_sphere):
    a, b, w = doubled(alpha, beta, sigma)
    h = len(sigma)
    assert planar(alpha, inverse(beta)) and planar(a, inverse(b))
    assert compose(a, inverse(b)) == compose(alpha, inverse(beta)) + tuple(range(h, 2*h))
    assert compose(w, w) == tuple(range(2 * h))
    assert compose(a, w) == compose(alpha, sigma) + tuple(h + j for j in inverse(sigma))
    assert planar(a, w) == planar(alpha, sigma)
    assert planar(b, w) == planar(beta, sigma)
    old = native_table(alpha, beta, sigma)
    new = native_table(a, b, w)
    assert old.isConnected() and new.isConnected()
    assert old.isSphere() == new.isSphere() == expected_sphere
    if planar(a, w) and planar(b, w):
        assert old.homology() == new.homology()
        print(f"{h} sites, sphere={expected_sphere}, first homology {old.homology()}")
    else:
        print(f"{h} sites, nonplanar side return in both charts")


if __name__ == "__main__":
    check(*barbell_wedge(2), True)
    check((0, 2, 1), (1, 0, 2), (2, 1, 0), False)
    check((1, 2, 0), (1, 2, 0), (1, 2, 0), False)
