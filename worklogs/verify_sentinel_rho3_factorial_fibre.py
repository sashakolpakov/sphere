"""Reproducible native/table audit of the sentinel rho3 factorial fibre."""

import argparse
from itertools import permutations
from verify_paired_block_separator import inverse, interval, first_return, insert_after, regina_check
from verify_star_sentinel_two_page_schedule import source


def matching(sigma):
    s = len(sigma)
    T = [0] * (2*s)
    for i, j in enumerate(sigma):
        T[i], T[s+j] = s+j, i
    return T


def typed_rows(T):
    m = len(T)
    S, X, Y = lambda i: i, lambda i: m+2*i, lambda i: m+2*i+1
    BS, BX, BY = lambda i: 3*m+i, lambda i: 4*m+2*i, lambda i: 4*m+2*i+1
    Z, W = lambda i: 6*m+i, lambda i: 7*m+i
    rows = [list(range(8*m)) for _ in range(4)]

    def put(colour, members):
        for a, b in zip(members, members[1:] + members[:1]):
            rows[colour][a] = b

    for i in range(m):
        for members in ([S(i), BS(i)], [X(i), BX(i), W(i)], [Y(i), Z(i), BY(i)]):
            put(1, members)
        for members in ([S(i), BX(T[i])], [X(i), BY((T[i]-1) % m)],
                        [Y(i), Z(i), BS(i), W(T[i])]):
            put(2, members)
        for members in ([X(i), Z(i), BS(i)], [Y(i), BX(i)],
                        [S(i), BY((i-1) % m), W(i)]):
            put(3, members)
    return rows


def native_rows(T):
    m, n = len(T), 3*len(T)
    U, V = source(T)
    u, v = inverse(U), inverse(V)
    delta = [v[U[i]] for i in range(n)]
    di = inverse(delta)
    A, B, D = [list(range(2*n)) for _ in range(3)]
    for i in range(n):
        A[i], A[n+i] = n+i, i
        B[n+i], B[i] = delta[i], n+di[i]
        D[i], D[n+u[i]] = n+u[i], i

    def apply(triple):
        nonlocal A, B, D
        a, b, d = triple
        ai, bi = inverse(A), inverse(B)
        cu = [ai[D[i]] for i in range(len(A))]
        cv = [bi[D[i]] for i in range(len(A))]
        cq = [bi[A[i]] for i in range(len(A))]
        interval(cu, a, d)
        interval(cv, b, d)
        interval(cq, a, b)
        A, B, D = insert_after(A, a), insert_after(B, b), insert_after(D, d)

    for i in range(m):
        apply((m+2*i+1, m+2*i+1, m+2*i))
    names = [n+u[i] for i in range(n)]
    for i in range(m):
        apply((names[m+2*i+1], names[m+2*T[i]], names[i]))
    return [list(range(8*m)), A, B, D]


def endpoint(sigma):
    T = matching(sigma)
    s, m = len(sigma), len(T)
    rows = native_rows(T)
    assert rows == typed_rows(T)
    dead = 4*m+1
    assert len(component(rows, dead, (1, 2, 3))) < 2*len(rows[0])
    assert len(rows[0])+dead not in component(rows, dead, (1, 2, 3))
    kept = [i for i in range(8*m) if i != dead]
    ren = {old: new for new, old in enumerate(kept)}
    rows = [[ren[first_return(p, kept)[i]] for i in kept] for p in rows]
    for k in range(s, m):
        a, b = ren[4*m+2*k+1], ren[6*m+k]
        for colour in (0, 2, 3):
            pi = inverse(rows[colour])
            interval([pi[rows[1][i]] for i in range(len(pi))], a, b)
        rows[1][a], rows[1][b] = rows[1][b], rows[1][a]
        assert len(component(rows, 0, range(4))) == 2*len(rows[0])
    return rows, kept, ren


def component(rows, start, colours):
    q = len(rows[0])
    backwards = [inverse(p) for p in rows]
    seen, todo = {start}, [start]
    while todo:
        a = todo.pop()
        for colour in colours:
            b = q+rows[colour][a] if a < q else backwards[colour][a-q]
            if b not in seen:
                seen.add(b)
                todo.append(b)
    return seen


def conjugacy_to_identity(sigma, kept, ren):
    s, m = len(sigma), 2*len(sigma)
    f = list(range(m))
    for i, j in enumerate(sigma):
        f[s+j] = s+i

    def raw(a):
        if a < m:
            return f[a]
        if a < 3*m:
            return m+2*f[(a-m)//2]+(a-m) % 2
        if a < 4*m:
            return 3*m+f[a-3*m]
        if a < 6*m:
            k = (a-4*m)//2
            if (a-4*m) % 2:
                return 4*m+2*((f[(k+1) % m]-1) % m)+1
            return 4*m+2*f[k]
        if a < 7*m:
            return 6*m+f[a-6*m]
        return 7*m+f[a-7*m]

    return [ren[raw(i)] for i in kept]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regina", action="store_true")
    args = parser.parse_args()
    for s in range(2, 6):
        reference, _, _ = endpoint(tuple(range(s)))
        count = 0
        for tail in permutations(range(1, s)):
            sigma = (0,) + tail
            rows, kept, ren = endpoint(sigma)
            h = conjugacy_to_identity(sigma, kept, ren)
            assert sorted(h) == list(range(len(h))) and h[0] == 0
            assert all(h[p[i]] == q[h[i]] for p, q in zip(rows, reference)
                       for i in range(len(h)))
            count += 1
        detail = ""
        if args.regina:
            before, after = regina_check(tuple(reference[1:]))
            detail = f"; native S^3 {before}->{after} tetrahedra"
        print(f"PASS s={s}: {count} distinct rooted inputs, one colour-preserving endpoint{detail}")


if __name__ == "__main__":
    main()
