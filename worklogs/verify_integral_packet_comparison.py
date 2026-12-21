"""Four-colour six-packet integral example, rightmost-first point maps."""

from collections import Counter
from itertools import combinations, permutations

P = ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0))
phi = (0, 2, 1, 3)
D = ((1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0))
E = ((0, 2, 1), *D[1:])


def mul(p, q):
    return {i: p[j] for i, j in q.items()}


def inv(p):
    return {j: i for i, j in p.items()}


def orbits(*maps):
    unseen = set(maps[0])
    parts = []
    while unseen:
        x = unseen.pop()
        todo = [x]
        part = {x}
        while todo:
            x = todo.pop()
            for p in maps:
                y = p[x]
                if y in unseen:
                    unseen.remove(y)
                    part.add(y)
                    todo.append(y)
        parts.append(part)
    return sorted(parts, key=min)


def canonical(a, u, v):
    def walk(x):
        q = [x]
        seen = {x: 0}
        out = []
        for t in q:
            for p in (a, u, v):
                y = p[t]
                if y not in seen:
                    seen[y] = len(q)
                    q.append(y)
                out.append(seen[y])
        return out

    return min(walk(x) for x in v)


I = (0, 1, 2)
idx = range(4)


def start():
    return [P, P], [((0, l), (1, phi[l]), phi, D[l], E[l]) for l in idx]


def refine(t, Q):
    A, B = Q
    j = [t, len(A), len(A) + 1, len(A) + 2]
    U = A[t]
    A = A.copy()
    for i in idx:
        u = tuple(U[k] if k != i else U[0] for k in idx)
        if i == 0:
            A[t] = u
        else:
            A.append(u)

    def change(pair):
        p, l = pair
        return (j[l], l) if p == t else pair

    B = [(change(a), change(b), f, d, e) for a, b, f, d, e in B]
    for i in idx:
        for k in range(i):
            tr = tuple(i if h == k else k if h == i else h for h in idx)
            B.append(((j[i], k), (j[k], i), tr, I, I))
    return A, B


def actions(Q):
    A, B = Q
    v = {}
    ve = {}
    direction = {}
    for (p, l), (q, m), f, d, e in B:
        assert f[l] == m
        for i in idx:
            if i == l:
                continue
            for s in I:
                assert A[q][f[i]][d[s]] == e[A[p][i][s]]
        for s in I:
            for i, j, k, h in permutations(idx):
                if h != l:
                    continue
                if sum(a > b for a, b in combinations((i, j, k, h), 2)) % 2:
                    continue
                x = (p, s, i, j, k, l)
                for r, g in ((v, d), (ve, e)):
                    y = (q, g[s], f[j], f[i], f[k], m)
                    assert x not in r and y not in r
                    r[x] = y
                    r[y] = x
                direction[x] = 1
                direction[v[x]] = -1
    a = {(p, g, i, j, k, l): (p, g, j, k, i, l) for p, g, i, j, k, l in v}
    u = {(p, g, i, j, k, l): (p, g, j, i, l, k) for p, g, i, j, k, l in v}
    psi = {(p, g, i, j, k, l): (p, A[p][i][g], i, j, k, l) for p, g, i, j, k, l in v}

    def pull(w):
        return mul(inv(psi), mul(w, psi))

    aa, uu, vv = map(pull, (a, u, ve))
    assert mul(u, v) == mul(uu, vv) and mul(a, v) == mul(aa, vv)
    assert all(
        x[2:] == psi[x][2:]
        and v[x][2:] == vv[x][2:]
        and direction[x] == direction[psi[x]]
        for x in v
    )
    sig, kap = mul(u, v), mul(a, v)
    vertices = list(orbits(sig, kap))
    known = vertices[0].copy()
    fixed = []
    for _ in range(len(vertices) - 1):
        orbit = next(
            o
            for o in orbits(u, v)
            if all(v[x] == vv[x] for x in o) and o & known and o - known
        )
        fixed.append(orbit)
        known.update(next(o for o in vertices if o & (orbit - known)))
    assert len(known) == len(v)
    return (a, u, v), (aa, uu, vv), fixed


def certify(system, fixed):
    a, u, v = system
    assert len(orbits(a, u, v)) == 1
    sig = mul(u, v)
    ids = {}
    letters = orbits(u, v)
    for i, o in enumerate(letters, 1):
        if o in fixed:
            continue
        assert all(not o & f for f in fixed)
        x = min(o)
        while x not in ids:
            ids[x] = i
            ids[v[x]] = -i
            x = sig[x]
        assert x == min(o)
    assert len(ids) + sum(map(len, fixed)) == len(v)
    words = []
    for r in orbits(a, v):
        x = min(r)
        words.append([ids[t] for t in (x, a[x], a[a[x]]) if t in ids])
    assert len(letters) - len(fixed) == len(v) // 12 + 1
    return reduce(words)


