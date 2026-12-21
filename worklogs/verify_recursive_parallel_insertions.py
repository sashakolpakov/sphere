"""Check the core chains, square substitutions and recursive return insertions."""

from itertools import permutations
from random import Random

from verify_ternary_orders import inverse, multiply, orders, rows
from verify_transport_folds import blocks


def mul(*ps):
    w = ps[-1]
    for p in reversed(ps[:-1]):
        w = multiply(p, w)
    return tuple(w)


def cycle(r, c):
    p = list(range(r))
    for i, j in zip(c, c[1:] + c[:1]):
        p[i] = j
    return tuple(p)


def node(bit, *nodes):
    return tuple(t[0] for t in nodes), [bit] + [i for t in nodes for i in t[1]]


def tree(t, marked):
    leaf = (None, [])
    triple = node(1, leaf, leaf, leaf)
    tail = lambda i: triple if i in marked else leaf
    paths = []
    for i in range(t):
        if i:
            paths.append(node(0, leaf, triple, tail(i)))
        paths.append(node(0, leaf, leaf, leaf))
    while len(paths) > 1:
        paths[-3:] = [node(1, *paths[-3:])]
    return node(0, triple, tail(0), paths[0])


def NC(z, y, I):
    seen = set()
    for word in rows(z):
        d = {}
        for j, i in enumerate(word):
            d[i] = 2 * j
        arcs = []
        for i in word:
            if i not in I:
                continue
            seen.add(i)
            if y[i] not in d:
                return False
            a, b = sorted([d[i] + 1, d[y[i]]])
            for l, h in arcs:
                if (l < a < h) != (l < b < h):
                    return False
            arcs.append((a, b))
    return seen == set(I)


