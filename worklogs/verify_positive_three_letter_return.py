"""Run python3 -B worklogs/verify_positive_three_letter_return.py."""

from itertools import permutations

from verify_two_block_return_endomorphism import eliminate
from verify_uniform_eight_cycle import (
    cycles,
    cyclic,
    inv,
    inverse,
    lift,
    mul,
    numerical,
    perm,
    transitive,
    verify,
)


def orbits(*gens):
    unseen = set(gens[0])
    while unseen:
        queue = [min(unseen)]
        unseen.remove(queue[0])
        for i in queue:
            for g in gens:
                if g[i] in unseen:
                    queue.append(g[i])
                    unseen.remove(g[i])
        yield queue


def disjoint(P, Q):
    n, m = len(P), 4 * len(P)
    I = range(n)
    A, C = mul(P, P, inv(Q)), mul(Q, Q, inv(P))
    assert mul(P, P, inv(A), P) == mul(A, C)
    H = mul(Q, inv(P))
    assert mul(A, H) == P and mul(H, A, H, H) == C
    blocks = list(orbits(A, C))
    f = {i: 1 + block[0] for block in blocks for i in block}
    Y = [[-f[H[i]], f[i]] for i in I]
    X = [Y[P[i]] for i in I]
    pos = [[1 + i, 1 + inv(P)[i], 1 + inv(Q)[i]] for i in I]
    for row in pos:
        assert not cyclic([a for j in row for a in X[j - 1]])

    sigma = inv(A)
    for block in blocks[1:]:
        sigma = mul(perm(n, (0, block[0])), sigma)
    t = tuple(range(n, 3 * n)) + tuple(3 * n + j for j in sigma) + tuple(I)
    R = perm(m, *((n + i, 2 * n + P[i]) for i in I))
    S = perm(m, *((i, 3 * n + Q[i]) for i in I))
    p = mul(t, R, S)
    u, v, t2 = numerical(p, R, S)
    assert t == t2
    assert u == perm(m, *((3 * n + i, 2 * n + A[i]) for i in I))
    assert mul(inv(t), v, t) == perm(m, *((2 * n + i, 3 * n + C[i]) for i in I))
    y, z = lift(u, v, t)
    b = verify(p, R, S)
    k = mul(b, z)
    w = mul(inv(t), p)
    assert all(w[i] == 3 * n + Q[i] and w[n + i] == 2 * n + P[i] for i in I)
    assert b[:m] == tuple(2 * m + i for i in p)
    assert transitive(y, z)
    eq = cycles(A) + cycles(C) + cycles(mul(A, C)) == n + 2 * len(blocks)
    assert (cycles(y) + cycles(z) + cycles(mul(inv(y), z)) == 4 * m + 2) == eq

    # Substitute B_{P^2 i}=X_i, D_{Q^2 i}=X_i^-1 in the original words.
    x = [None] * m
    for i in I:
        x[2 * n + P[P[i]]] = [1 + i]
        x[3 * n + Q[Q[i]]] = [-1 - i]
    for j in range(2 * n):
        x[j] = inverse(x[w[j]])
    h = inv(p)
    for i in I:
        for j, expected in [(2 * n + P[i], pos[i]), (3 * n + Q[i], inverse(pos[i]))]:
            for a, row in [(j, expected), (w[j], inverse(expected))]:
                word = (
                    x[a] + x[p[a]] + inverse(x[p[S[a]]]) + inverse(x[h[R[a]]]) + x[h[a]]
                )
                assert cyclic(word) == cyclic(row)

    # Carry the same substitution through all the way to the square.
    r, t0 = mul(p, u, h), mul(h, v, p)
    g = (
        x
        + [inverse(x[h[j]]) + x[h[r[j]]] for j in range(m)]
        + [inverse(x[h[j]]) for j in range(m)]
        + [x[j] + inverse(x[t0[j]]) for j in range(m)]
    )
    letters = [g[j] for j in z]
    allowed = {tuple(cyclic(row)) for r in pos for row in [r, inverse(r)]}
    for i in range(4 * m):
        word = cyclic(letters[i] + letters[k[i]] + inverse(letters[z[i]]))
        assert not word or tuple(word) in allowed
    vals = [sum(1 if a > 0 else -1 for a in word) % 3 for word in letters]
    assert 1 in vals
    return k, y, z, vals, eq


def clock(y, z):
    d = len(y)
    f = y
    back = inv(z)
    while cycles(f) > 1:
        ids = {i: j for j, block in enumerate(orbits(f)) for i in block}
        i = next(i for i in range(d) if ids[i] != ids[back[i]])
        f = mul(perm(d, (i, f[back[i]])), f)
    for a in (y, z):
        assert cycles(a) + cycles(mul(f, inv(a))) == d + 1
    return f


