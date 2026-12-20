"""Verify the six-role transfer, including signed paths and inverse after renaming."""

from collections import Counter
from random import Random

from verify_modular_free_fibre import images
from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_reversing_the_poles import back, matching, times


def ids(*perms):
    n = len(perms[0])
    lab = [-1] * n
    for r in range(n):
        if lab[r] != -1:
            continue
        lab[r] = r
        todo = [r]
        for i in todo:
            for p in perms:
                if lab[p[i]] == -1:
                    lab[p[i]] = r
                    todo.append(p[i])
    return lab


def two(p, q):
    return tuple(p) + tuple(len(p) + j for j in q)


def rotations(poles, rows):
    # Each absolute index is one occurrence. Its sign selects the entry.
    u = sum(map(len, poles))
    assert sorted(abs(i) for r in rows for i in r) == list(range(1, u + 1))
    turns = matching(rows, u)
    pairs = tuple((i + u) % (2 * u) for i in range(2 * u))
    roots = [tuple(t - 1 for t in r) for r in poles]
    roots += [tuple(i + u - 1 for i in reversed(r)) for r in poles]
    lam = from_cycles(roots)
    assert len(set(ids(lam, turns))) == 1
    assert len(cycles(mul(turns, lam))) == u + 2 - len(roots)
    labels = {i: j for j, r in enumerate(poles, 1) for i in r}
    words = [tuple(labels[abs(t)] * (1 if t > 0 else -1) for t in r) for r in rows]
    entry = {abs(i) - 1 + (u if i < 0 else 0) for r in rows for i in r}
    out = []
    for r in roots:
        out.append(
            tuple(2 * i + j for i in r for j in ((0, 1) if i in entry else (1, 0)))
        )
    mu, p = [
        tuple(2 * i + j for i in perm for j in range(2)) for perm in (pairs, turns)
    ]
    read = tuple(
        labels[i % u + 1] * (1 if i < u else -1) for i in range(2 * u) for _ in range(2)
    )
    return p, from_cycles(out), mu, read, words


def path(p, lam):
    q = [0] * len(p)
    for c in cycles(lam):
        for i, j in zip(c[::2], c[1::2], strict=True):
            q[i], q[j] = j, i
    while True:
        v = ids(p, q)
        if len(set(v)) == 1:
            break
        i = next(i for i, j in enumerate(lam) if v[i] != v[j])
        j = lam[i]
        k, l = q[i], q[j]
        q[i], q[j], q[k], q[l] = j, i, l, k
        assert len(set(ids(p, q))) == len(set(v)) - 1
    j = q[0]
    q[0], q[j] = 0, j
    return tuple(q)


def roles(a, b, c, read):
    n = len(a)
    h = mul(a, c)
    d = tuple(range(n))
    x0 = tuple((i + 3 * n) % (6 * n) for i in range(6 * n))
    x1 = tuple(
        n * r + j
        for r, v in [(4, d), (5, d), (3, h), (2, inv(h)), (0, d), (1, d)]
        for j in v
    )
    x2 = tuple(n * r + j for r, v in enumerate([a, b, c, d, d, d]) for j in v)
    x = [x0, x1, x2]
    assert len(set(ids(*x))) == 1
    assert sum(i == j for i, j in enumerate(x2)) == 3 * n + 2
    assert all(i != x0[i] and i != x1[i] for i in range(6 * n))
    labs = [[() for _ in range(6 * n)] for _ in x]
    for i in range(n):
        t = 2 * n + i
        labs[1][t] = labs[2][t] = (read[i],)
        labs[1][x1[t]] = (-read[i],)
    for perm, f in zip(x, labs, strict=True):
        assert mul(perm, perm) == tuple(range(6 * n))
        assert all(f[j] == back(f[i]) for i, j in enumerate(perm))
    return x, labs


def canonical(w):
    v = times(w)
    while v and v[0] == -v[-1]:
        v = v[1:-1]
    return min((u[j:] + u[:j] for u in (v, back(v)) for j in range(len(v))), default=())


