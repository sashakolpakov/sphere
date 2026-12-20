"""Two plane turn systems and the three-column centralizer presentation.

The symbols R and x on individual slots represent r and d in the note.
The letter R as a dictionary is the rotation on the X side.
"""

from random import Random


def cyc(d):
    seen = set()
    out = []
    for i in d:
        if i in seen:
            continue
        j = i
        o = []
        while j not in seen:
            seen.add(j)
            o.append(j)
            j = d[j]
        assert j == i
        out.append(o)
    return out


def compose(*ps):
    out = list(range(len(ps[0])))
    for p in ps[::-1]:
        out = [p[i] for i in out]
    return out


def inv(p):
    return [p.index(i) for i in range(len(p))]


def reverse(w):
    return [-i for i in reversed(w)]


def canonical(w):
    return min(
        tuple(a[i:] + a[:i]) for a in [list(w), reverse(w)] for i in range(len(w))
    )


def reduced(w):
    stack = []
    for i in w:
        if stack and stack[-1] == -i:
            stack.pop()
        else:
            stack.append(i)
    while stack and stack[0] == -stack[-1]:
        stack = stack[1:-1]
    return canonical(stack) if stack else ()


def rank(rows):
    basis = {}
    for row in rows:
        h = 0
        for i in row:
            if abs(i) != 1:
                h ^= 1 << abs(i)
        while h:
            k = h.bit_length()
            if k not in basis:
                basis[k] = h
                break
            h ^= basis[k]
    return len(basis)


def peel(rows):
    alive = {abs(i) for row in rows for i in row if abs(i) != 1}
    while alive:
        for row in rows:
            current = [x for x in row if abs(x) in alive]
            if len(current) == 1:
                alive.remove(abs(current[0]))
                break
        else:
            return False
    return True


