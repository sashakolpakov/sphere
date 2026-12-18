"""Check the square relator transfer with proper, free and split-root examples."""

from verify_permutation_cycle_splits import barbell_wedge, native_table, planar
from verify_two_packet_transversal_matchings import doubled
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def circle(u, matching):
    p = list(matching)
    q = inverse(u)
    while True:
        owner = {i: min(c) for c in cycles(p) for i in c}
        candidates = cycles(compose(inverse(p), q))
        pair = next(((i, j) for c in candidates for i in c for j in c
                     if owner[i] != owner[j]), None)
        if pair is None:
            break
        i, j = pair
        p[i], p[j] = p[j], p[i]
    merged = [i for part in cycles(p) for i in part]
    for i, j in zip(merged, merged[1:]+merged[:1]):
        p[i] = j
    return tuple(p)


def check(u, v, matching, extra, positive):
    n = len(u)
    R = circle(u, matching)
    a = R + tuple(n + i for i in matching)
    b = tuple(range(n, 2*n)) + tuple(range(n))
    w = tuple(u) + tuple(n + i for i in inverse(v))
    assert planar(a, inverse(b)) and planar(a, w) and planar(b, w)
    assert tuple(a[b[i]] - n for i in range(n)) == tuple(matching)
    assert w[:n] == tuple(u) and inverse(tuple(i - n for i in w[n:])) == tuple(v)
    old = native_table(u, v, matching)
    new = native_table(a, b, w)
    assert new.homology().rank() == old.homology().rank() + extra
    assert new.isSphere() == positive
    if extra == 0:
        assert old.homology() == new.homology()
        assert old.isSphere() == positive
    print(n, old.homology(), new.homology(), new.isSphere())


if __name__ == "__main__":
    check(*barbell_wedge(1), 0, True)
    check(*doubled((0, 2, 1), (1, 0, 2), (2, 1, 0)), 0, False)
    check((0, 1, 2, 3), (1, 2, 3, 0), (1, 0, 3, 2), 1, False)
