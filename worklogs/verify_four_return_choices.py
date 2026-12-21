"""Check the common partition construction against literal four-return permutations."""

from itertools import permutations, product
from random import Random

from verify_recursive_parallel_insertions import NC, cycle, mul, rows
from verify_recursive_parallel_insertions import inverse as inv
from verify_ternary_cubic import prefix, rank
from verify_two_block_return_endomorphism import eliminate


def count(f):
    return len(rows(f))


def less(a, b):
    return count(a) + count(mul(b, inv(a))) == len(a) + count(b)


def chains(t):
    o = cycle(t, list(range(t)))
    ps = list(permutations(range(t)))
    pos = [p for p in ps if prefix(p, o)]
    for x, l in product(pos, repeat=2):
        d = mul(l, inv(x))
        for e0 in pos:
            if not less(e0, l):
                continue
            e = inv(e0)
            for f in ps:
                p = mul(f, e, inv(f))
                w = mul(d, p)
                c = mul(f, w, inv(f))
                if less(inv(c), x):
                    yield o, x, l, e, c, f, w, p, d


def systems(o, x, l, e, c, f, w, p, d):
    n = len(o)
    r = mul(x, inv(o), inv(x))
    k = mul(x, inv(p))
    phi = mul(x, inv(f), inv(p))
    q = mul(p, c, f, inv(x))
    assert mul(f, f) == mul(inv(c), f, d, f, e)
    assert mul(inv(mul(phi, p)), x) == f
    pi = list(range(4 * n))
    u = pi.copy()
    v = pi.copy()
    t = pi.copy()
    a, b, g, h = [], [], [], []
    for i in range(n):
        j = 4 * i
        a.append(4 * f[i])
        b.append(4 * p[f[i]] + 1)
        g.append(4 * p[i] + 2)
        h.append(4 * x[i] + 3)
        pi[j : j + 4] = [4 * p[i] + 1, 4 * phi[i] + 2, 4 * k[i] + 3, 4 * q[i]]
        u[j : j + 4] = [j + 1, j, 4 * r[i] + 2, j + 3]
        v[j : j + 4] = [j + 2, j + 1, j + 3, j]
        t[j : j + 4] = [j + 1, j + 2, j + 3, 4 * r[i]]
    delta = mul(x, inv(o))
    lists = [tuple(pi), mul(u, pi), mul(t, pi), mul(v, pi)]
    assert [count(z) for z in lists] == [
        count(mul(e, l)),
        count(e) + count(mul(l, inv(o))),
        count(c) + count(delta),
        count(mul(c, x)),
    ]
    for i in range(n):
        assert [z[a[i]] for z in lists] == [b[i], a[e[i]], g[f[i]], b[i]]
        assert [z[b[i]] for z in lists] == [
            g[inv(p)[x[i]]],
            g[inv(p)[delta[i]]],
            h[i],
            h[i],
        ]
        assert [z[g[i]] for z in lists] == [
            h[i],
            h[i],
            a[inv(f)[delta[i]]],
            a[inv(f)[x[i]]],
        ]
        assert [z[h[i]] for z in lists] == [a[e[w[i]]], b[w[i]], b[w[i]], g[c[f[i]]]]
    ew = mul(e, w)
    cf = mul(c, f)
    rules = [
        (mul(c, x), cf, [(g[i], h[i]) for i in range(n)]),
        (mul(e, l), mul(e, d, f), [(h[j], g[cf[j]]) for j in inv(ew)]),
        (mul(l, inv(o)), w, [(b[i], h[i]) for i in range(n)]),
        (mul(e, l), ew, [(b[i], h[i]) for i in range(n)]),
        (mul(c, x), mul(c, p), [(h[j], a[ew[j]]) for j in inv(cf)]),
    ]
    return lists, rules


def splits(lists, pairs):
    s = tuple(range(len(lists[0])))
    for i, j in pairs:
        s = mul(s, cycle(len(s), [i, j]))
    return all(count(mul(p, s)) == count(p) + len(pairs) for p in lists)


def together(lists, pairs):
    n = len(lists[0])
    lab = list(range(n))
    for x, y in pairs:
        i, j = lab[x], lab[y]
        lab = [i if k == j else k for k in lab]
    orders = []
    for p in lists:
        u = list(range(n))
        for c in rows(p):
            for v in {lab[j] for j in c}:
                group = [i for i in c if lab[i] == v]
                assert len(group) == lab.count(v)
                for i, j in zip(group, group[1:] + group[:1], strict=True):
                    u[j] = i
        orders.append(u)
        assert count(mul(p, u)) == count(p) + n - len(set(lab))
    assert orders[0] == orders[1]


def check(data, rng):
    n = len(data[0])
    lists, rules = systems(*data)
    moves = []
    for typ, (z, m, chords) in enumerate(rules):
        cover = lists[1:3] if typ == 2 else lists[::3]
        groups = [[i] for i in range(n)] + [range(n)]
        for _ in range(2):
            groups.append(rng.sample(range(n), rng.randrange(n + 1)))
        valid = []
        for s in groups:
            q = [chords[i] for i in s]
            legal = NC(z, m, set(s))
            assert legal == splits(cover, q)
            if legal:
                valid.append(q)
        moves.append(valid or [[]])
    for x, y in product(*moves[:2]):
        if x and y:
            together(lists[::3], x + y)


def witness():
    o = cycle(4, [0, 1, 2, 3])
    data = (
        o,
        cycle(4, [1, 2, 3]),
        o,
        cycle(4, [2, 3]),
        tuple(range(4)),
        (2, 3, 0, 1),
        tuple(range(4)),
        (1, 0, 2, 3),
        (1, 0, 2, 3),
    )
    _, _, _, e, _, f, w, _, _ = data
    lists, rules = systems(*data)
    eqs = [[i + 1, f[i] + 1, -w[f[i]] - 1, -e[i] - 1] for i in range(4)]
    combined = []
    for (z, m, chords), s in zip(rules[:2], ({1, 3}, {0, 3}), strict=True):
        assert s == {i for i in range(4) if NC(z, m, {i})}
        assert NC(z, m, s)
        assert rank(4, eqs + [[i + 1] for i in s]) == 3
        combined.extend(chords[i] for i in s)
    together(lists[::3], combined)
    eliminate(eqs + [[1], [2], [4]], 4)


def main():
    rng = Random(552)
    witness()
    for n in (1, 2, 3, 4, 5):
        for i, data in enumerate(chains(n)):
            check(data, rng)
            if i >= 200:
                break
    print("Five chord rules, joint partitions and four-letter witness verified")


if __name__ == "__main__":
    main()
