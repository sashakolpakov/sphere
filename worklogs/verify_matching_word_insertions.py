"""Test the matching action, deletions, and arbitrary simultaneous insertions."""

from random import Random

from verify_nielsen_permutation import (
    count,
    cycles,
    inverse,
    product,
    regina,
    returns,
    row_perm,
)


def perm(cs):
    p = {}
    for block in cs:
        for i, j in zip(block, block[1:] + block[:1]):
            assert i not in p
            p[i] = j
    return tuple(p[i] for i in range(len(p)))


def comm(t, v):
    return product(inverse(t), product(v, product(t, inverse(v))))


def place(p, after):
    blocks = []
    for block in cycles(p):
        row = []
        for j in block:
            row.append(j)
            row.extend(after.get(j, []))
        blocks.append(row)
    return perm(blocks)


def match_table(b):
    # x_i=2i, y_i=2i+1. L increases the numerical name by one.
    m = 2 * len(b)
    s = tuple(b[i - 1] for i in range(len(b)))
    r = perm(
        [[2 * s[i], m + 2 * b[i], m + 2 * i + 1, 2 * s[i] + 1] for i in range(len(b))]
    )
    tau, nu = returns(r, m)
    assert product(tau, nu) == product(nu, tau)
    assert count(r) + count(product(row_perm(product(nu, tau)), inverse(r))) == m + 2
    tr = []
    vr = []
    for i in range(m):
        tr.extend([[i, m + i, 3 * m + i], [2 * m + i, 4 * m + i]])
        vr.extend([[m + i, 2 * m + i, 6 * m + i], [i, 5 * m + i]])
    for i, j in enumerate(r):
        tr.append([5 * m + i, 7 * m + i])
        vr.append([3 * m + i, 7 * m + j])
    t, v = perm(tr), perm(vr)
    assert count(comm(t, v)) == m + 2
    return t, v, s, r


def cut(b, transversal):
    t, v, s, r = match_table(b)
    m = 2 * len(b)
    n = len(transversal)
    k = comm(t, v)
    central = [
        j
        for i in range(len(b))
        for j in (2 * s[i] + 1, 2 * m + 2 * i + 1, 5 * m + 2 * i, 4 * m + 2 * i)
    ]
    assert [k[i] for i in central] == central[1:] + central[:1]
    after = {2 * i + 1: [9 * m + h] for h, i in enumerate(transversal)}
    t = place(t, after)
    v = v + tuple(range(len(v), len(t)))
    c = comm(t, v)
    assert count(c) == m + 2 - n
    for h, i in enumerate(transversal):
        assert c[4 * m + 2 * b[i]] == 9 * m + h
    # Evaluate on a free basis indexed by pairs, using nonzero signed letters.
    z = {}
    for h, i in enumerate(transversal):
        z[i] = h + 1
        z[b[i]] = -(h + 1)
    values = {}
    si = inverse(s)
    for i in range(len(b)):
        values[2 * i] = [z[si[i]], z[i]]
        values[2 * i + 1] = [z[si[i]]]
        values[2 * i + m] = [-z[i]]
        values[2 * i + 1 + m] = [z[i]]
    words = {}
    for i in range(m):
        words[i] = words[5 * m + i] = values[i]
        words[m + i] = words[2 * m + i] = words[6 * m + i] = values[m + i]
    for i, j in enumerate(r):
        words[3 * m + i] = words[7 * m + j] = [-x for x in values[j][::-1]]
    for i in range(9 * m, len(t)):
        words[i] = []
    assert all(words[i] == words[v[i]] for i in range(len(t)))
    for block in cycles(t):
        assert not reduced([a for i in block for a in words[i]])
    return t, v, words


def reduced(word):
    s = []
    for x in word:
        if s and s[-1] == -x:
            s.pop()
        else:
            s.append(x)
    return s


def direct(t, v, lists, lam):
    m = len(t)
    newt = t + tuple(m + i for i in lam)
    newv = place(v, {j: [m + i for i in row] for j, row in lists.items()})
    return newt, newv


def predicted(t, v, lists, lam):
    m = len(t)
    s = len(lam)
    ti = inverse(t)
    ab = {}
    for j, row in lists.items():
        ab.setdefault(v[j], []).extend(m + s + i for i in reversed(row))
    for j, row in lists.items():
        ab.setdefault(v[ti[j]], []).extend(m + i for i in row)
    r = place(comm(t, v), ab)
    p = list(range(len(r)))
    for i, j in enumerate(lam):
        p[m + s + i] = m + j
        p[m + j] = m + s + i
    r = product(r, p)

    def collapse(i):
        h = m + lam[i - m] if i >= m else i
        x = r[h]
        if x >= m + s:
            x = r[x]
        assert x < m + s
        return x if x < m else m + inverse(lam)[x - m]

    result = tuple(collapse(i) for i in range(m + s))
    assert count(r) == count(result)
    return result


