"""Variable positive windows, lifted hub words and half-turn nullity."""

from random import Random

from verify_two_hub_rotations import c, check_general, cyc, inv, mul, o, orbs, plane


def reduce(w):
    a = []
    for x in w:
        if a and a[-1] == -x:
            a.pop()
        else:
            a.append(x)
    return a


def powm(p, i, b):
    for _ in range(b):
        i = p[i]
    return i


def test(T, H, b):
    m = len(T)
    n = sum(b)
    slot = [(i, j) for i in range(m) for j in range(b[i])]
    d = {s: k for k, s in enumerate(slot)}
    start = [d[i, 0] for i in range(m)]
    S = tuple(d[i, j + 1] if j + 1 < b[i] else start[T[i]] for i, j in slot)
    F0 = tuple(d[i, (j + 1) % b[i]] for i, j in slot)
    P = tuple(d[inv(H)[i], j] for i, j in slot)
    F = mul(S, F0, inv(S))
    u = mul(S, S, inv(F0), P)
    tau = mul(u, inv(S))
    L = mul(inv(S), tau)
    v = mul(inv(S), F)
    Q = mul(H, inv(T), tuple(powm(H, i, b[i] - 1) for i in range(m)))
    U = mul(T, inv(Q))
    h = mul(T, inv(H))
    assert mul(L, F) == mul(F, L)
    assert plane(F, S)
    check_general(F, S, tau, S)
    assert c(u) == c(U) and c(mul(tau, F)) == c(Q)
    assert n + c(u) + c(mul(tau, F)) + c(v) == 2 * n + 2 + (c(U) + c(Q) - m - 1)
    z = [[] for _ in slot]
    for i in range(m):
        k = u[start[i]]
        while True:
            assert not z[k]
            z[k] = [h[i] + 1]
            if k in start:
                assert k == start[U[i]]
                break
            k = u[k]
    assert all(z)
    for k, (i, j) in enumerate(slot):
        if j:
            assert z[k] == z[u[k]] == [1 + powm(H, i, j - 1)]
        else:
            assert z[k] == [1 + h[inv(U)[i]]]
            row = z[u[k]] + [z[d[i, x]][0] for x in range(b[i] - 1, 0, -1)]
            t = inv(H)[i]
            assert row == [T[t] + 1] + [
                1 + powm(H, t, x) for x in range(b[i] - 1, 0, -1)
            ]
    valid = c(U) + c(Q) == m + 1
    tot = []
    for i in reversed(orbs(T)[0]):
        tot += [-z[u[start[i]]][0], z[start[i]][0]]
    assert (not reduce(tot)) == valid
    return valid


def rank(n, rows):
    piv = {}
    for row in rows:
        row = list(row)
        for i in range(n):
            if row[i]:
                if i not in piv:
                    piv[i] = row
                    break
                row = [piv[i][i] * v - row[i] * a for v, a in zip(row, piv[i])]
    return len(piv)


def half(H, Q):
    m = len(H)
    n = m // 2
    l = [0] * m
    for a in orbs(H):
        for i in a:
            l[i] = len(a) // 2
    J = tuple(powm(H, i, l[i]) for i in range(m))
    W = mul(Q, J, Q)
    o0 = o(H, W)
    d2 = n - c(H) + 2 * o0 - c(mul(W, H))
    assert d2 >= 0 and not d2 % 2
    s = a = 0
    for block in orbs(J, W):
        if Q[block[0]] not in block:
            a += 1
        elif any(i == Q[i] for i in block):
            s += 1
    a //= 2
    assert c(Q) == n + s
    rows = []
    for j in range(m):
        r = [0] * m
        r[Q[j]] = 1
        for k in range(1, l[j] + 1):
            r[powm(inv(H), j, k)] += 1
        rows.append(r)
    # Integration on the HW cycles, followed by Q-invariance of d.
    R = mul(H, W)
    constraints = []
    for j in range(m):
        for pairs in (
            ((j, 1), (R[j], -1)),
            ((j, 1), (H[j], -1), (Q[j], -1), (H[Q[j]], 1)),
        ):
            row = [0] * m
            for i, t in pairs:
                row[i] += t
            constraints.append(row)
    k = rank(m, constraints)
    assert m - k >= a + s - d2 + o0
    xrows = [[r[i] for i in Q] for r in rows]
    diffs = [[x - y for x, y in zip(xrows[i], xrows[H[i]])] for i in range(m)]
    assert rank(m, constraints + diffs) == k
    rank_rows = rank(m, rows)
    assert rank_rows <= k + c(H)
    return m - rank_rows


if __name__ == "__main__":
    rng = Random(772)
    passed = checks = 0
    for m in (1, 2, 3, 4, 5, 8, 13):
        T = cyc(m, rng.sample(range(m), m))
        for _ in range(12):
            H = tuple(rng.sample(range(m), m))
            b = [0] * m
            for C in orbs(H):
                w = rng.randrange(1, 6)
                for i in C:
                    b[i] = w
            passed += test(T, H, b)
            checks += 1
    for n in (2, 4, 7, 12, 19):
        m = 2 * n
        for _ in range(48):
            B = tuple(rng.sample(range(n), n))
            H = tuple(i + n for i in range(n)) + B
            p = rng.sample(range(m), m)
            k = rng.randint(0, n)
            Q = cyc(m, *zip(p[: 2 * k : 2], p[1 : 2 * k : 2]))
            half(H, Q)
    # A full T with an admissible prefix, exactly one surplus pairing,
    # and equality in the rational lower bound on nullity.
    H = cyc(12, tuple(range(6)), tuple(range(6, 12)))
    Q = cyc(12, (0, 10), (2, 3), (4, 11), (5, 9), (6, 7))
    T = mul(H, H, H, Q, H)
    assert c(T) == 1 and test(T, H, [4] * 12)
    assert half(H, Q) == 1
    print(checks, "arbitrary systems,", passed, "plane, 241 half turns")
