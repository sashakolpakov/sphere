"""Check the two conjugations in the mother, including the labelled matching embedding."""

from random import Random

from verify_five_directed_returns import parts
from verify_one_relator_chains import reduce_word
from verify_three_layer_character_defects import rank
from verify_uniform_eight_cycle import (
    cycles,
    eliminate,
    inv,
    inverse,
    mul,
    perm,
    transitive,
)


def turns(c, v, w):
    n = len(c)
    r = mul(v, w, inv(v))
    s = mul(inv(w), c, v, inv(c), w)

    # Each end has three ports in the order in the note, reversed at targets.
    def end(j, i, t):
        return (n * j + i) * 3 + t

    def a(i, t):
        return end(0, i, t)

    def b(i, t):
        return end(1, i, t)

    def f(i, t):
        return end(2, i, t)

    def g(i, t):
        return end(3, i, t)

    links = []
    for i in range(n):
        j = inv(c)[w[i]]
        links.extend(
            [
                (f(i, 0), b(w[i], 0)),
                (a(w[i], 0), a(i, 1)),
                (b(i, 1), g(i, 0)),
                (f(i, 1), b(j, 2)),
                (a(j, 2), f(s[i], 2)),
                (g(s[i], 2), g(i, 1)),
            ]
        )
    t = perm(12 * n, *links)
    rot = perm(
        12 * n,
        *(
            tuple(end(j, i, p) for p in ((0, 1, 2) if j % 2 else (0, 2, 1)))
            for i in range(n)
            for j in range(4)
        ),
    )
    score = cycles(r) + cycles(s) + cycles(mul(r, inv(c))) + cycles(mul(c, s))
    assert len(parts(t, rot)) == len(parts(c, r, s))
    assert cycles(mul(rot, t)) == score
    # Contract the three specified links per name and trace every surviving port.
    deleted = {z for j, e in enumerate(links) if j % 6 in (0, 2, 4) for z in e}
    u = mul(c, r, inv(c))
    for i in range(n):
        j = inv(mul(c, v))[i]
        seq = [a(j, 1), a(j, 0), f(inv(w)[i], 1), g(i, 1), g(i, 2), b(i, 2)]
        for j, z in zip(seq, seq[1:] + seq[:1]):
            j = rot[j]
            while j in deleted:
                j = rot[t[j]]
            assert j == z
        assert t[seq[0]] == a(inv(mul(c, v))[u[i]], 0)
        assert t[seq[2]] == b(inv(c)[i], 2)
        assert t[seq[3]] == g(s[i], 2)
    return score


def basis(v):
    x = [[] for _ in v]
    k = 0
    for i, j in enumerate(v):
        if i < j:
            k += 1
            x[i], x[j] = [k], [-k]
    return x


def theta(p, v, x):
    j = mul(p, v, p, v, p)
    y = [reduce_word(x[p[i]] + x[p[v[p[i]]]]) for i in range(len(j))]
    assert y == [reduce_word(x[p[i]] + inverse(x[p[j[i]]])) for i in range(len(j))]
    return j, y


def check(d, r, q, v):
    n = len(d)
    c = mul(r, q, inv(d))
    s = mul(r, q, r)
    w = mul(v, r, v)
    x = basis(v)
    j, mid = theta(r, v, x)
    z, out = theta(q, j, mid)
    assert z == mul(inv(d), v, d)
    assert mul(inv(w), c, v, inv(c), w) == s
    score = turns(c, v, w)
    assert score == cycles(r) + cycles(q) + cycles(mul(d, r)) + cycles(mul(d, q))
    if transitive(d, r, q):
        tree = sum(len(parts(d, p)) for p in (r, q)) == cycles(d) + 1
        plane = all(
            cycles(d) + cycles(p) + cycles(mul(d, p)) == n + 2 * len(parts(d, p))
            for p in (r, q)
        )
        assert (score == 2 * n + 2) == (tree and plane)
    y = [reduce_word(x[i] + inverse(x[w[i]])) for i in range(n)]
    for i, t in enumerate(mul(r, s, w)):
        assert d[t] == inv(c)[w[i]]
        assert out[t] == reduce_word(inverse(y[i]) + y[s[i]])
    rows = [out[i] + inverse(x[d[i]]) for i in range(n)]
    if j == z == v:
        projections = [x[i] + inverse(x[d[i]]) for i in range(n)]
        for p in (r, q):
            u = mul(p, v)
            assert mul(u, u, u) == perm(n)
            for o in parts(u):
                projections.append([a for i in o for a in x[i]])
        assert rank(projections) == rank(rows) == rank(projections + rows)
    return rows, score


def embed(y, z, b):
    m = len(z)
    assert mul(b, y, b) == mul(z, b, inv(z))
    x = basis(b)
    j, _ = theta(y, b, x)
    ends = [i for i in range(m) if i < j[i]]
    n = m + len(ends)

    def extend(p):
        return p + tuple(range(m, n))

    q = perm(n, *((i, m + k) for k, i in enumerate(ends)))
    rows, score = check(extend(mul(inv(z), y)), extend(y), q, extend(b))
    assert score - 2 * n == cycles(y) + cycles(z) + cycles(mul(y, z)) - m
    for i in range(m):
        step = y[z[i]]
        assert reduce_word(rows[step]) == reduce_word(
            x[z[i]] + inverse(x[z[b[i]]]) + inverse(x[i])
        )
    assert all(not row for row in rows[m:])
    return rows


if __name__ == "__main__":
    rng = Random(33201)
    for n in range(1, 19):

        def random_permutation(n=n):
            return tuple(rng.sample(range(n), n))

        for _ in range(8):
            c, v, w = [random_permutation() for _ in range(3)]
            turns(c, v, w)
            b = perm(n, *zip(v[::2], v[1::2]))
            embed(mul(b, w, b, inv(w), b), w, b)
    r = perm(6, (3, 1), (4, 5), (2, 0))
    v = perm(6, (0, 3), (1, 4), (2, 5))
    d = perm(6, (0, 1, 2), (3, 4, 5))
    assert cycles(mul(r, d)) == 3 and transitive(r, d)
    rows = embed(r, mul(r, inv(d)), v)
    eliminate(rows, 3)
    for h in range(1, 7):
        n = 6 * h
        v = perm(n, *((i, i + n // 2) for i in range(n // 2)))

        def cubic(n=n, v=v):
            t = rng.sample(range(n // 2), n // 2)
            signs = [rng.choice((i, v[i])) for i in t]
            return perm(
                n,
                *(
                    (v[j], signs[i + 1 if i % 3 != 2 else i - 2])
                    for i, j in enumerate(signs)
                ),
            )

        for _ in range(5):
            d = [rng.choice((i, v[i])) for i in rng.sample(range(n // 2), n // 2)]
            check(tuple(d + [v[i] for i in d]), cubic(), cubic(), v)
    print(
        "144 turn checks and embeddings, a passing triple and 30 paired character calculations verified."
    )