def positive_group(t, v):
    letters = cycles(v)
    ids = {i: j for j, block in enumerate(letters) for i in block}
    rows = [[ids[i] + 1 for i in block] for block in cycles(t)]
    return group(len(letters), rows)


def group(n, rows):
    g = regina.GroupPresentation(n)
    for row in rows:
        w = regina.GroupExpression()
        for i in row:
            w.addTermLast(abs(i) - 1, 1 if i > 0 else -1)
        g.addRelation(w)
    g.simplify()
    return g


def flip(w):
    return [-x for x in w[::-1]]


def potentials(b, tr, t, v, words):
    m = 2 * len(b)
    u, y, s, _ = match_table(b)
    z = [words[m + 2 * i + 1] for i in range(len(b))]
    dc = {2 * i: z[i] for i in range(len(b))}
    rc = {7 * m + 2 * i: flip(words[2 * i]) for i in range(len(b))}
    w = {}
    for c in cycles(comm(u, y)):
        label = [(dc | rc)[j] for j in c if j in dc or j in rc]
        assert len(label) <= 1
        for j in c:
            w[j] = label[0] if label else []
    for i in range(len(b)):
        a = z[b[i]]
        r0 = flip(words[2 * i])
        l = z[(b[i] - 1) % len(b)]
        k = z[(i - 1) % len(b)]
        j0 = z[b[(b[i] + 1) % len(b)]]
        assert [w[y[2 * i + j * m]] for j in range(9)] == [
            [],
            a,
            l,
            r0,
            flip(words[2 * s[b[i]]]),
            z[i],
            [],
            j0,
            z[i],
        ]
        assert [w[y[2 * i + 1 + j * m]] for j in range(9)] == [
            a,
            [],
            k,
            r0,
            flip(words[2 * s[i]]),
            [],
            z[i],
            j0,
            [],
        ]
    for h, i in enumerate(tr):
        w[9 * m + h] = z[b[i]]
    c = comm(t, v)
    assert sum(len({tuple(w[x]) for x in r}) > 1 for r in cycles(c)) == 1
    for i in range(len(t)):
        assert reduced(flip(w[v[i]]) + w[v[t[i]]]) == reduced(words[t[i]])
    return w


def check_words(t, v, w, words, loc, lam):
    ti = inverse(t)
    for block in cycles(lam):
        raw = [a for i in block for a in words[loc[i]]]
        walk = []
        for i in block:
            walk.extend(w[v[loc[i]]])
            walk.extend(flip(w[v[ti[loc[lam[i]]]]]))
        first = w[v[ti[loc[block[0]]]]]
        assert reduced(raw) == reduced(flip(first) + walk + first)


def main():
    rng = Random(510)
    for n in range(1, 13):
        for rep in range(5):
            p = rng.sample(range(2 * n), 2 * n)
            b = perm([p[j : j + 2] for j in range(0, len(p), 2)])
            tr = p[::2]
            t, v, words = cut(b, tr)
            w = potentials(b, tr, t, v, words)
            target = len(t) + 2 - 2 * count(v)
            g = positive_group(t, v)
            assert not g.countRelations() and g.countGenerators() == n
            lists = {4 * n + 2 * i + 1: [h] for h, i in enumerate(tr)}
            lam = tuple(range(n))
            tt, vv = direct(t, v, lists, lam)
            assert comm(tt, vv) == predicted(t, v, lists, lam)
            assert not positive_group(tt, vv).countGenerators()
            clock = tuple(range(1, len(b))) + (0,)
            assert count(comm(tt, vv)) - target - n == count(product(clock, b)) - n - 1
            # Include repeated visits and possibly shared predecessor positions.
            keys = [rng.randrange(len(t)) for _ in range(n)]
            s = 3 * n
            loc = [rng.choice(keys) for _ in range(s)]
            lists = {}
            for i in rng.sample(range(s), s):
                lists.setdefault(loc[i], []).append(i)
            lam = tuple(rng.sample(range(s), s))
            tt, vv = direct(t, v, lists, lam)
            assert comm(tt, vv) == predicted(t, v, lists, lam)
            assert count(comm(tt, vv)) <= target + s
            check_words(t, v, w, words, loc, lam)
            if not rep:
                g = positive_group(tt, vv)
                rows = [[a for i in c for a in words[loc[i]]] for c in cycles(lam)]
                z = group(n, rows)
                assert g.abelianisation() == z.abelianisation()
    print("Verified the matching, free evaluations and repeated word insertions.")


if __name__ == "__main__":
    main()