def reduce(words):
    def red(w):
        a = []
        for t in w:
            if a and a[-1] == -t:
                a.pop()
            else:
                a.append(t)
        while a and a[0] == -a[-1]:
            a = a[1:-1]
        return a

    rem = {abs(x) for w in words for x in w}
    witness = []
    while True:
        words = [red(w) for w in words]
        h = next(
            (
                (w, x)
                for w in sorted(words, key=len)
                for x in w
                if w.count(x) + w.count(-x) == 1
            ),
            None,
        )
        if not h:
            break
        w, x = h
        rem.remove(abs(x))
        witness.append(x)
        r = w.index(x)
        neg = w[r + 1 :] + w[:r]
        sub = {x: [-t for t in neg[::-1]], -x: neg}
        words = [[z for y in w for z in sub.get(y, [y])] for w in words]
    assert not rem
    return witness


def first_return(system):
    a, u, v = system
    cotree = {}
    packet = {x: j for j, o in enumerate(orbits(a, u)) for x in o}
    parents = {i: i for i in packet.values()}

    def root(x):
        while parents[x] != x:
            x = parents[x]
        return x

    rank = 0
    for row in orbits(a, v):
        x = min(row)
        i = root(packet[x])
        j = root(packet[v[x]])
        if i != j:
            parents[i] = j
        else:
            rank += 1
            for t in (x, a[x], a[a[x]]):
                cotree[t] = rank
                cotree[v[t]] = -rank
    assert rank == len(v) // 12 + 1
    sig = mul(u, v)
    words = []
    for letter in orbits(u, v):
        x = min(letter)
        w = []
        while True:
            if x in cotree:
                w.append(cotree[x])
            x = sig[x]
            if x == min(letter):
                break
        words.append(w)
    assert {abs(i) for w in words for i in w} == set(range(1, rank + 1))
    return words


def quotient(system, other, tree):
    a, u, v = system
    mu = mul(other[2], v)
    parts = orbits(a, u, mu)
    row = orbits(a, v, mu)
    width = {x: len(S) // 12 for S in parts for x in S}
    cells = Counter(
        (*sorted((width[min(s)], width[v[min(s)]])), len(s) // 6) for s in row
    )
    assert all(len({x[:2] for x in S}) == len(S) // 3 for S in orbits(a, mu))
    sigma = mul(u, v)
    if len(v) == 72:
        assert len(parts) == 2 and cells == {(3, 3, 3): 4}
        assert len(orbits(u, v, mu)) == 10 and len(orbits(sigma, mu)) == 20
    else:
        assert Counter(len(S) // 12 for S in parts) == {3: 10, 2: 1, 1: 1}
        assert cells == {
            (3, 3, 3): 15,
            (3, 3, 2): 3,
            (3, 3, 1): 3,
            (2, 3, 2): 3,
            (2, 3, 1): 2,
            (1, 3, 1): 4,
        }
        assert len(orbits(u, v)) == 46 and len(orbits(u, v, mu)) == 35
        assert len(orbits(sigma, mu)) == 70
    print("packet widths", Counter(len(s) // 12 for s in parts), "row widths", cells)
    print(
        "letters",
        len(orbits(u, v)),
        "classes",
        len(orbits(u, v, mu)),
        "tree",
        len(tree),
        "oriented classes",
        len(orbits(sigma, mu)),
    )
    print("relative permutations", Counter(len(s) for s in orbits(mu)))


def run(Q, n, mirror):
    g, h, f = actions(Q)
    assert len(g[0]) == 12 * n
    assert len(f) == (3 if mirror else 12)
    if mirror:
        assert [min(s)[:4] for s in f] == [(0, 0, 0, 1), (0, 1, 1, 3), (0, 0, 2, 3)]
    print("packets", n, "tree representatives", [min(s)[:4] for s in f])
    for p in (g, h):
        a, u, v = p
        assert [len(o) for o in orbits(a, u)] == [12] * n
        assert [len(o) for o in orbits(a, v)] == [6] * (2 * n)
        assert all(len(o) == 2 for o in orbits(v))
        words = first_return(p)
        if mirror:
            print("first returns", words)
        print("cotree substitutions", reduce(words))
        print("letter substitutions", certify(p, f))
    quotient(g, h, f)
    assert canonical(*g) != canonical(*h)
    assert (canonical(*g) == canonical(inv(h[0]), h[1], h[2])) == mirror
    print("equivalent after reversal", mirror)


if __name__ == "__main__":
    for T in (D, E):
        monodromy = {tuple(T[0].index(t) for t in d) for d in T}
        while True:
            extra = {tuple(g[i] for i in h) for h in monodromy for g in monodromy}
            if extra <= monodromy:
                break
            monodromy.update(extra)
        assert monodromy == set(permutations(I))
    run(start(), 6, True)
    run(refine(2, refine(0, refine(0, start()))), 33, False)
