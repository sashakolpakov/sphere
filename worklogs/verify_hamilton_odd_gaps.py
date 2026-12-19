"""Free substitution and the odd-gap rule for the sixteen-block action."""

from math import comb

from verify_five_directed_returns import parts
from verify_modular_interval_words import free
from verify_two_block_five_returns import relations
from verify_uniform_eight_cycle import (
    cycles,
    eliminate,
    inv,
    inverse,
    mul,
    perm,
    transitive,
)

A = (11, 6, 13, 10, 0, 12, 15, 1, 14, 7, 3, 2, 5, 4, 8, 9)
X = tuple(i ^ 1 for i in range(16))
Y = tuple((i + (-1 if i % 2 == 0 else 1)) % 16 for i in range(16))
STARS = {(0, 1): [1, 2], (1, 4): [1, 2], (2, 0): [2], (2, 1): [1], (3, 0): [1, 2]}


def base():
    for i in range(8):
        s = 2 * i + 1
        assert len({i, (i + 1) % 8, A[s] // 2, A[Y[s]] // 2}) == 4
    t = [{A[i], X[A[i]], A[Y[i]], X[A[Y[i]]]} for i in range(16)]
    assert all(i not in t[i] for i in range(16))
    assert [i for i in range(16) if all(i not in t[j] for j in t[i])] == [6, 9]
    for b in range(16):
        r = tuple((b + (-1) ** b * i) % 16 for i in range(16))
        assert mul(r, X) == mul(X, r) and mul(r, Y) == mul(Y, r)
        assert (mul(r, A) == mul(A, r)) == (b == 0)

    def ystep(i):
        return {0: [-17], 15: [17]}.get(i, [])

    values = [[] for _ in range(17)]
    values[0], values[2], values[4], values[15], values[16] = (
        [-2, -1],
        [1],
        [2],
        [1, 2],
        [1, 2],
    )

    def sub(w):
        return free(
            [
                v
                for j in w
                for v in (values[j - 1] if j > 0 else inverse(values[-j - 1]))
            ]
        )

    killed = []
    for family, g in enumerate([A, mul(A, X), mul(A, Y), mul(A, Y, X)]):
        assert cycles(g) == 5
        for j, c in enumerate(parts(g)):
            w = []
            for i in c:
                if family % 2:
                    i = X[i]
                if family >= 2:
                    w += ystep(i)
                    i = Y[i]
                w.append(i + 1)
            assert sub(w) == STARS.get((family, j), [])
            if (family, j) not in STARS:
                killed.append(w)
    # Eliminate all generators except t_3 and t_5.
    for index in [11, 12, 4, 13, 14, 7, 15, 2, 1, 10, 9, 6, 8, 16, 17]:
        row = next(
            w for w in sorted(killed, key=len) if sum(abs(i) == index for i in w) == 1
        )
        killed.remove(row)
        j = next(i for i in row if abs(i) == index)
        rest = row[row.index(j) + 1 :] + row[: row.index(j)]
        killed = [
            free(
                [
                    v
                    for i in w
                    for v in (inverse(rest) if i == j else rest if i == -j else [i])
                ]
            )
            for w in killed
        ]
    assert not killed
    w = []
    i = 0
    for _ in range(8):
        j = inv(A)[i]
        w += [-1 - j] + ystep(j) + [Y[j] + 1]
        i = X[A[Y[j]]]
    assert i == 0 and sub(w) == [-2, 1, 2, 1]


def nc(n):
    if n == 1:
        yield (0,)
        return
    s = perm(n, list(range(n)))
    for prev in nc(n - 1):
        yield prev + (n - 1,)
        for i in range(n - 1):
            p = prev[:i] + (n - 1,) + prev[i + 1 :] + (prev[i],)
            if cycles(p) + cycles(mul(inv(p), s)) == n + 1:
                yield p


def lift(p, q, s):
    n = len(p)

    def make(g, arrows):
        return tuple(g[i] * n + j for i in range(16) for j in arrows.get(i, range(n)))

    a = make(A, {0: inv(s), 2: q, 4: p, 15: s})
    x = make(X, {})
    y = make(Y, {15: s, 0: inv(s)})
    d = mul(a, y)
    ax, dx = mul(a, x), mul(d, x)
    for pair in ((x, y), (x, mul(a, y, inv(a))), (a, x), (d, x), (a, d), (ax, dx)):
        assert transitive(*pair)
    assert sum(map(cycles, [a, d, ax, dx])) == 16 * n + 4
    assert transitive(p, q)
    # Directly eliminate the sheet stabilizer after contracting a Schreier tree.
    seen = {0}
    stack = [0]
    rows = relations((q, p), [(1,), (2,)])
    for i in stack:
        for j, g in enumerate((q, p)):
            if g[i] not in seen:
                seen.add(g[i])
                stack.append(g[i])
                rows.append([j * n + i + 1])
    assert len(rows) == 2 * n
    eliminate(rows, 2 * n)


def main():
    base()
    for k in range(5):
        n = 2 * k + 1
        s = perm(n, list(range(n)))
        count = total = 0
        for p in nc(n):
            total += 1
            h = inv(p)
            passed = cycles(mul(h, h, s, s)) == 1
            assert passed == all(
                sum((p[i] - i) % n % 2 for i in c) <= 1 for c in parts(p)
            )
            if passed:
                if n <= 5 or count % 107 == 0:
                    lift(p, mul(h, s), s)
                count += 1
        assert total == comb(2 * n, n) // (n + 1)
        assert count * (5 * k + 4) == 4 * comb(5 * k + 4, k)
    print("Sixteen blocks, both returns, conjugacies and odd-gap coefficients checked")


if __name__ == "__main__":
    main()
