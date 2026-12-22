from itertools import permutations
from random import Random


def mul(*ps):
    r = ps[-1]
    for p in ps[-2::-1]:
        r = tuple(p[i] for i in r)
    return r


def inv(p):
    q = [0] * len(p)
    for i, a in enumerate(p):
        q[a] = i
    return tuple(q)


def cyc(p):
    q = set(range(len(p)))
    while q:
        i = q.pop()
        a = [i]
        j = p[i]
        while j != i:
            q.remove(j)
            a.append(j)
            j = p[j]
        yield tuple(a)


def c(p):
    return sum(1 for _ in cyc(p))


def ell(p):
    return len(p) - c(p)


def match(d, M):
    q = list(range(d))
    for a in M:
        for i, j in zip(a, a[1:] + a[:1]):
            q[i] = j
    return tuple(q)


def comps(*ps):
    q = set(range(len(ps[0])))
    while q:
        i = q.pop()
        a = [i]
        for j in a:
            for p in ps:
                k = p[j]
                if k in q:
                    a.append(k)
                    q.remove(k)
        yield a


def ncomp(*ps):
    return sum(1 for _ in comps(*ps))


def conj(x, y):
    return mul(x, y, inv(x))


def comm(a, b):
    return mul(conj(a, b), inv(b))


def test(layers, active):
    A, B = zip(*layers)
    d = len(A[0])
    blocks = [[] for _ in range(d)]
    h = {}
    words = []
    for t in reversed(range(len(A))):
        a, b = layers[t]
        for i in range(d):
            if active and i == a[i] == b[i]:
                continue
            ids = []
            for role in range(4):
                h[t, i, role] = idx = len(h)
                ids.append(idx)
            blocks[i].extend(ids)
            words.append(((t, i, 1), (t, a[i], 2), (t, a[b[i]], 3), (t, b[i], 0)))
    if not all(blocks):
        return
    m = len(words)
    slots = sorted((t, i) for t, i, r in h if r == 0)
    pos = {x: y for y, x in enumerate(slots)}
    a, b = (tuple(pos[t, U[t][i]] for t, i in slots) for U in (A, B))
    R = match(m, [[pos[t, j] for t, j in slots if j == i] for i in range(d)])
    Q = inv(a)
    P = mul(Q, R)
    assert ncomp(P, Q) == ncomp(*A)
    assert c(P) == c(mul(*A))
    assert c(Q) == m - sum(map(ell, A))
    assert c(b) == m - sum(map(ell, B))
    assert c(R) == d
    assert c(mul(inv(conj(b, Q)), P)) == c(mul(*(comm(x, y) for x, y in layers)))
    k = [(0, 1, 2), (1, 0, 2), (2, 1, 0), (1, 2, 0), (2, 0, 1), (0, 2, 1)]
    potentials = [k[(i + 1) % len(k)] for t, i in slots]
    labels = dif(potentials, a)
    assert dif(potentials, inv(P)) == labels
    for generator in (P, Q):
        for orbit in cyc(generator):
            assert mul(*(inv(labels[i]) for i in orbit)) == (0, 1, 2)
    assert cond(b, labels) == all(
        cond(v, dif([k[(i + 1) % len(k)] for i in range(d)], u)) for u, v in layers
    )

    R = match(4 * m, blocks)
    L = [0] * (4 * m)
    U = L.copy()
    for w in words:
        r, s, t, u = (h[a] for a in w)
        L[r], L[s], L[t], L[u] = s, r, u, t
        U[r], U[s], U[t], U[u] = u, t, s, r
    assert ncomp(R, L) == ncomp(*A)
    assert ncomp(R, U) == ncomp(*B, *(conj(a, b) for a, b in layers))
    assert c(mul(R, L)) == 2 * m - sum(map(ell, A)) + c(mul(*A))
    assert c(mul(R, U)) == 2 * m - 2 * sum(map(ell, B)) + c(
        mul(*(comm(a, b) for a, b in layers))
    )
    for (t, i, j), z in h.items():
        if j == 1:
            assert L[z] == h[t, A[t][i], 2]
            assert U[z] == h[t, B[t][i], 0]


def cond(p, w):
    return all(w[i] == w[j] for i, j in enumerate(p))


def dif(k, a):
    return tuple(mul(inv(k[i]), k[j]) for i, j in enumerate(a))


