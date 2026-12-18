"""Compare the projected and original labelled rows over F3, including their row spaces."""

from verify_opposite_quartic_conjugations import chain
from verify_quartic_rail_equation import inv
from verify_split_cubic_clock import back, product, pure, reverse
from verify_thirteen_site_cubic_transport import B_BASE, BANK, PAIRS, U_BASE


def echelon(words):
    rows = {}
    for word in words:
        row = {}
        for a in word:
            i = abs(a)
            row[i] = (row.get(i, 0) + (1 if a > 0 else -1)) % 3
            if not row[i]:
                del row[i]
        while row:
            p = min(row)
            k = row[p]
            if p not in rows:
                rows[p] = {i: (k * v) % 3 for i, v in row.items()}
                break
            for i, v in rows[p].items():
                row[i] = (row.get(i, 0) - k * v) % 3
                if not row[i]:
                    del row[i]
    return rows


def check(b, u, s, outer=None):
    n = len(b)
    X = chain(inv(b), s, b)
    r = chain(s, X, s)
    H = chain(X, u, X)
    T = chain(X, s, X)
    a = chain(s, r, b)
    c = chain(inv(u), b)
    # Eliminate the C labels first, retaining A and F.
    A = a, [(i + n + 1,) for i in range(n)]
    C = c, [(i + 1,) for i in range(n)]
    R, S = pure(r), pure(s)
    U = product(R, S, A, reverse(C))
    V = product(pure(X), C, C, U, U, pure(X))
    G = product(S, C, V, S, R, reverse(C), reverse(C), S)
    first = product(G, R, reverse(G), S, reverse(U))
    assert first[0] == list(range(n))
    x = A[1]
    f = [(i + 2 * n + 1,) for i in range(n)]
    m = [f[i] + back(x[i]) + x[T[i]] for i in range(n)]
    full = first[1] + [v + back(w) for v, w in zip(product(A, V)[1], f)]
    small = []
    passive = {
        i for i in range(n) if all(u[t] == s[t] == t for t in (i, b[i], b[b[i]]))
    }
    for i in range(n):
        if i in passive:
            small.append(f[i] + back(x[i] + x[b[i]] + x[b[b[i]]]))
            continue
        small.extend(
            [f[i] + f[T[i]], f[i] + f[H[i]] + f[H[H[i]]], m[i] + back(m[H[i]])]
        )
    basis = echelon(full)
    assert all(i in basis for i in range(1, n + 1))
    assert len(basis) == n + len(echelon(small)) == len(echelon(full + small))
    assert len(
        echelon(
            full + [v for i, v in enumerate(product(C, C, C)[1]) if i not in passive]
        )
    ) == len(basis)
    if outer:
        ell, j = outer
        Y = product(A, pure(ell))
        star = Y[0], [()] + Y[1][1:]
        other = product(pure(chain(inv(a), inv(j), a)), V, pure(j))
        second = product(pure(ell), star, Y, reverse(other))
        assert second[0] == list(range(n))
        y = Y[0]
        rows = []
        for i, t in enumerate(j):
            v = x[i] + (() if t == 0 else x[y[t]]) + x[y[y[t]]]
            rows.append(v + back(f[i]))
        assert len(echelon(full + second[1])) == n + len(echelon(small + rows)) == 3 * n


def chart_data(p, d):
    q = chain(inv(d), p)
    h = chain(inv(d), q, d)
    n = len(p)
    transports = [chain(p, d), list(range(n)), chain(q, d), d, inv(q)]
    b = [B_BASE[t] * n + i for t in range(13) for i in range(n)]
    s = list(range(len(b)))
    u = s.copy()
    for t, v in enumerate(U_BASE):
        for i in range(n):
            u[t * n + transports[BANK[t]][i]] = v * n + transports[BANK[v]][i]
    for t, v in PAIRS:
        for i in range(n):
            j = p[i] if t == 1 else h[i] if t == 2 else i
            s[t * n + i], s[v * n + j] = v * n + j, t * n + i
    return b, u, s


def charts(p, d):
    check(*chart_data(p, d))


if __name__ == "__main__":
    charts([0], [0])
    for k in [2, 3]:
        d = list(range(k, 3 * k)) + [(i + 1) % k for i in range(k)]
        p = (
            list(range(k))
            + [2 * k + (i + 1) % k for i in range(k)]
            + list(range(k, 2 * k))
        )
        t = p[k]
        p[k], p[t] = p[t], p[k]
        charts(p, d)
    a = [6, 1, 3, 5, 0, 2, 4]
    r = [1, 0, 2, 3, 4, 5, 6]
    s = [6, 1, 2, 3, 4, 5, 0]
    j = [0, 1, 2, 4, 3, 6, 5]
    b = chain(r, s, a)
    ell = [1, 2, 3, 4, 5, 6, 0]
    for c in [a, [0, 4, 3, 5, 6, 2, 1]]:
        check(b, chain(b, inv(c)), s, (ell, j))
    print(
        "Projected row spaces agree for the chart lifts and two full seven-site tests."
    )
