"""Check raw arm commutators and eliminate exact free words for the reflection."""

from collections import Counter
from math import gcd


def inv(w):
    return [-x for x in w[::-1]]


def reduce_word(w):
    stack = []
    for x in w:
        if stack and stack[-1] == -x:
            stack.pop()
        else:
            stack.append(x)
    return stack


def canonical(w):
    w = reduce_word(w)
    while w and w[0] == -w[-1]:
        w = w[1:-1]
    if not w:
        return ()
    return min(tuple(v[i:] + v[:i]) for v in (w, inv(w)) for i in range(len(v)))


def cycles(p):
    seen = set()
    for i in range(len(p)):
        if i not in seen:
            c = []
            while i not in seen:
                c.append(i)
                seen.add(i)
                i = p[i]
            yield c


def circuits(p, w):
    return [[v for i in c for v in w[i]] for c in cycles(p)]


def check(r):
    n = 16 * r + 13
    assert gcd(n, 7) == 1
    d = 3 * n
    t = -8 * r % n
    k = 2 * n + (-t) % n
    p = (
        list(range(n, 2 * n))
        + [2 * n + (-i) % n for i in range(n)]
        + [(1 - i) % n for i in range(n)]
    )
    p[n + t], p[k] = p[k], p[n + t]
    R = list(range(n, 3 * n)) + [(i - 7) % n for i in range(n)]
    H = [i - i % n + (i + 1) % n for i in range(d)]
    S = [H[i] for i in R]
    assert all(len(next(cycles(f))) == d for f in (R, S))
    # Explicit r,s,t,l ports. Read b and both commutators directly with the
    # y_i and v_i substitutions. Check that the omitted v_i relations are literal.
    a = (
        S
        + list(range(2 * d, 3 * d))
        + list(range(d, 2 * d))
        + list(range(3 * d, 4 * d))
    )
    c = [i ^ 1 for i in range(4)]
    u = [d * c[i // d] + i % d for i in a]
    P = R + [j * d + i for j in (1, 2, 3) for i in p]
    P[d + k], P[2 * d + k] = P[2 * d + k], P[d + k]

    def inverse(f):
        g = f.copy()
        for i, j in enumerate(f):
            g[j] = i
        return g

    Pinv = inverse(P)
    y = [[i + 2] for i in range(d)]
    v = [[i + d + 2] for i in range(d)]
    x = [[1]] * d + y + y + v

    def comm(f):
        q = inverse(f)
        target = [Pinv[q[P[i]]] for i in range(4 * d)]
        return circuits(
            [f[j] for j in target], [x[i] + inv(x[j]) for i, j in enumerate(target)]
        )

    assert not any(canonical(w) for w in comm(a))
    rows = comm(u)
    uu = inverse(u)
    rows += circuits([uu[i] for i in P], x)
    count = Counter(canonical(w) for w in rows)
    for i in range(d):
        assert count[canonical(v[i] + (y[i] if i == k else inv(y[i])))]
    x[-d:] = y
    x[3 * d + k] = inv(y[k])
    raw = comm(u) + circuits([uu[i] for i in P], x)
    aa = circuits(
        [inverse(R)[i] for i in p],
        [y[i] * (3 if i == k else 1) + [-1] for i in range(d)],
    )
    bb = circuits(
        [inverse(H)[p[p[j]]] for j in p],
        [(y[i] if i == k else y[i] + y[p[i]] + y[p[p[i]]]) + [1] for i in range(d)],
    )
    assert Counter(w for w in map(canonical, raw) if w) == Counter(
        map(canonical, aa + aa + bb)
    )
    # Evaluate powers of z as signed integers, retaining the variable to solve
    # symbolically until an occurrence of multiplicity one is encountered.
    values = {1: 1}

    def evaluate(w):
        return sum((1 if x > 0 else -1) * values[abs(x)] for x in w)

    def solve(j):
        for row in aa + bb:
            rem = [x for x in row if abs(x) not in values]
            if len(rem) == 1 and abs(rem[0]) == j:
                values[j] = 0
                values[j] = (-1 if rem[0] > 0 else 1) * evaluate(row)
                return
        raise AssertionError(j)

    for i in range(n):
        solve(i + 2)
    s = 0
    m = n // 2
    for turn in range(2 * m + 1):
        if turn < 2 * r - 1:
            s = (turn + 1) // 2 * (1 if turn % 2 else -1)
        elif turn == 2 * r - 1:
            continue
        else:
            turn = 2 * m - turn + 2 * r
            s = (turn + 1) // 2 * (1 if turn % 2 else -1)
        i = (-8 * s) % n
        yj = n + i + 2
        cj = 2 * n + (-i) % n + 2
        if turn % 2 == 0 and turn >= 2 * r or turn % 2 == 1 and turn < 2 * r:
            solve(cj)
            solve(yj)
        else:
            solve(yj)
            solve(cj)
        assert values[yj] == 1 + 4 * (-2 * s + (n if s > r else -n if s <= -r else 0))
    solve(k + 2)
    solve(n + t + 2)
    assert sorted(abs(evaluate(w)) for w in aa + bb if evaluate(w)) == [4]
    print(f"n={n} d={d} |G|=4")


if __name__ == "__main__":
    for r in (1, 2, 3, 4, 5, 6, 7, 9):
        if gcd(16 * r + 13, 7) == 1:
            check(r)