def table(k, y, z, L):
    d = len(k)
    b, c = mul(k, inv(z)), mul(inv(y), k)
    assert mul(c, b) == k and mul(k, k) == mul(y, k, z)
    t = tuple(L) + tuple(range(2 * d, 3 * d)) + tuple(range(d, 2 * d))
    u = tuple(range(d, 2 * d)) + tuple(range(d)) + tuple(2 * d + j for j in L)
    p = tuple(d + j for j in b) + tuple(2 * d + j for j in c) + inv(k)
    return t, u, p


def voltage(k, y, z, L, vals, group, product, back):
    """Group elements are indices, identity 0. Products follow traversal."""
    d, h = len(k), len(group)
    assert all(product(vals[i], vals[k[i]]) == vals[z[i]] for i in range(d))
    t, u, p = table(k, y, z, L)
    labels = [vals[i] for i in inv(z)] + vals + [back(vals[i]) for i in inv(k)]
    for a in (p, mul(t, p), mul(u, p)):
        for row in orbits(a):
            g = 0
            for i in row:
                g = product(g, labels[i])
            assert g == 0

    def copies(a):
        return tuple(i * h + g for i in a for g in group)

    def twisted(a, letters):
        return tuple(
            h * j + product(g, letters[i]) for i, j in enumerate(a) for g in group
        )

    T, U, B = table(twisted(k, vals), copies(y), copies(z), copies(L))
    assert (T, U, B) == (copies(t), copies(u), twisted(p, labels))
    assert transitive(T, U, B)
    assert len(list(orbits(T, U))) == h
    for a, b in [(p, B), (mul(t, p), mul(T, B)), (mul(u, p), mul(U, B))]:
        assert sorted(map(len, orbits(b))) == sorted([len(r) for r in orbits(a)] * h)
    return T, U, B


