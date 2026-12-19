"""Read the single full cycle, numerical distances and predetermined face words."""

from collections import Counter

from verify_common_flag_forest import common, connect
from verify_cube_identifications import length, prefix
from verify_flag_origami_realization import flag_matchings, regina
from verify_odd_lists import components
from verify_positive_tree_branch_extension import cycles, cyclic_word
from verify_positive_tree_branch_extension import inverse as inv
from verify_positive_tree_branch_extension import product as mul


def prod(*ps):
    t = ps[0]
    for p in ps[1:]:
        t = mul(t, p)
    return t


def check(tri):
    assert tri.countVertices() == 1
    old = flag_matchings(tri)
    x = common(old, 1)
    a, b, c = rows = connect(old, x)
    clocks = [mul(p, t) for p, t in zip(rows, x)]
    l = clocks[0]
    n = len(l)
    u = [mul(inv(p), clocks[(i + 1) % 3]) for i, p in enumerate(rows)]
    assert all(length(z) == length(t) for z, t in zip(x, u))
    assert prod(inv(x[0]), u[0], inv(x[1]), u[1], inv(x[2]), u[2]) == tuple(range(n))
    v = [
        prod(x[2], x[1], u[0], inv(x[1]), inv(x[2])),
        prod(x[2], u[1], inv(x[2])),
        u[2],
    ]
    target = prod(*reversed(x))
    assert (
        prod(*v) == target
        and len(cycles(target)) == 1
        and all(prefix(w, target) for w in v)
    )
    p = x[0], prod(x[1], inv(u[0]), x[0]), u[2]
    assert all(mul(l, inv(q)) == w for q, w in zip(p, rows))
    assert all(
        length(mul(p[i - 1], inv(p[i]))) == length(x[i - 1]) + length(x[i])
        for i in range(3)
    )

    assert all(length(w) == n - 1 - length(t) for w, t in zip(rows, x))
    d = mul(p[0], inv(p[2]))
    e = mul(p[1], inv(p[2]))
    assert len(set(components(d, e))) == 1
    free = components(b)

    def letter(i):
        return (free[i],) if free[i] else ()

    def words(s, t):
        return Counter(
            cyclic_word(
                [q for i in cycle for q in letter(i) + tuple(-j for j in letter(t[i]))]
            )
            for cycle in cycles(s)
        )

    assert words(d, e) == words(mul(inv(a), c), c)
    assert all(free[l[i]] == free[p[1][i]] for i in range(n))
    excess = length(p[1]) - length(x[1])
    assert excess >= 0 and excess % 2 == 0
    return n, excess // 2


if __name__ == "__main__":
    for tri in (
        regina.Example3.threeSphere(),
        regina.Example3.lens(7, 2),
        regina.Example3.poincare(),
    ):
        print("Verified the three distances and ordered words at (n, e) =", check(tri))
