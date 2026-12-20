"""Certify the modular three-phase reductions and their rank consequences."""

from collections import Counter
from itertools import product
from random import Random

from verify_residue_complements import cycles, inv, mul


def add(t):
    return tuple((i + t) % 3 for i in range(3))


def vert(*branches, rev=False):
    n = 3 - len(branches)
    out = []
    for i, t in product(range(n), range(3)):
        while True:
            j = (i + (1 if (t == 0) == rev else -1)) % 3
            if j < n:
                break
            i = j
            t = branches[j - n][t]
        out.append(3 * j + t)
    return tuple(out)


def join(a, b):
    res = []
    for l in range(6):
        left = l < 3
        i = l
        while True:
            if left:
                j = a[i]
                if j < 3:
                    break
            else:
                j = b[i]
                if j >= 3:
                    break
            left = not left
            i = (j + 3) % 6
        res.append(j)
    return tuple(res)


def shift(t):
    h = add(t)
    return tuple(3 + j for j in h) + h


def update(d, p, c):
    if p not in d or d[p] > c:
        d[p] = c


def branch(p):
    return tuple((p[(i + 1) % 3] + 1) % 3 for i in range(3))


def arm_tables():
    s = {add(1): 1}
    while True:
        old = s.copy()
        for a, x in old.items():
            update(s, branch(a), 1 + x)
            for b, y in old.items():
                update(s, branch(vert(a, b)), x + y)
        if s == old:
            return s


def k(a):
    return sum(j >= 3 for j in a[:3])


def edge_tables(s):
    links = {shift(1): 0}
    while True:
        old = links.copy()
        for a, x in old.items():
            update(links, join(a, shift(1)), x + 1)
            for b, y in s.items():
                for flip in (False, True):
                    update(links, join(join(a, vert(b, rev=flip)), shift(1)), x + y)
        if links == old:
            return links


# On one port the cyclic order is in1,out0,in2,out2,in0,out1.
INS = (4, 0, 2)
OUTS = (1, 5, 3)


def sides(a):
    sides = [{}, {}]
    for i, j in enumerate(a):
        s, t = divmod(i, 3)
        v, w = divmod(j, 3)
        sides[s][OUTS[t]] = (v, INS[w])
        sides[v][INS[w]] = (s, OUTS[t])
    return sides


def reduction(side, i):
    left = list(range(6))
    while left:
        for j, u in enumerate(left):
            if side[u] == (i, left[j - 1]):
                v = left[j - 1]
                left.remove(u)
                left.remove(v)
                break
        else:
            break
    assert all(side[t][0] != i for t in left)
    return left


def certificate():
    s = arm_tables()
    assert s == {add(1): 1, add(0): 2, add(2): 3, (1, 0, 2): 4, (2, 1, 0): 4}
    links = edge_tables(s)
    assert Counter(map(k, links)) == {0: 25, 1: 225, 2: 72, 3: 3}
    assert [max(w for a, w in links.items() if k(a) == t) for t in range(4)] == [
        9,
        8,
        6,
        2,
    ]
    for a in links:
        assert sorted(a) == list(range(6))
        assert tuple((a[(i + 3) % 6] + 3) % 6 for i in range(6)) in links
        ss = sides(a)
        x, y = [reduction(t, i) for i, t in enumerate(ss)]
        assert len(x) == len(y) == 2 * k(a)
        if x:
            v = [y.index(ss[0][j][1]) for j in x]
            assert all((j + t - v[0]) % len(x) == 0 for j, t in enumerate(v))
    return links


def perm_cycles(mapping):
    seen = set()
    for i in mapping:
        if i in seen:
            continue
        c = []
        j = i
        while j not in seen:
            seen.add(j)
            c.append(j)
            j = mapping[j]
        assert j == i
        yield c


def count_components(*gg):
    n = len(gg[0])
    seen = set()
    count = 0
    for i in range(n):
        if i in seen:
            continue
        count += 1
        todo = [i]
        seen.add(i)
        for j in todo:
            for g in gg:
                if g[j] not in seen:
                    seen.add(g[j])
                    todo.append(g[j])
    return count


def rank(rows):
    basis = {}
    for row in rows:
        u = 0
        for j in row:
            u ^= 1 << (abs(j) - 1)
        while u:
            t = u.bit_length()
            if t in basis:
                u ^= basis[t]
            else:
                basis[t] = u
                break
    return len(basis)


def returns(mapping, cut):
    res = {}
    for i in cut:
        j = mapping[i]
        while j not in cut:
            j = mapping[j]
        res[i] = j
    return res


