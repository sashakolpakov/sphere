"""Check the four-role action on the original number of letters."""

from collections import Counter
from itertools import permutations
from math import comb

from verify_cross_cycle_label_exchanges import reduced_group
from verify_eight_site_modular_path import augment, four_poles, matching, rotation
from verify_modular_edge_phases import rank
from verify_residue_complements import clock, cycles, inv, mul, prefix
from verify_three_active_roles import canonical, ids


def data(d, s):
    n = len(s)
    h = inv(s)
    f = h + tuple(x + 2 * n for x in h) + tuple(x + n for x in s)
    z = tuple(-1 - x for x in h) * 2 + tuple(i + 1 for i in range(n))
    words = [tuple(z[j] for j in row) for row in cycles(mul(d, f))]
    extra = [tuple(i + 1 for i in row) for row in cycles(s)]
    return words, extra


def plane(d):
    n = len(d) // 3
    c = tuple((i + n) % (3 * n) for i in range(3 * n))
    return (
        len(cycles(d)) + len(cycles(mul(d, c))) == 2 * n + 2
        and len(set(ids(d, c))) == 1
    )


def verify(d, s):
    assert plane(d)
    g = len(s)
    letters, extra = data(d, s)
    x = tuple(range(1, g + 1))
    neg = tuple(-i - 1 for i in inv(s))
    z = neg + neg + x + x
    a = tuple(range(3 * g, 4 * g)) + d[g:] + d[:g]
    e = tuple(i + g * (1 if i // g in (0, 2) else -1) for i in range(4 * g))
    b = tuple(
        j
        for h, m in [(inv(s), 3), (inv(s), 2), (s, 1), (s, 0)]
        for j in (k + g * m for k in h)
    )
    ae = mul(a, e)
    ab = mul(a, b)
    eb = mul(e, b)
    assert len(set(ids(a, e))) == 1
    assert len(cycles(a)) + len(cycles(ae)) == 2 * g + 2
    for i in range(4 * g):
        assert len({i, e[i], b[i], eb[i]}) == 4
        assert i == b[b[i]] == e[e[i]] == eb[eb[i]]
        assert z[i] == z[e[i]] == -z[b[i]]
    rows = [tuple(z[i] for i in row) for row in cycles(ab)]
    assert rows == letters + extra
    if rank(rows) == g:
        left = ids(a, b)
        right = ids(ae, eb)
        u, v = len(set(left)), len(set(right))
        assert len(cycles(a)) + len(rows) == 2 * g + 2 * u
        assert len(cycles(ae)) + len(rows) == 2 * g + 2 * v
        edges = [(left[r[0]] + 1, right[r[0]] + 1 + 4 * g) for r in cycles(ab)]
        assert rank(edges) == u + v - 1
        marked = edges[len(letters) :]
        assert g - rank(letters) == len(marked) - rank(marked)
    return a, e, b


def recover(lam0, a0, u0):
    lam, t, j, mark = augment(lam0, a0, u0)
    g = len(lam) // 8
    pred = inv(lam)
    x = tuple(i for i in range(6 * g, 8 * g) if mark[i] == 0)
    assert len(x) == g
    a = mul(t, lam)
    b = mul(pred, j)
    e = mul(lam, lam)
    u = tuple(inv(a)[i] for i in x)
    order = u + tuple(e[i] for i in u) + tuple(e[i] for i in x) + x
    assert sorted(order) == [i for i, c in enumerate(mark) if c == 0]
    sigma = tuple(u.index(b[i]) for i in x)
    d = tuple(order.index(a[i]) for i in x + order[g : 3 * g])
    moves = verify(d, sigma)
    for p, r in zip(moves, (a, e, b), strict=True):
        assert all(order[p[k]] == r[i] for k, i in enumerate(order))
    lab = {}
    for k, i in enumerate(x, 1):
        for h in range(4):
            lab[i] = k
            lab[j[i]] = -k
            i = lam[i]
    old = [canonical(tuple(lab[i] for i in row)) for row in cycles(mul(a0, u0))]
    assert Counter(old) == Counter(canonical(w) for w in data(d, sigma)[0] * 2)


def main():
    recover(*four_poles(0, 1))
    for rows in [
        ((1, 2, -3),),
        ((1, 2, 4), (3, 5, -6)),
        ((1, 4, 7), (2, 5, 8), (3, -9, 6)),
        ((-1, 4, 7), (10, 8, 6), (2, 11, 9), (12, 3, 5)),
    ]:
        n = len(rows) * 3
        recover(
            rotation(n, True),
            matching(rows, n),
            tuple((i + n) % (2 * n) for i in range(2 * n)),
        )
    for n in range(1, 7):
        d = clock(n) + tuple(range(n, 3 * n))
        count = Counter()
        for s in permutations(range(n)):
            verify(d, s)
            w, u = data(d, s)
            assert (rank(w + u) == n) == prefix(s, clock(n))
            if prefix(s, clock(n)):
                x, r = reduced_group(n, w)
                assert len(x) == len(u) - 1 and not r
                assert not reduced_group(n, w + u)[0]
                count[len(u)] += 1
        assert all(
            count[k] == comb(n, k) * comb(n, k - 1) // n for k in range(1, n + 1)
        )
    print(
        "Verified original lists and all four roles, dependencies and nonabelian repairs."
    )


if __name__ == "__main__":
    main()