def check(p, q, k, phi, I, rng):
    t = len(p)
    R = cycle(t, list(range(t)))
    X = mul(k, p)
    A = mul(phi, q, k)
    P = mul(phi, p, inverse(phi))
    C = mul(inverse(p), q, phi, p)
    lam = mul(phi, p)
    F = mul(inverse(lam), X)
    D = mul(inverse(X), A)
    E = mul(inverse(X), P, X)
    assert mul(F, F) == mul(inverse(C), F, D, F, E)
    assert p == mul(F, E, inverse(F)) and q == mul(p, C, inverse(lam))
    assert phi == mul(lam, inverse(p)) and k == mul(X, inverse(p))
    c = lambda p: len(rows(p))
    counts = [c(mul(A, P)), c(P) + c(mul(R, A)), c(mul(R, X)) + c(C), c(mul(X, C))]
    marks = {p[i] for i in I}
    r = 4 * t + len(marks)
    a, b, cc, d = [], [], [], []
    for i in range(t):
        off = 4 * i + sum(j < i for j in marks)
        a.append(off)
        b.append(off + 1)
        cc.append(off + 2 + (i in marks))
        d.append(off + 3 + (i in marks))
    pi = list(range(r))
    U = list(range(r))
    V = list(range(r))
    T = cycle(r, list(range(r)))
    for i in range(t):
        pi[a[i]] = b[p[i]]
        pi[b[i]] = cc[phi[i]]
        pi[cc[i]] = d[k[i]]
        pi[d[i]] = a[q[i]]
        U[a[i]] = b[i]
        U[b[i]] = a[i]
        U[cc[i]] = cc[R[i]]
        V[a[i]] = cc[i]
        V[cc[i]] = d[i]
        V[d[i]] = a[i]
    for i in I:
        x = cc[p[i]]
        y = d[X[i]]
        o = x - 1
        pi = mul(pi, cycle(r, [x, y, o]))
        U = mul(cycle(r, [x, o]), U)
    shape, bits = tree(t, marks)
    _, _, _, _, rot, _, _, _ = orders(shape, bits, pi)
    assert tuple(U) == inverse(tuple(i // 2 for i in rot[::2]))
    assert tuple(V) == tuple(i // 2 for i in rot[1::2])
    obs = [c(pi), c(mul(U, pi)), c(mul(T, pi)), c(mul(V, pi))]
    assert obs[:3] == [counts[0] + len(I), counts[1], counts[2]]
    assert (obs[3] == counts[3] + len(I)) == NC(mul(C, X), mul(C, F), I)
    if NC(mul(C, X), mul(C, F), I):
        assert obs[0] + obs[1] <= 2 * t + 1 + len(I)
        assert obs[2] + obs[3] <= 2 * t + 1 + len(I)
    for i in marks:
        x = cc[i]
        o = x - 1
        y = pi.index(o)
        pi = mul(pi, cycle(r, [x, o, y]))
    assert all(
        pi[a[i]] == b[p[i]]
        and pi[b[i]] == cc[phi[i]]
        and pi[cc[i]] == d[k[i]]
        and pi[d[i]] == a[q[i]]
        for i in range(t)
    )
    # Label equations in S3. Set positive and negative hub pins to identity.
    G = list(permutations(range(3)))
    e = G[0]
    w = rng.choices(G, k=t)
    de = [w[inverse(phi)[i]] for i in range(t)]
    ga = [mul(w[q[i]], inverse(de[i])) for i in range(t)]
    al = [w[p[i]] for i in range(t)]
    be = [ga[k[i]] for i in range(t)]
    u = [w[p[F[i]]] for i in range(t)]
    hi = blocks(U)
    gi = blocks(mul(V, inverse(T)))
    hh = {hi[cc[0]]: e}
    gg = {gi[a[0]]: e}
    for i in range(t):
        hh[hi[a[i]]] = al[i]
        hh[hi[d[i]]] = ga[i]
        gg[gi[b[i]]] = be[i]
        gg[gi[d[i]]] = de[i]
        assert u[i] == de[X[i]]
        ok = mul(al[p[F[i]]], be[p[F[i]]]) == w[p[F[i]]]
        assert ok == (mul(u[i], u[F[i]]) == mul(u[E[i]], u[D[F[E[i]]]]))
    ev = [mul(hh[hi[i]], gg[gi[i]]) for i in range(r)]
    od = [mul(hh[hi[i]], gg[gi[T[i]]]) for i in range(r)]
    for i in range(t):
        assert ev[a[i]] == al[i] and ev[cc[i]] == be[i]
        assert ev[d[i]] == mul(ga[i], de[i])
        assert od[b[i]] == od[a[i]] == ev[b[i]] == mul(al[i], be[i])
        if i in marks:
            assert ev[cc[i] - 1] == od[cc[i] - 1] == ev[cc[i]]
    return obs


if __name__ == "__main__":
    rng = Random(171)
    for t in [1, 2, 3, 4, 7, 9]:
        ident = tuple(range(t))
        check(ident, ident, ident, ident, set(range(t)), rng)
        for _ in range(20):
            gen = lambda t=t: tuple(rng.sample(range(t), t))
            check(
                gen(),
                gen(),
                gen(),
                gen(),
                set(rng.sample(range(t), rng.randrange(t + 1))),
                rng,
            )
    print(
        "Verified both rotations, all four cycle counts, inverse construction, simultaneous pin rule, and S3 equations"
    )


def chronology(rng):
    # Arbitrary later moves allowed to use either an old x or an earlier o.
    for t in (4, 11, 23):
        root = tuple(rng.sample(range(t), t))
        pi = root
        branch = {i: None for i in range(t)}
        before = {}
        for o in range(t, t + 100):
            x, y = rng.sample(range(o), 2)
            pi = mul(tuple(pi) + (o,), cycle(o + 1, [x, y, o]))
            before[o] = (x, branch[x])
            branch[x] = branch[o] = o
        pending = set(before)
        while pending:
            ready = pending - {before[i][1] for i in pending}
            o = rng.choice(sorted(ready))
            pi = mul(pi, cycle(len(pi), [before[o][0], o]))
            pending.remove(o)
        for i in range(t):
            j = pi[i]
            while j >= t:
                j = pi[j]
            assert root[i] == j


if __name__ == "__main__":
    chronology(Random(71))
    print("Verified descendant-first recovery of arbitrary recursive insertions")


def mixed(rng):
    for n in [4, 9, 21]:
        pi = tuple(rng.sample(range(n), n))
        rot = [tuple(range(n))] + [tuple(rng.sample(range(n), n)) for j in range(3)]
        old = pi
        before = {}
        branch = {i: None for i in range(n)}
        for o in range(n, n + 40):
            x, y = rng.sample(range(o), 2)
            typ = rng.choice([0, 1])
            r = o + 1
            pi = tuple(pi) + (o,)
            rot = [tuple(w) + (o,) for w in rot]
            cut = cycle(r, [x, y])
            next_pi = mul(pi, cycle(r, [x, y, o] if typ == 0 else [y, o]))
            nxt = []
            for j, w in enumerate(rot):
                w1 = mul(cycle(r, [x, o]), w) if j in [1, 2] else w
                idx = int(j in [1, 2])
                before_move = mul(w, pi)
                after_move = mul(w1, next_pi)
                if typ == idx:
                    assert len(rows(after_move)) == len(rows(mul(before_move, cut))) - 1
                else:
                    swap = cycle(r, [x, o]) if idx == 1 else tuple(range(r))
                    assert mul(swap, after_move, swap) == mul(
                        before_move, cycle(r, [y, o])
                    )
                nxt.append(w1)
            pi = next_pi
            rot = nxt
            before[o] = (x, branch[x], typ)
            branch[x] = branch[o] = o
        pending = set(before)
        while pending:
            ready = pending - {before[i][1] for i in pending}
            o = rng.choice(sorted(ready))
            if before[o][2] == 0:
                pi = mul(pi, cycle(len(pi), [before[o][0], o]))
            pending.remove(o)
        for i in range(n):
            j = pi[i]
            while j >= n:
                j = pi[j]
            assert old[i] == j


if __name__ == "__main__":
    mixed(Random(173))
    print("Verified alternating substitutions, both readings and mixed recovery")