def triple(eta, xi, X, Y, E, rng):
    d = len(E)
    D = mul(eta, xi)
    beta = inv(eta)
    alpha = conj(beta, inv(xi))
    C = mul(inv(alpha), inv(beta))
    b2 = mul(beta, beta)
    a = (alpha, C, beta)
    b = (conj(mul(inv(alpha), beta), X), conj(b2, E), conj(beta, Y))
    layers = list(zip(a, b))
    assert (
        mul(*(comm(*p) for p in layers)) == tuple(range(d))
        if mul(conj(Y, eta), conj(X, xi)) == conj(E, D)
        else mul(*(comm(*p) for p in layers)) != tuple(range(d))
    )
    assert mul(comm(beta, b[2]), comm(alpha, b[0])) == mul(
        b2, conj(Y, eta), conj(X, xi), inv(b2), inv(C)
    )
    test(layers, False)
    test(layers, True)
    group = list(permutations(range(4)))
    k = [rng.choice(group) for _ in range(d)]
    v = [mul(inv(k[b2[i]]), k[beta[i]]) for i in range(d)]
    w = [mul(inv(k[beta[i]]), k[beta[xi[i]]]) for i in range(d)]
    for p, z in [(eta, v), (xi, w)]:
        for o in cyc(p):
            assert mul(*(z[i] for i in o)) == (0, 1, 2, 3)
    assert cond(Y, v) == cond(b[2], dif(k, beta))
    assert cond(X, w) == cond(b[0], dif(k, alpha))
    assert cond(E, [mul(i, j) for i, j in zip(v, w)]) == cond(b[1], dif(k, C))
    return ncomp(*b)


def xm(K, A):
    X = list(range(len(K)))
    for part in comps(K, A):
        j = next((i for i in part if K[i] == i), None)
        if j is None:
            j = part[0]
            M = mul(A, K)
            b = [j]
            while M[b[-1]] != j:
                b.append(M[b[-1]])
        else:
            b = [j]
            while A[b[-1]] != b[-1]:
                b.append(K[A[b[-1]]])
            b.reverse()
        for t, i in enumerate(b):
            X[i] = b[(t + 1) % len(b)]
    X = tuple(X)
    assert conj(X, K) == A
    assert ell(X) == len(X) // 2 + 1 - ncomp(K, A)
    assert ell(mul(A, K)) == 2 * ell(X)
    for o in cyc(mul(A, K)):
        assert {X[i] for i in o} == set(o)
    return X


def main():
    rng = Random(0)
    for d in range(2, 17):
        for _ in range(30):

            def p(d=d):
                return tuple(rng.sample(range(d), d))

            L = [(p(), p()) for _ in range(6)]
            test(L, False)
            test(L, True)
            triple(p(), p(), p(), p(), p(), rng)
            if d % 2:
                D = tuple((i + 1) % d for i in range(d))
                H = tuple(-i % d for i in range(d))
                K = mul(H, D)
                Z = p()
                X = xm(K, conj(Z, K))
                Y = xm(H, conj(Z, H))
                triple(H, K, X, Y, mul(Z, D), rng)
    for d in (3, 5, 7):
        K = tuple(-i % d for i in range(d))
        for X in permutations(range(d)):
            if ell(X) + ell(K) == d - ncomp(K, X):
                A = conj(X, K)
                assert ell(mul(A, K)) == 2 * ell(X)
                for o in cyc(mul(A, K)):
                    assert {X[i] for i in o} == set(o)
    # Concrete pass with disconnected b.
    d = 11
    H = tuple(-i % d for i in range(d))
    D = tuple((i + 1) % d for i in range(d))
    K = mul(H, D)
    E = match(d, ((2, 3), (4, 5), (7, 9), (8, 10)))
    Z = mul(E, tuple((i + 6) % d for i in range(d)))
    A = conj(Z, K)
    B = conj(Z, H)
    X = xm(K, A)
    Y = xm(H, B)
    assert ell(X) + ell(Y) + ell(E) == d - 1
    o = triple(H, K, X, Y, E, rng)
    u = (0, 0, 0, 1, 2, 0, -2, -1, 0, 0, 0)
    v = (0, 0, 3, 4, 3, 0, 0, -3, -4, -3, 0)
    for p, q, w in ((K, A, u), (H, B, v)):
        assert all(w[i] == -w[p[i]] == -w[q[i]] for i in range(d))
        assert len(set(map(abs, w))) == ncomp(p, q)
    remain = {1, 2, 3, 4}
    while remain:
        for i, j in enumerate(E):
            row = [t for t in (v[i], u[i], -u[j], -v[j]) if abs(t) in remain]
            while row and row[0] == -row[-1]:
                row = row[1:-1]
            if len(row) == 1:
                remain.remove(abs(row[0]))
                break
        else:
            raise AssertionError
    assert o > 1
    print("All direct checks passed, b has", o, "orbits in the 11-name example.")


if __name__ == "__main__":
    main()