def base(p):
    m = len(p)
    n = 2 * m
    P = [2 * p[i // 2] + i % 2 for i in range(n)]
    Q = [(P[(i - 1) % n] - 1) % n for i in range(n)]
    A = [i ^ 1 for i in range(n)]
    B = [(((i - 1) % n ^ 1) + 1) % n for i in range(n)]
    assert all(P[A[i]] == A[P[i]] and B[Q[i]] == Q[B[i]] for i in range(n))
    X, Y, R = {}, {}, {}

    def add(M, u, v):
        assert u not in M and v not in M
        M[u] = v
        M[v] = u

    def rot(M, o, i, w):
        seq = [(o, i, v) for v in w]
        M.update(zip(seq, seq[1:] + seq[:1]))

    for i in range(n):
        add(X, ("u", i, "R"), ("c", i, "L"))
        add(X, ("c", i, "R"), ("v", i, "L"))
        add(Y, ("u", i, "A"), ("c", P[i], "A"))
        add(Y, ("c", i, "B"), ("v", Q[i], "B"))
        if i % 2 == 1:
            add(X, ("u", i, "x"), ("c", (i + 1) % n, "x"))
            add(X, ("v", i - 1, "x"), ("c", i, "x"))
            add(Y, ("c", (i + 1) % n, "x"), ("v", Q[(i + 1) % n], "x"))
            add(Y, ("u", i, "x"), ("c", P[i], "x"))
        if i < A[i]:
            for v in "c", "u":
                add(X, (v, i, "A"), (v, A[i], "A"))
                add(
                    Y,
                    (v, i, "L" if v == "c" else "R"),
                    (v, A[i], "L" if v == "c" else "R"),
                )
        if i < B[i]:
            for v in "c", "v":
                add(X, (v, i, "B"), (v, B[i], "B"))
                add(
                    Y,
                    (v, i, "R" if v == "c" else "L"),
                    (v, B[i], "R" if v == "c" else "L"),
                )
        rot(R, "c", i, "ARBxL" if i % 2 == 0 else "BRxAL")
        rot(R, "u", i, "xRA" if i % 2 else "AR")
        rot(R, "v", i, "BL" if i % 2 else "BLx")
    return X, Y, R


def face_tables(p, X, Y, R):
    """Check the oriented cycles including all the indicated insertion gaps."""
    m = len(p)
    q = [(i - 1) % m for i in p]
    pi = inv(p)

    def entry(symbol, i):
        column, row = {
            "a": ("c", 2 * i),
            "b": ("c", 2 * i + 1),
            "u": ("u", 2 * i),
            "U": ("u", 2 * i + 1),
            "v": ("v", 2 * i + 1),
            "V": ("v", 2 * i + 2),
        }[symbol[0]]
        return column, row % (2 * m), symbol[1]

    def face(*items):
        return [entry(name, i) for name, i in items]

    downx, upx, downy, upy = [], [], [], []
    xx, yy = [], []
    for i in range(m):
        xx.extend(
            [
                face(("uR", i), ("aA", i), ("bL", i), ("UA", i)),
                face(("vB", i), ("VL", i), ("aB", i + 1), ("bR", i)),
                face(("aR", i), ("Vx", i - 1), ("bA", i)),
                face(("UR", i), ("bB", i), ("ax", i + 1)),
            ]
        )
        yy.extend(
            [
                face(("uA", i), ("aL", p[i]), ("bA", p[i]), ("UR", i)),
                face(("VB", q[i]), ("aR", i + 1), ("bB", i), ("vL", q[i])),
                face(("aB", i + 1), ("Vx", q[i])),
                face(("UA", i), ("bx", p[i])),
            ]
        )
        upx.extend(face(("aL", i), ("uA", i), ("Ux", i)))
        upy.extend(face(("aA", i), ("uR", pi[i]), ("Ux", pi[i]), ("bR", i)))
        j = m - 1 - i
        downx.extend(face(("VB", j), ("vL", j), ("bx", j)))
        downy.extend(face(("bL", j), ("ax", j), ("VL", q[j - 1]), ("vB", q[j - 1])))
    xx.extend([upx, downx])
    yy.extend([upy, downy])
    for table, T, D in [(xx, R, X), (yy, {y: x for x, y in R.items()}, Y)]:
        assert len({x for w in table for x in w}) == sum(map(len, table)) == 20 * m
        assert all(T[D[x]] == y for w in table for x, y in zip(w, w[1:] + w[:1]))


def add_slot(R, k):
    y = (*k, "u")
    assert k in R and y not in R
    l = next(i for i in R if R[i] == k)
    R[y] = k
    R[l] = y
    return y


def test(p, s, t, r, l, ps, qs):
    m = len(p)
    n = 2 * m
    q = [(i - 1) % m for i in p]
    X, Y, R = base(p)
    face_tables(p, X, Y, R)

    def check():
        W = {v: k for k, v in R.items()}
        assert R.keys() == X.keys() == Y.keys()
        for M, T in [(X, R), (Y, W)]:
            ff = cyc({i: T[M[i]] for i in M})
            assert len(cyc(T)) == 3 * n
            assert len(ff) + 3 * n == len(M) // 2 + 2
            U = [next(iter(M))]
            seen = set()
            while U:
                i = U.pop()
                if i not in seen:
                    U.extend([M[i], T[i]])
                    seen.add(i)
            assert len(seen) == len(M)

    def words():
        w = []
        seen = set()
        for o in cyc({i: X[Y[i]] for i in X}):
            if o[0] in seen:
                continue
            a = []
            for i in o:
                a.extend([code(i), -code(Y[i])])
                seen.add(Y[i])
            w.append(canonical(a))
        return sorted(w)

    def code(v):
        return "cuv".index(v[0]) * n + v[1] + 1

    def add(M, u, v):
        assert u not in M and v not in M
        M[u] = v
        M[v] = u

    def a(i):
        return 2 * (i % m) + 1

    def b(i):
        return a(i) + 1

    def u(i):
        return a(i) + n

    def v(i):
        return b(i) + 2 * n

    def up(i):
        return b(i) + n

    def vp(i):
        return a(i + 1) + 2 * n

    # Give the U's independent names outside the original range.
    def U(i):
        return [3 * n + 1 + i]

    def g(i):
        return [-a(i), b(i)]

    def f(i):
        return [-b(i), a(i + 1)]

    def Z(i):
        return U(i) + g(i) + f(i)

    subs = {}
    target = []
    for i in range(m):
        subs[a(i)] = [a(i)]
        subs[b(i)] = [b(i)]
        subs[u(i)] = [a(i)] + reverse(U(i))
        subs[up(i)] = [b(i)] + reverse(U(i))
        subs[v(q[i])] = [b(q[i])] + Z(i)
        subs[vp(q[i])] = [a(p[i])] + Z(i)
        target.append(U(i) + g(i) + reverse(U(i)) + reverse(g(p[i])))
        target.append(Z(i) + f(i) + reverse(Z(i)) + reverse(f(q[i])))

    def substitute(word):
        return reduced(
            [y for x in word for y in (subs[x] if x > 0 else reverse(subs[-x]))]
        )

    expected = []
    for i in range(m):
        expected.extend(
            [
                [-u(i), a(i), -b(i), up(i)],
                [-u(i), up(i), -b(p[i]), a(p[i])],
                [-v(i), b(i), -a(i + 1), vp(i)],
                [-v(q[i]), vp(q[i]), -a(i + 1), b(i)],
                [-up(i), a(i + 1), -vp(q[i]), b(p[i])],
            ]
        )
    check()
    assert sorted(map(canonical, expected)) == words(), (
        sorted(map(canonical, expected)),
        words(),
    )

    def insert(o, i, k):
        return add_slot(R, (o, i % n, k))

    for z, d, flags in [("p", p, ps), ("q", q, qs)]:
        for o, flag in zip(cyc(dict(enumerate(d))), flags):
            if flag:
                i = o[0]
                if z == "p":
                    x = insert("c", 2 * i, "A")
                    y = insert("c", 2 * i + 1, "L")
                else:
                    x = insert("c", 2 * i + 1, "R")
                    y = insert("c", 2 * i + 2, "B")
                add(X, x, y)
                add(Y, x, y)
                expected.append([-code(x), code(y)])
                target.append(g(i) if z == "p" else f(i))
            else:
                aa = {}
                bb = {}
                for i in o:
                    if z == "p":
                        aa[i] = insert("u", 2 * i, "R")
                        bb[i] = insert("c", 2 * i, "A")
                    else:
                        aa[i] = insert("v", 2 * i + 1, "B")
                        bb[i] = insert("c", 2 * i + 1, "R")
                    add(X, aa[i], bb[i])
                for i in o:
                    j = d[i]
                    if z == "p":
                        add(Y, aa[i], bb[j])
                    else:
                        add(Y, aa[j], bb[i])
                target.append(
                    [x for i in reversed(o) for x in (U(i) if z == "p" else Z(i))]
                )
                oo = list(reversed(o)) if z == "p" else o
                expected.append([x for i in oo for x in [-code(aa[i]), code(bb[i])]])
    check()
    assert sorted(map(canonical, expected)) == words()
    aa = [insert("c", 2 * i, "L") for i in range(m)]
    uu = [insert("u", 2 * i, "A") for i in range(m)]
    vv = [insert("v", 2 * i + 1, "L") for i in range(m)]
    bb = [insert("c", 2 * i + 1, "x") for i in range(m)]
    for i in range(m):
        add(X, uu[i], aa[s[i]])
        add(Y, aa[t[i]], vv[q[i]])
        add(X, vv[i], bb[r[i]])
        add(Y, bb[i], uu[inv(p)[l[i]]])
    check()
    alp = compose(inv(t), s)
    K = compose(inv(p), l, r, q, alp)
    C = [(i + 1) % m for i in range(m)]
    beta = compose(C, inv(r), inv(l))
    aligned = K == list(range(m))
    assert aligned == (compose(p, alp, inv(p)) == beta)
    for o in cyc(dict(enumerate(K))):
        target.append(
            [
                x
                for i in o
                for x in U(i)
                + [-a(i), a(s[i])]
                + reverse(Z(alp[i]))
                + [-b(q[alp[i]]), b(r[q[alp[i]]])]
            ]
        )
        expected.append(
            [x for i in o for x in [-u(i), a(s[i]), -v(q[alp[i]]), b(r[q[alp[i]]])]]
        )
    raw = words()
    assert sorted(map(canonical, expected)) == raw
    assert 24 * m <= len(X) <= 28 * m
    # The diagonal after substitution is a conjugate of the A update
    # (up to reversal), so compare nonempty relators as sets.
    assert set(map(substitute, raw)) - {()} == set(map(reduced, target)) - {()}
    nr = rank(raw)
    assert nr == rank(target) + 3 * m
    assert 6 * m - 1 - nr >= m - len(cyc(dict(enumerate(K))))
    return nr == 6 * m - 1, target, U


def pre(m, rng):
    out = list(range(m))

    def rec(L):
        if not L:
            return
        K = [0] + [i for i in range(1, len(L)) if rng.randrange(3) == 0]
        for i, j in zip(K, K[1:] + K[:1]):
            out[L[i]] = L[j]
            rec(L[i + 1 : j or len(L)])

    rec(list(range(m)))
    return out


def main():
    rng = Random(14)
    total = 0
    for m in range(1, 31):
        for _ in range(10):
            p = list(range(m))
            rng.shuffle(p)
            test(
                p,
                *[pre(m, rng) for _ in range(4)],
                *[rng.choices([0, 1], k=m) for _ in range(2)],
            )
            total += 1

    # The full symmetric coset. Include a prefix, a random conjugator,
    # a missing pin and two pins. Check the remaining U products directly.
    full = 0
    for m in (1, 2, 3, 5, 8, 13, 21):
        I = list(range(m))
        C = I[1:] + [0]
        random_p = I.copy()
        rng.shuffle(random_p)
        for p in (pre(m, rng), random_p):
            q = compose(inv(C), p)
            cp = len(cyc(dict(enumerate(p))))
            cq = len(cyc(dict(enumerate(q))))
            for pinp, pinq in ((1, 0), (0, 1), (0, 0), (1, 1)):
                binary, rows, U = test(
                    p, I, I, I, C, [pinp] + [0] * (cp - 1), [pinq] + [0] * (cq - 1)
                )
                good = cp + cq == m + 1 and pinp + pinq == 1
                assert binary == good
                if good:
                    # After the single common g dies, all a,b vanish.
                    residual = [[x for x in w if abs(x) >= U(0)[0]] for w in rows]
                    residual = [reduced(w) for w in residual]
                    assert len({abs(x) for w in residual for x in w}) == m
                    assert peel(residual)
                full += 1
    # A nonidentity aligned pair. The permutation p changes the names
    # of equal-length orbits of alpha, respecting their phases.
    mixed = 0
    for m in (2, 6, 10, 16, 20, 28):
        I = list(range(m))
        C = I[1:] + [0]
        alpha = [i ^ 1 for i in I]
        for _ in range(6):
            pairs = list(range(m // 2))
            rng.shuffle(pairs)
            p = []
            for j in pairs:
                x = 2 * j + rng.randrange(2)
                p.extend([x, x ^ 1])
            assert compose(p, alpha, inv(p)) == alpha
            test(p, alpha, I, C, alpha, *[rng.choices([0, 1], k=m) for _ in range(2)])
            mixed += 1
    print(
        f"Checked {total} three-column systems, {full} full-coset cases and {mixed} aligned pair systems."
    )


if __name__ == "__main__":
    main()