def returns(x, labs, words):
    n = len(x[0]) // 6
    # Traverse the rightmost factor of L first. Pure returns have identified
    # the inverse steps with the same labelled transpositions.
    steps = []
    for i in (2, 1, 0):
        steps.extend((i, (i - 1) % 3, (i + 1) % 3, (i - 1) % 3, i))
    traces = ["ACh", "BhHhA", "ChB", "HBCA", "HChAHB", "ABHC"]
    actual = Counter()
    long = mul(*images(x))
    for c in cycles(long):
        w = []
        j = c[0]
        for i in c:
            assert i == j
            trace = ""
            for t in steps:
                r = j // n
                if t == 1 and r in (2, 3):
                    trace += "h" if r == 2 else "H"
                if t == 2 and r < 3:
                    trace += "ABC"[r]
                w.extend(labs[t][j])
                j = x[t][j]
            assert trace == traces[i // n] and j == long[i] and j // n == i // n
            if i < n:
                assert j == i
        assert j == c[0]
        if canonical(w):
            assert c[0] // n == 1
            actual[canonical(w)] += 1
    assert actual == Counter(canonical(w) for w in words * 4 if canonical(w))


def inverse(x, rename, p, lam, mu):
    m = len(p)
    n = 2 * m
    y = [mul(rename, g, inv(rename)) for g in x]
    projected = [(3, 4, 5, 0, 1, 2), (4, 5, 3, 2, 0, 1), tuple(range(6))]
    valid = []
    for first in range(6):
        roles = {0: first}
        todo = [0]
        for i in todo:
            for perm, step in zip(y, projected, strict=True):
                j = perm[i]
                if j not in roles:
                    roles[j] = step[roles[i]]
                    todo.append(j)
                assert roles[j] == step[roles[i]]
        assert len(roles) == 6 * n
        if sum(roles[i] == 1 and y[2][i] == i for i in todo) == 2:
            valid.append(roles)
    [role] = valid
    section = {0: sorted(i for i in role if role[i] == 0)}
    assert section[0] == sorted(rename[:n])
    # Lift the tree away from the seam, starting at role 0.
    for r, t, s in [(0, 0, 3), (0, 1, 4), (4, 0, 1), (1, 1, 5), (5, 0, 2)]:
        section[s] = [y[t][i] for i in section[r]]
        assert set(section[s]) == set(rename[n * s : n * (s + 1)])
    a, b, c = [tuple(section[r].index(y[2][i]) for i in section[r]) for r in (0, 1, 2)]
    initial = next(i for i in range(n) if b[i] == i)
    layer = {initial: 1}
    todo = [initial]
    for i in todo:
        for j, l in ((a[i], 1 - layer[i]), (b[i], layer[i])):
            if j not in layer:
                layer[j] = l
                todo.append(j)
            assert layer[j] == l
    assert len(layer) == n
    L = [i for i in range(n) if layer[i] == 0]
    recover = tuple(L.index(section[0].index(rename[i])) for i in range(m))
    bb = tuple(L.index(b[i]) for i in L)
    mm = tuple(L.index(c[i]) for i in L)
    nn = tuple(L.index(a[c[a[i]]]) for i in L)
    for h, g in [(bb, p), (mm, mu), (mul(nn, mm), lam)]:
        assert mul(h, recover) == mul(recover, g)


def check(poles, rows, rng):
    p, lam, mu, read, words = rotations(poles, rows)
    q = path(p, lam)
    m = len(p)
    assert mul(mu, lam, mu) == inv(lam)
    assert len(cycles(mul(p, lam))) + len(cycles(mul(q, lam))) == m + 1
    a = tuple((i + m) % (2 * m) for i in range(2 * m))
    b, c = two(p, q), two(mu, mul(lam, mu))
    R, P = mul(a, b), mul(c, a, c)
    assert len(cycles(R)) == 1
    assert len(cycles(mul(R, P))) == m + 1
    assert len(set(ids(mul(R, P), P))) == 1
    x, labs = roles(a, b, c, read * 2)
    sz = Counter(ids(*x[:2]))
    assert sorted(sz.values()) == sorted([24 * len(w) for w in poles] * 2)
    returns(x, labs, words)
    inverse(x, tuple(rng.sample(range(12 * m), 12 * m)), p, lam, mu)


if __name__ == "__main__":
    rng = Random(582)
    samples = [
        ([(1,)], [(1,)]),
        ([(1, 2, 3)], [(1, 2, -3)]),
        ([(1, 2, 3), (4, 5, 6)], [(1, 2, 4), (3, 5, -6)]),
        ([(1, 2, 3), (4, 5, 6), (7, 8, 9)], [(1, 4, 7), (2, 5, 8), (3, -9, 6)]),
        (
            [(1, 2, 3), (4, 5, 6), (7, 8, 9), (10, 11, 12)],
            [(-1, 4, 7), (10, 8, 6), (2, 11, 9), (12, 3, 5)],
        ),
    ]
    for sample in samples:
        check(*sample, rng)
    print(
        "Signed rotations, matching tree, six paths, free return words and recovery checked"
    )
