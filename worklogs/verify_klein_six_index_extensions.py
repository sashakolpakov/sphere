"""Six-index extensions in the four-block Klein cube."""

from itertools import permutations

from verify_commuting_matching_expansion import reduce_word
from verify_five_directed_returns import parts
from verify_oriented_klein_triples import four
from verify_positive_klein_cube import group_check
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm


def chain(k):
    n = 3 * k + 1
    s = perm(n, *[(i + 1, i + 2, i + 3) for i in range(0, n - 1, 3)])
    h = perm(n, *[(i - 2 if i else 0, i + 2, i + 3) for i in range(0, n - 1, 3)])
    return perm(n), h, s


def extend(old, js, pi):
    a, h, s = old
    k, n = len(pi), len(a)
    assert len(set(js)) == len(js) == k
    m = n + 6 * k
    t = range(n, m, 6)
    aa = (*a, *perm(m, *[(i + 2, n + 6 * v + 3) for i, v in zip(t, pi)])[n:])
    ss = (*s, *perm(m, *[(i, i + 1, i + 2) for i in range(n, m, 3)])[n:])
    hh = list(h) + list(perm(m, *[(i, i + 5, i + 2) for i in t])[n:])
    for i, j in zip(t, js):
        hh[i + 4], hh[j] = hh[j], hh[i + 4]
    return aa, tuple(hh), ss


def lr(data, p):
    a, _, s = data
    aa = inv(a)
    b = [list(reduce_word(inverse(p[aa[i]]) + p[i] + p[s[i]])) for i in range(len(a))]
    return [b[j] for j in s], [list(reduce_word(x + y)) for x, y in zip(p, b)]


def check_free(old, js, pi, new):
    n = len(old[0])
    p = [[i + 1] for i in range(n)]
    l, r = lr(old, p)
    for i, j in enumerate(js):
        d = l[j]
        b = l[js[pi[i]]]
        p.extend([inverse(b) * 2, b, b, d, b, inverse(b) + inverse(d)])
    ll, rr = lr(new, p)
    assert ll[:n] == l and rr[:n] == r
    for i, j in enumerate(js):
        assert ll[n + 6 * i + 4] == l[j]
    for j, v in enumerate(new[1]):
        if j >= n and (j - n) % 6 == 4:
            i = js[(j - n) // 6]
            assert v == old[1][i]
            continue
        if j >= n or j in js:
            assert not reduce_word(ll[j] + rr[v])
        else:
            assert v == old[1][j]


def products(data):
    a, h, s = data
    x = mul(s, a, inv(s))
    y = mul(inv(s), h, s)
    assert len(parts(x, a, h, y)) == 1
    assert len(parts(x, h)) == cycles(mul(x, h)) == cycles(mul(h, x)) == cycles(s)
    assert cycles(a) + cycles(h) == len(a) + cycles(s)
    return mul(x, a, h, y), cycles(mul(x, h, a, y)), cycles(mul(x, y, a, h))


def check(old, js, pi):
    n = len(old[0])
    k = len(pi)
    u = [inv(old[2])[j] for j in js]
    assert all(old[1][j] == old[2][j] for j in js)
    rho = list(range(n))
    for i, j in enumerate(u):
        rho[j] = u[pi[i]]
    new = extend(old, js, pi)
    check_free(old, js, pi, new)
    L, first, second = products(old)
    actual, b, c = products(new)
    ret = mul(L, inv(rho))
    assert cycles(actual) == k + cycles(pi) + cycles(ret)
    for i in range(n):
        v = actual[i]
        while v >= n:
            v = actual[v]
        assert ret[i] == v
    if pi == perm(k):
        assert (first, second) == (b, c)
        assert cycles(actual) == cycles(L) + 2 * k
    assert (cycles(actual) == cycles(new[2])) == (
        cycles(ret) - cycles(L) == k - cycles(pi)
    )
    return new


if __name__ == "__main__":
    cases = []
    for k in range(1, 7):
        old = chain(k)
        js = list(range(2, len(old[0]), 3))
        assert cycles(products(old)[0]) == k + 1
        for pi in permutations(range(k)):
            new = check(old, js, pi)
            if cycles(products(new)[0]) == 3 * k + 1:
                a, h, s = new
                cases.append(four(a, mul(h, inv(s)), s))
        again = check(old, js, perm(k))
        check(again, [3 * k + 3 + 6 * i for i in range(k)], perm(k))
    old = (perm(7, (1, 2, 4)), perm(7, (2, 3), (5, 6)), perm(7, (1, 2, 3), (4, 5, 6)))
    new = extend(old, [0, 2, 3, 6], (2, 3, 1, 0))
    check_free(old, [0, 2, 3, 6], (2, 3, 1, 0), new)
    group_check(cases)
    print(
        f"Verified free substitutions, first returns, both products and {len(cases)} original GAP groups."
    )
