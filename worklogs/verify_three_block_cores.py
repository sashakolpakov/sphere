"""Check the three-block normal cores and the induced flag quotient."""

from itertools import combinations, permutations
from math import factorial, gcd
from random import Random
from subprocess import run

from verify_residue_complements import clock, cycles, inv, length, mul, prefix
from verify_short_connected_wreath_six import (
    coefficients,
    elementary,
    extend,
    insert_after,
    seed,
    turn,
)
from verify_three_block_twisted_square import anchor, check_equation, gap_row
from verify_universal_six_equation_lift import common_order, relabel


def triple(s, f, sites):
    for i in sites:
        s, f, _ = extend(s, f, i, 1)
    y = coefficients(s, f)[0]
    n = len(s)
    m = n + 3
    h = common_order(y, f)
    tau = relabel(inv(h), clock(n)) + tuple(range(n, m))
    a = s[sites[-1]]
    t = s[a]
    j, k, l = range(n, m)
    s, f, _ = extend(s, f, sites[-1], 3)
    tau = mul(turn(m, a, k, j), insert_after(tau, t, l))
    order = [k]
    for _ in range(m - 1):
        order.append(tau[order[-1]])
    assert order[:3] == [k, j, a] and tau[order[-1]] == k
    d, z = (relabel(inv(order), p) for p in (s, f))
    y = coefficients(d, z)[0]
    assert y[:2] == (1, 0) and mul(z, z) == turn(m, 0, 2, 1)
    assert prefix(y, clock(m)) and prefix(z, clock(m))
    assert all(length(p) % 2 == 0 for p in (y, z, d))
    assert sorted(len(c) for c in cycles(y) if len(c) >= 4) == [4] * (
        len(sites) - 1
    ) + [5]
    elementary(d, z)
    return y, z, d


def action(y, z, d):
    m = len(d)
    b, c = mul(d, inv(z)), mul(inv(y), d)
    assert mul(c, b) == d and check_equation(b, c)
    p = tuple(m + i for i in b) + tuple(2 * m + i for i in c) + inv(d)
    i = tuple(range(3 * m))
    t, u = anchor(m)
    assert mul(p, p, p) == i
    v = turn(3 * m, *range(m))
    e = turn(3 * m, *range(2 * m, 3 * m))
    assert mul(t, t) == mul(v, v) and mul(u, u) == mul(e, e)
    bc, ce = mul(u, inv(e)), mul(t, inv(v))
    be = mul(ce, bc, ce)
    x = mul(bc, p)
    h = mul(be, p, bc)
    w = mul(inv(x), h, x)
    assert (x[:m], h[:m], w[:m]) == (b, c, z)
    assert mul(relabel(inv(mul(w, w)), v), inv(v)) == turn(3 * m, 0, 1, 3)
    rows = i, inv(t), inv(u), p
    pairs = {}
    for j, k in combinations(range(4), 2):
        r = mul(inv(rows[j]), rows[k])
        orders = sorted(len(cyc) for cyc in cycles(r))
        if orders == [3] * m:
            tag = "rotation"
        elif orders == [2] * m + [m]:
            tag = "clock"
        elif 5 in orders:
            tag = "five"
        else:
            assert 3 in orders
            tag = "triple"
        pairs[j, k] = tag
    assert list(pairs.values()) == [
        "clock",
        "clock",
        "rotation",
        "rotation",
        "triple",
        "five",
    ]
    for a in permutations(range(4)):
        if all(pairs[tuple(sorted((a[j], a[k])))] == v for (j, k), v in pairs.items()):
            assert a == tuple(range(4))
    return rows


def flags(rows):
    n = len(rows[0])
    states = list(permutations(range(4)))
    actions = []
    for r in (turn(4, 0, 1, 2), turn(4, 0, 1, 3), turn(4, 0, 1)):
        arrow = []
        for state in states:
            nxt = states.index(mul(state, inv(r)))
            p = tuple(range(n))
            if r[3] == 3 and length(r) == 1:
                p = rows[state[3]]
                if length(state) % 2:
                    p = inv(p)
            arrow.extend(n * nxt + i for i in p)
        actions.append(tuple(arrow))
    a, b, t = actions
    assert all(mul(p, p, p) == tuple(range(24 * n)) for p in [a, b])
    assert all(mul(p, p) == tuple(range(24 * n)) for p in [mul(a, b), t, mul(a, t)])
    return actions


def blocks():
    rows = (tuple(range(3)), (0, 2, 1), (1, 0, 2), (1, 2, 0))
    signatures = set()
    for perm in permutations(range(4)):
        rot = [inv(rows[i]) if length(perm) % 2 else rows[i] for i in perm]
        norms = [mul(inv(rot[0]), p) for p in rot[1:]]
        signatures.add(
            min(tuple(relabel(g, p) for p in norms) for g in permutations(range(3)))
        )
    assert len(signatures) == 3
    return flags(rows)


def main():
    rng = Random(3799)
    cmds = []
    expected = []

    def size(gens, target):
        cmds.append("Print(Size(Group(" + ",".join(map(gap_row, gens)) + ')), "\\n");')
        expected.append(target)

    size(blocks(), 2592)
    tests = 0
    for r in (4, 6, 8, 10, 12):
        s, f = seed(r)
        fixed = [i for i, j in enumerate(f) if i == j]
        for k in range(1, 5):
            m = len(s) + 3 + k
            if gcd(m, 6) != 1:
                continue
            for _ in range(2):
                y, z, d = triple(s, f, rng.sample(fixed, k))
                rows = action(y, z, d)
                tests += 1
                if _ == 0:
                    a = factorial(m) // 2
                    size([y, z], a)
                    size(rows[1:3], 6 * m**3)
                    size(rows[1:], 6 * a**3)
    result = run(
        ["gap", "-q", "-b", "-x", "512"],
        text=True,
        capture_output=True,
        check=True,
        input="\n".join(cmds + ["QUIT;"]),
    )
    assert not result.stderr, result.stderr
    assert list(map(int, result.stdout.split())) == expected
    print(
        f"Verified {tests} square extensions, the 72-block image of order 2592 and {len(cmds) - 1} other GAP orders."
    )


if __name__ == "__main__":
    main()