def diagram(r, links, rng):
    verts = 2 * r
    tips = list(range(3))
    tree = []
    for j in range(1, verts):
        u = tips.pop(rng.randrange(len(tips)))
        tree.append((u, 3 * j))
        tips.extend([3 * j + 1, 3 * j + 2])
    rng.shuffle(tips)
    extra = list(zip(tips[::2], tips[1::2], strict=True))
    return tree, extra, [(a, b, rng.choice(links)) for a, b in tree + extra]


def rotation(i, t):
    return 3 * (i // 3) + (i + (-1 if t == 0 else 1)) % 3


def test(graph, pure):
    _tree, extra, edge = graph
    q = len(extra)
    n = 2 * len(edge)
    move = {}
    labels = {}
    through = {}
    groups = {}
    for a, b, l in edge:
        j = extra.index((a, b)) + 1 if (a, b) in extra else 0
        for x, y in enumerate(l):
            u, t = divmod(x, 3)
            v, s = divmod(y, 3)
            i = (a, b)[u]
            d = (a, b)[v]
            src = 3 * i + t
            dst = 3 * rotation(d, s) + s
            move[src] = dst
            if j and u != v:
                labels[src] = j if u == 0 else -j
                through[src] = 3 * d + s
                groups.setdefault(i, []).append(src)
    assert len(move) == 3 * n
    orig = [tuple(labels[i] for i in c if i in labels) for c in perm_cycles(move)]
    if pure:
        assert sum(map(len, orig)) == 6 * q and all(
            len(c) == 3 for c in groups.values()
        )
        b = [0] * n
        for i, j, _ in edge:
            b[i] = j
            b[j] = i
        z = tuple(rotation(i, 1) for i in range(n))
        w = mul(b, z, b, z, b, inv(z))
        assert len(cycles(w)) == len(orig)
        by_dart = {i // 3: a for i, a in labels.items()}
        raw = []
        for c in cycles(w):
            row = []
            for i in c:
                for t in range(3):
                    j = rotation(i, t)
                    if j in by_dart:
                        row.append(by_dart[j])
                    i = b[j]
            raw.append(tuple(row))

        def canonical(rows):
            return sorted(
                min(w[j:] + w[:j] for j in range(len(w))) if w else () for w in rows
            )

        assert canonical(raw) == canonical(orig)
    if not through:
        return False
    slots = sorted(through)
    index = {x: i for i, x in enumerate(slots)}
    delta = {}
    for block in groups.values():
        a = sorted(block, key=lambda u: OUTS[u % 3])
        delta.update(zip(a, a[1:] + a[:1], strict=True))
    d = tuple(index[delta[x]] for x in slots)
    first = returns(move, through)
    phi = tuple(index[first[x]] for x in slots)

    # Name an incoming terminal by the next outgoing terminal in cyclic order.
    alpha = []
    for x in slots:
        y = through[x]
        i, t = divmod(y, 3)
        nxt = min(groups[i], key=lambda z: (OUTS[z % 3] - INS[t]) % 6)
        alpha.append(index[nxt])
    alpha = tuple(alpha)
    beta = mul(inv(d), alpha)
    pi = mul(phi, alpha)
    psi = mul(phi, beta)
    assert inv(alpha) == alpha and inv(beta) == beta
    assert psi == mul(pi, d)
    m = len(groups) // 2
    o = count_components(pi, d)
    c = lambda p: len(cycles(p))
    assert c(pi) + c(psi) + 2 * m == len(slots) + 2 * o
    if pure:
        assert c(pi) == c(psi) == 2 * q + 1 and o == 1
    if rank(orig) < q:
        return False
    assert q == m and count_components(pi, d, alpha) == o
    for g, a in [(pi, alpha), (psi, beta)]:
        assert c(g) + c(phi) == len(slots) // 2 + 2 * count_components(g, a)
    one = {x for i, bk in groups.items() if len(bk) == 1 for x in bk}
    if one:
        fc = returns(move, one)
        idx = {x: i for i, x in enumerate(sorted(one))}
        pair = tuple(idx[slots[alpha[index[x]]]] for x in sorted(one))
        ff = mul(tuple(idx[fc[x]] for x in sorted(one)), pair)
        assert c(ff) == count_components(ff, pair)
        assert c(mul(ff, pair)) == len(one) // 2 + c(ff)
    return True


if __name__ == "__main__":
    rng = Random(7642)
    links = certificate()
    total = 0
    for r in range(1, 13):
        for family in [
            [shift(1)],
            list(links),
            [a for a in links if k(a) == 1],
            [a for a in links if k(a) == 2],
        ]:
            for _ in range(90):
                total += test(diagram(r, family, rng), len(family) == 1)
    assert total > 30
    print(
        "Checked the 325 permutations and circuit identities, including",
        total,
        "binary passes.",
    )
