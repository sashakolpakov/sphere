"""Check the tree, matchings and rectangular-period criterion on eight returns."""

from math import prod
from random import Random

from verify_all_commuting_registers import based, invariants
from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul, perm, transitive


def incidence(cells, blocks, orbits):
    h = {i: j for j, c in enumerate(orbits) for i in c}
    k = {i: j for j, c in enumerate(blocks) for i in c}
    return [(h[i], k[i]) for i, *_ in parts(cells)]


def uncovered(edges, count):
    """Leaf elimination in a bipartite forest."""
    left = set(range(count))
    while edges:
        v = [a for _, a in edges]
        a = next((u for u in v if v.count(u) == 1), None)
        if a is not None:
            h = next(i for i, u in edges if a == u)
        else:
            u = [i for i, _ in edges]
            h = next(i for i in u if u.count(i) == 1)
            a = next(a for i, a in edges if i == h)
        left.remove(h)
        edges = [(i, j) for i, j in edges if i != h and j != a]
    return len(left)


def check(w, v, a, d, expected=None):
    n = len(w)
    assert mul(w, v) == mul(v, w) and transitive(w, v, a, d)
    f, c = mul(w, inv(a)), mul(v, inv(d))
    b, e = mul(inv(c), inv(a)), mul(inv(f), inv(d))
    assert mul(e, inv(c), f, inv(b), d) == a
    # Signed words below are in traversal order.
    moves = (a, b, c, d, e, f)
    returns = [(1,), (3,), (1, 2), (3, 2), (4,), (6,), (5, 6), (4, 5)]
    rows = based(moves, [*returns, (4, -2, 6, -3, 5, -1)])
    rank, torsion = invariants(6 * n, rows)
    om = parts(w, v)
    aa, bb = parts(a, f), parts(c, d)
    degree = sum(cycles(t) for t in (a, c, d, f))
    defects = 2 * n + 2 * len(aa) + 2 * len(bb) - degree - cycles(w) - cycles(v)
    surplus = cycles(w) + cycles(v) + 1 - len(aa) - len(bb) - len(om)
    assert defects >= 0 and defects % 2 == 0 and surplus >= 0
    assert rank >= surplus + defects
    if surplus:
        assert expected in (None, False)
        return
    first = incidence(w, aa, om)
    second = incidence(v, bb, om)
    missing = sum(uncovered(edges, len(om)) for edges in [first, second])
    forest = 2 * n - degree + len(parts(a, c)) + len(parts(f, d))
    assert rank == defects + missing + forest, (moves, rank, defects, missing, forest)
    if rank:
        assert expected in (None, False)
        return
    wh = {i: len(c) for c in parts(w) for i in c}
    vh = {i: len(c) for c in parts(v) for i in c}
    orders = [wh[c[0]] * vh[c[0]] // len(c) for c in om]
    assert prod(orders) == prod(torsion)
    if expected is not None:
        assert bool(torsion) != expected
    if not torsion:
        eliminate(rows, 6 * n)


def rectangle(m, r):
    return (
        tuple(i // m * m + (i + 1) % m for i in range(m * r)),
        tuple((i + m) % (m * r) for i in range(m * r)),
    )


def main():
    rng = Random(6131)
    for m, r in [(1, 1), (1, 3), (2, 2), (2, 3), (3, 3)]:
        w, v = rectangle(m, r)
        check(w, v, w, v, True)
        if m > 1 and r > 1:
            check(w, v, w, perm(m * r), False)
        for _ in range(8):
            a, d = (tuple(rng.sample(range(m * r), m * r)) for _ in range(2))
            check(w, v, a, d)
    # Join two orbits by one shared W-side vertex. One unmatched
    # horizontal period remains if both rectangles have height one.
    for r in (1, 2):
        w0, v0 = rectangle(2, r)
        n = len(w0)
        w = w0 + tuple(n + i for i in w0)
        v = v0 + tuple(n + i for i in v0)
        check(w, v, mul(perm(2 * n, (0, n)), w), v, r > 1)
        for _ in range(8):
            a, d = (tuple(rng.sample(range(2 * n), 2 * n)) for _ in range(2))
            if transitive(w, v, a, d):
                check(w, v, a, d)
    # Nonrectangular cyclic orbits detect torsion invisible to rational rank.
    for m in (2, 3, 5, 6, 8):
        w = perm(m, tuple(range(m)))
        check(w, w, w, w, False)
        check(w, mul(w, w), w, mul(w, w), m == 2)
    print("Eight-return Smith checks and nonabelian eliminations passed.")


if __name__ == "__main__":
    main()
