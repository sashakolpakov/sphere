"""Verify the all-product exchange, including labels before eliminating generators."""

from random import Random

from verify_paired_period_six import inv, mul
from verify_period_six_wiring import (
    components,
    count,
    inverse,
    packet_table,
    reduce_word,
)


def connected(perms):
    n = len(perms[0])
    taken = set()
    todo = [0]
    while todo:
        i = todo.pop()
        if i not in taken:
            taken.add(i)
            todo.extend(p[i] for p in perms)
    return len(taken) == n


def check(x, y, z, l):
    n = len(x)
    p = inv(l)
    a = mul(z, x, inv(z))
    b = mul(l, y, p)
    e = mul(l, l, x, p)
    c = mul(y, z, inv(y))
    w = mul(a, inv(b), e, inv(c))
    q, pm, k, _, _ = packet_table(n, 0)
    # Each R packet joins +i with -p(i), each S joins +i with -i.
    ra, rb, rc, rd, re, rf = ([None] * n for _ in range(6))
    for i in range(n):
        j = 12 * i
        ra[i], rc[i], re[i] = j, j + 1, j + 5
        rb[p[i]], rd[p[i]], rf[p[i]] = j + 3, j + 4, j + 2
    s, t, word = {}, {}, {}
    plus = [(i + 1,) for i in range(n)]
    minus = [(n + i + 1,) for i in range(n)]
    for i in range(n):
        j = 12 * i + 6
        rnames = [rc[y[z[i]]], ra[i], re[l[i]], rd[p[y[p[z[i]]]]], rb[i], rf[p[i]]]
        outputs = [ra[z[i]], rc[y[i]], rd[p[y[i]]], re[z[i]], rb[x[i]], rf[x[i]]]
        for h in range(6):
            s[rnames[h]] = j + h
            t[j + h] = outputs[h]
        row = [(), plus[i], inverse(minus[i]), (), minus[i], inverse(plus[i])]
        word.update({j + h: row[h] for h in range(6)})
    sig = s | t
    assert sorted(sig.values()) == list(range(12 * n))
    assert all(pm[sig[i]] == sig[k[i]] for i in sig)
    assert connected([a, b, c, e]) == (len(set(components(q, sig).values())) == 1)
    first = {i: sig[sig[i]] for i in s}
    second = {i: q[sig[q[sig[i]]]] for i in s}
    for i in range(n):
        assert first[ra[i]] == rc[y[i]] and first[rb[i]] == rb[x[i]]
        assert first[rc[i]] == ra[inv(y)[i]]
        assert first[re[i]] == rd[p[y[p[i]]]]
        assert first[rf[i]] == rf[x[l[i]]]
        j = rc[i]
        for _ in range(4):
            j = second[j]
        assert j == rc[w[i]]
    assert count(first) == 2 * n + count(a) + count(e)
    assert count(second) == count(b) + count(c) + count(w)

    def read(i):
        parts = ()
        for _ in range(4):
            parts += word[i]
            i = q[pm[i]]
        return reduce_word(parts)

    for i, site in t.items():
        word[site] = read(i)
    for i in range(n):
        assert read(ra[z[i]]) == plus[i] + inverse(minus[i]) + plus[inv(y)[z[i]]]
        assert read(rb[i]) == minus[inv(x)[i]] + inverse(plus[inv(y)[l[i]]])

    # Use y_i as the only independent letters. Keep the last row unquotiented.
    yy = minus
    xx = [reduce_word(inverse(yy[p[i]]) + yy[inv(x)[p[i]]]) for i in range(n)]
    v = [reduce_word(xx[i] + inverse(xx[y[i]])) for i in range(n)]
    ww = [reduce_word(v[i] + inverse(v[z[i]])) for i in range(n)]
    u = [reduce_word(ww[i] + inverse(ww[x[i]])) for i in range(n)]
    for i in range(n):
        assert reduce_word(u[i] + ww[x[i]]) == ww[i]
        assert reduce_word(v[i] + xx[y[i]]) == xx[i]
        assert reduce_word(ww[i] + v[z[i]]) == v[i]
        assert reduce_word(xx[l[x[i]]]) == reduce_word(inverse(yy[x[i]]) + yy[i])
        rhs = xx[z[i]] + inverse(xx[y[z[i]]]) + xx[y[i]]
        assert reduce_word(ww[i]) == reduce_word(xx[i] + inverse(rhs))
        # Before using the final y equation, the E row compares consecutive defects.
        rhs_next = xx[z[x[i]]] + inverse(xx[y[z[x[i]]]]) + xx[y[x[i]]]
        assert reduce_word(u[i] + xx[x[i]] + xx[l[x[i]]]) == reduce_word(
            xx[i] + inverse(rhs) + rhs_next + inverse(yy[x[i]]) + yy[i]
        )
    if e == list(range(n)):
        assert l == inv(x)
        if all(mul(m, m) == e for m in (x, y, z)):
            assert mul(x, b, x) == y and mul(y, c, y) == z and mul(z, a, z) == x


def main():
    rng = Random(122)
    for n in range(1, 18):
        for _ in range(8):
            x, y, z, l = (rng.sample(range(n), n) for _ in range(4))
            check(x, y, z, l)
            check(x, y, z, inv(x))
            for m in (x, y, z):
                order = m[:]
                m[:] = range(n)
                for i, j in zip(order[::2], order[1::2]):
                    if rng.randrange(2):
                        m[i], m[j] = j, i
            check(x, y, z, x)
    print("All-product exchange, cycle words, components and labels verified.")


if __name__ == "__main__":
    main()
