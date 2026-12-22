"""Subnormal towers, the factor of three and a contrasting A4 action."""

from itertools import permutations
from math import gcd

from verify_cross_cycle_label_exchanges import reduced_group
from verify_regular_cubic_extensions import determinant
from verify_residue_complements import cycles, mul


def cert(c, w):
    n = len(w)
    rows = [(i + 1, c[w[i]] + 1, w[c[w[i]]] + 1) for i in range(n)]
    a, rel = reduced_group(n, rows)
    return len(a) == 1 and gcd(*(len(w) for w in rel)) == 3


def trans(c, d):
    seen = {0}
    todo = [0]
    for i in todo:
        for j in c[i], d[i]:
            if j not in seen:
                seen.add(j)
                todo.append(j)
    return len(seen) == len(c)


def check_dihedral():
    for n in (4, 8):
        c = tuple(-i % n for i in range(n))
        d = tuple((i - 1) % n for i in range(n))
        w = tuple((1 - i) % n for i in range(n))
        assert trans(c, d)
        assert cert(c, w)
        assert [v for v in permutations(range(n)) if mul(v, v, c, v) == d] == [w]
        # Read the next binary coordinate after the lower bits are fixed.
        k = 1
        while k < n:

            def lifts(s, k=k):
                return [s[i] // k % 2 for i in range(k)]

            u = lifts(w)
            for s in (c, d, w):
                assert all(
                    s[x] % k == s[x % k] % k
                    and (s[x] // k - x // k) % 2 == lifts(s)[x % k]
                    for x in range(n)
                )
            g, h = lifts(c), lifts(d)
            for i in range(k):
                a = w[i] % k
                j = c[a] % k
                t = w[j] % k
                assert (u[i] + g[a] + u[j] + u[t]) % 2 == h[i]
            k *= 2
        print("dihedral", n, "unique solution", w)


def check_three():
    # All two-block translation lifts of a base with cyclic group of order 3.
    base_c, base_w = (0, 1), (1, 0)
    assert cert(base_c, base_w)

    def lift(p, a, b):
        return tuple(3 * p[i // 3] + (i + (a, b)[i // 3]) % 3 for i in range(6))

    count = 0
    for i in range(81):
        c = lift(base_c, i % 3, i // 3 % 3)
        w = lift(base_w, i // 9 % 3, i // 27)
        d = mul(w, w, c, w)
        if not trans(c, d):
            continue
        rows = [[s, c[w[s]], w[c[w[s]]]] for s in range(6)]
        assert determinant(rows) % 9 == 0
        count += 1
    assert count
    print("order-three coordinate", count, "determinants divisible by nine")


def check_a4():
    c, d = (0, 2, 3, 1), (2, 0, 1, 3)
    group = {tuple(range(4))}
    queue = list(group)
    for g in queue:
        for a in (c, d):
            x = mul(a, g)
            if x not in group:
                group.add(x)
                queue.append(x)
    assert trans(c, d) and len(group) == 12
    assert sum(len(cycles(g)) for g in (c, d, mul(c, d))) == 6
    solutions = [w for w in permutations(range(4)) if mul(w, w, c, w) == d]
    assert len(solutions) == 3 and all(cert(c, w) for w in solutions)
    print("A4", solutions)


if __name__ == "__main__":
    check_dihedral()
    check_three()
    check_a4()
