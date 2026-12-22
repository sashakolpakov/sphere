"""Independent block closure, leaf checks and Catalan transports."""

from itertools import permutations
from math import comb, prod
from random import Random

from verify_cubic_involution_tree import defect, labels
from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_three_letter_square_root import c, orbits


def primitive(x, r):
    m = len(x)
    for i in range(m - 1):
        parent = list(range(m))

        def root(j, parent=parent):
            while parent[j] != j:
                j = parent[j]
            return j

        waiting = [(m - 1, i)]
        while waiting:
            j, k = waiting.pop()
            u, v = root(j), root(k)
            if u == v:
                continue
            parent[u] = v
            waiting.extend((g[u], g[v]) for g in (x, r))
        assert len({root(j) for j in range(m)}) == 1


def trees():
    rng = Random(3314)
    for n in (1, 2, 3, 4, 5, 7, 9, 11, 13, 24, 32):
        x = tuple((i + n) % (3 * n) for i in range(3 * n)) + (3 * n,)
        for t in range(14):
            rows = [[3 * n]] + [[] for _ in range(n)]
            for i in range(n):
                u, v = (i if t < 4 else rng.randrange(i + 1)), i + 1
                if (t < 4 and t % 2) or (t >= 4 and rng.randrange(2)):
                    u, v = v, u
                rows[u].append(n + i)
                rows[v].append(2 * n + i)
            for row in rows:
                rng.shuffle(row)
            p = from_cycles(rows + [(i,) for i in range(n)])
            r = mul(p, x, inv(p))
            primitive(x, r)
            assert not any(i == j for i, j in enumerate(mul(r, x)))
            f = cycles(mul(r, inv(x)))
            fixed = sum(len(row) == 1 for row in f)
            assert fixed == sum(len(row) == 1 for row in rows[1:])
            if fixed == 1 and n > 1:
                assert {len(row) for row in f} & {2, 4}


def lift(rho, tau, u, pi):
    d = len(pi)
    x = tuple(range(d, 3 * d)) + tuple(range(d)) + tuple(3 * d + i for i in rho)
    r = (
        tuple(range(3 * d, 4 * d))
        + tuple(d + i for i in tau)
        + tuple(range(d))
        + tuple(range(2 * d, 3 * d))
    )
    l = (
        tuple(3 * d + i for i in pi)
        + tuple(d + i for i in u)
        + tuple(range(2 * d, 3 * d))
        + inv(pi)
    )
    return x, r, l


def nullity(x, r, l):
    h = labels(l)
    return defect(c(l), [[h[i] for i in row] for g in (x, r) for row in cycles(g)])


def test(rho, tau, u, sel):
    d = len(u)
    n = d // 3
    q = mul(rho, u, inv(tau), u)
    assert c(q) == n + 1 and c(mul(rho, inv(tau))) == n + 1
    assert not nullity(rho, tau, u)
    targets = {rho[i] for i in sel}
    want = all(
        len(sel.intersection(row)) == len(targets.intersection(row))
        for row in cycles(q)
    )
    good = 0
    match = 0
    for pi in permutations(range(d)):
        x, r, l = lift(rho, tau, u, pi)
        a = mul(l, r, l, inv(x))
        z = mul(rho, pi)
        assert c(a) == c(z) + c(mul(u, tau, u, pi))
        assert (c(a) == 4 * n + 2) == (d - c(z) + d - c(mul(inv(z), q)) == 2 * n)
        if c(a) != 4 * n + 2:
            continue
        good += 1
        assert not nullity(x, r, l)
        assert len(orbits(x, r)) == len(orbits(x, mul(l, r, l))) == 1
        assert c(mul(r, inv(x))) == 4 * n + 2
        top = {i for i in range(d) if i not in sel} | {
            t * d + i for t in (1, 3) for i in sel
        }
        assert all(
            len(top.intersection(row)) == len(row) // 3
            for g in (x, r)
            for row in cycles(g)
        )
        ok = not top.intersection(l[i] for i in top)
        assert ok == ({pi[i] for i in sel} == sel)
        match += ok
    assert good == prod(
        comb(2 * len(row), len(row)) // (len(row) + 1) for row in cycles(q)
    )
    assert bool(match) == want
    print(
        f"{d} indices, {good} admissible transports, {match} respecting the selection"
    )


if __name__ == "__main__":
    trees()
    print("Verified primitive images and leaf conditions on 154 trees")
    test((0, 2, 3, 1), (2, 1, 3, 0), (0, 2, 1, 3), {2})
    rho = (2, 3, 4, 5, 0, 1, 6)
    p = (0, 1, 6, 4, 3, 5, 2)
    tau = mul(p, rho, inv(p))
    for i, j in ((2, 6), (5, 4), (6, 2)):
        u = list(range(7))
        u[0], u[i], u[1], u[j] = i, 0, j, 1
        test(rho, tau, tuple(u), {0, 1})