def deck_groups(T, U, B):
    """Recover all colour and shore preserving automorphisms for h=3."""
    n = len(T)
    d = n // 9
    root = 2 * n // 3
    D = set()
    for target in range(root, n):
        f = {root: target}
        queue = [root]
        for i in queue:
            for a in (T, U, B):
                if a[i] not in f:
                    f[a[i]] = a[f[i]]
                    queue.append(a[i])
                elif f[a[i]] != a[f[i]]:
                    break
            else:
                continue
            break
        else:
            assert len(set(f.values())) == n
            D.add(tuple(f[i] for i in range(n)))
    deck = tuple(3 * (i // 3) + (i + 1) % 3 for i in range(n))
    assert deck in D and len(D) <= 3 * d
    groups = {
        frozenset([a, mul(a, a)]) for a in D if a[0] % 3 and mul(a, a, a) == perm(n)
    }
    assert 1 <= len(groups) <= len(D) // 3
    left = groups.copy()
    total = 0
    while left:
        J = next(iter(left))
        orbit = {frozenset(mul(a, b, inv(a)) for b in J) for a in D}
        normal = sum(all(mul(a, b, inv(a)) in J for b in J) for a in D)
        assert len(orbit) * normal == len(D)
        left -= orbit
        assert (3 * d) % normal == 0
        total += (3 * d) // normal
    assert total <= d


def pin_and_eliminate(T, U, B):
    # Contract the first three matchings, then a tree in the fourth.
    # Our sheet index is the site modulo 3.
    fixed = {0}
    pins = set()
    while len(fixed) < 3:
        i = next(i for i in B if i % 3 in fixed and B[i] % 3 not in fixed)
        pins.add(i)
        fixed.add(B[i] % 3)
    free = {i: j + 1 for j, i in enumerate(sorted(set(B) - pins))}
    rows = [
        [free[i] for i in row if i in free]
        for a in (B, mul(T, B), mul(U, B))
        for row in orbits(a)
    ]
    eliminate(rows, len(free))


def noncommuting():
    # A nonplanar test checks multiplication order independently of (2).
    group = list(permutations(range(3)))

    def prod(a, b):
        return group.index(mul(group[a], group[b]))

    def back(a):
        return group.index(inv(group[a]))

    a, b = 1, 2
    assert prod(a, b) != prod(b, a)
    vals = []
    while True:
        vals.append(a)
        a, b = b, prod(back(b), a)
        if (a, b) == (1, 2):
            break
    d = len(vals)
    k = perm(d, tuple(range(d)))
    voltage(k, mul(k, k), inv(k), k, vals, range(6), prod, back)


def direct(P, Q, h, phase, right):
    n = len(P)
    I = range(h * n)
    D = (inv(P), mul(inv(Q), P), Q)
    A, C = mul(P, P, inv(Q)), mul(Q, Q, inv(P))
    E = [mul(Q, a, inv(Q)) for a in D]
    assert mul(E[1], inv(E[0])) == A and mul(E[2], inv(E[1])) == C
    assert (mul(E[1], E[2]), E[2]) == (P, Q)
    assert transitive(A, C) and cycles(A) + cycles(C) + cycles(mul(A, C)) == n + 2

    def step(v, j):
        g, i = divmod(v, n)
        return n * right(g, i) + D[(phase(g) + j) % 3][i]

    M = [tuple(step(v, j) for v in I) for j in range(3)]
    assert transitive(*M)
    assert all(mul(a, a, a) == perm(n * h) for a in M)
    for g in range(h):
        ratios = [mul(M[j], inv(M[j - 1])) for j in range(3)]
        bank = [tuple(a[n * g + i] - n * g for i in range(n)) for a in ratios]
        assert transitive(*bank) and sum(map(cycles, bank)) == n + 2
    # Read once in each possible phase and reconstruct the D transports.
    for shift in range(3):
        root = next(i for i in I if phase(i // n) == shift)
        read = [M[(j - shift) % 3] for j in range(3)]
        psi = {root: 0}
        queue = [root]
        for v in queue:
            for a in read:
                if a[v] not in psi:
                    psi[a[v]] = (psi[v] + 1) % 3
                    queue.append(a[v])
                assert psi[a[v]] == (psi[v] + 1) % 3
        N = [tuple(read[(j - psi[v]) % 3][v] for v in I) for j in range(3)]
        assert transitive(*N)
        assert all(a[v] % n == D[j][v % n] for j, a in enumerate(N) for v in I)

    fixed, pins = {0}, set()
    while len(fixed) < h:
        v = next(i for i in I if i // n in fixed and M[0][i] // n not in fixed)
        pins.add(v)
        fixed.add(M[0][v] // n)
    free = {i: j + 1 for j, i in enumerate(sorted(set(I) - pins))}
    rows = []
    for v in I:
        a = M[-phase(v // n) % 3]
        row = [v, a[v], a[a[v]]]
        i = v % n
        assert [u % n for u in row] == [i, inv(P)[i], inv(Q)[i]]
        rows.append([free[u] for u in row if u in free])
    # Triviality after tree pinning also certifies that the group has
    # exactly h elements, since the labelled sheet action is transitive.
    eliminate(rows, len(free))


def binary_tetrahedral():
    # Q8 semidirect C3. A quaternion is its basis index 0,1,2,3
    # (one, i, j, k), plus 4 for a minus sign. The C3 generator
    # acts by i -> j -> k -> i. Multiply on the right by (-1,t),
    # (i,t), (j,t), (k,t), in that order of generator indices.
    rotation = (0, 2, 3, 1)

    def right(g, i):
        exp, q = divmod(g, 8)
        for _ in range(exp):
            i = rotation[i]
        negative = i == 0 or (q % 4 != 0 and rotation[q % 4] != i)
        return 8 * ((exp + 1) % 3) + (q ^ i ^ (4 if negative else 0))

    direct(
        perm(4, (0, 2), (1, 3)), perm(4, (0, 1), (2, 3)), 24, lambda g: g // 8, right
    )


def check():
    for n in (1, 2, 4, 5, 7):
        P = perm(n, tuple(range(n)))
        direct(P, mul(P, P), 3, lambda g: g, lambda g, _: (g + 1) % 3)
        k, y, z, vals, eq = disjoint(P, mul(P, P))
        assert eq
        L = clock(y, z)
        T, U, B = voltage(
            k, y, z, L, vals, range(3), lambda a, b: (a + b) % 3, lambda a: -a % 3
        )
        assert len(T) * 2 == 288 * n
        assert cycles(T) + cycles(U) + cycles(mul(U, inv(T))) == len(T) + 6
        deck_groups(T, U, B)
        if n <= 2:
            pin_and_eliminate(T, U, B)
    # Several joint orbits and a strict cycle inequality.
    assert disjoint(perm(4), perm(4))[-1]
    a = perm(5, (0, 1, 2, 3, 4))
    assert not disjoint(a, a)[-1]
    disjoint(a, perm(5, (0, 4), (1, 3, 2)))
    disjoint(perm(6, (0, 1, 2), (3, 4, 5)), perm(6, (0, 3), (1, 2, 5)))
    noncommuting()
    binary_tetrahedral()
    print("Verified disjoint supports, signed words, finite lifts and deck groups.")


if __name__ == "__main__":
    check()
