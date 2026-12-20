"""Test the signed path presentation and the change of arrow labels in Gamma."""

from collections import Counter
from random import Random

from verify_all_commuting_registers import based, invariants
from verify_commuting_banks import centralizer
from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import (
    cycles,
    cyclic,
    eliminate,
    inv,
    inverse,
    mul,
)


def word(w):
    return tuple(min(cyclic(w), cyclic(inverse(w))))


def path(p):
    m = len(p)
    assert sorted(abs(i) for i in p) == list(range(1, m + 1))
    assert all((i - j) % 2 == 0 for i, j in enumerate(p, 1))
    data = []
    for parity in (1, 0):
        a = list(range(m + 1))
        A = a[:]
        for i, t in enumerate(p, 1):
            if i % 2 == parity:
                a[i - 1], a[i] = i, i - 1
                j = abs(t)
                A[i - 1], A[i] = (j - 1, j) if t > 0 else (j, j - 1)
        data.extend([tuple(a), tuple(A)])
    return tuple(data)


def short(p):
    m = len(p)
    return [
        [j for j in (i - 1, i, i + 1) if 0 < j <= m] + [-t] for i, t in enumerate(p, 1)
    ]


def score(a, A, b, B):
    P = mul(b, B, a, inv(b))
    Q = mul(b, A)
    return cycles(P) + cycles(Q) + cycles(mul(P, Q)), len(parts(P, Q))


def check(data, p=None):
    a, A, b, B = data
    n = len(a)
    ia, ib = inv(a), inv(b)
    assert mul(a, A) == mul(A, a) and mul(b, B) == mul(B, b)
    g = [i + 1 for i in range(n)]
    h = [n + i + 1 for i in range(n)]
    u = []
    for i in range(n):
        u.extend([[h[i], g[A[i]], -h[ia[i]], -g[i]], [g[i], h[B[i]], -g[ib[i]], -h[i]]])
    for x, r in [(g, a), (h, b)]:
        u.extend([[x[i] for i in c[::-1]] for c in parts(r)])
    # In the new gauge Q is freely trivial. Reading P after
    # replacing Bb by bB gives a cyclic version of the first equation.
    la = [-g[a[A[i]]] for i in range(n)]
    lA = [h[A[i]] for i in range(n)]
    lb = [-h[i] for i in range(n)]
    lB = [g[ib[i]] for i in range(n)]
    for i in range(n):
        assert lA[i] == -lb[A[i]]
        assert word([-lb[i], la[i], lb[a[i]], lB[b[a[i]]]]) == word(u[2 * a[i]])
        assert word([lA[i], la[A[i]], -lA[a[i]], -la[i]]) == word(u[2 * a[A[i]]])
        assert word([lb[i], lB[b[i]], -lb[B[i]], -lB[i]]) == word(u[2 * i + 1])
    s, r = score(*data)
    assert s <= n + 2 * r
    uf, ut = invariants(2 * n, u)
    assert uf >= r - 1
    if s == n + 2 * r:
        original = based(
            data,
            [(1, 2, -1, -2), (3, 4, -3, -4), (1,), (3,), (1, 4), (2, 3), (2, 1, 4, 3)],
        )
        f, t = invariants(4 * n, original)
        assert (uf, ut) == (f + r - 1, t)
    if p is not None:
        image = {}
        for v, c in ((g, a), (h, b)):
            for i, j in enumerate(c):
                image[v[i]] = 0 if i == j else j if i < j else -i
        result = []
        for row in u:
            val = word(
                [(1 if x > 0 else -1) * image[abs(x)] for x in row if image[abs(x)]]
            )
            if val:
                result.append(val)
        assert Counter(result) == Counter(word(row) for row in short(p) * 2)
        assert (uf, ut) == invariants(n - 1, short(p))
    return (uf, ut)


def main():
    rng = Random(685)
    kinds = set()
    for n in range(2, 13):
        for _ in range(6):
            while True:
                a, b = tuple(rng.sample(range(n), n)), tuple(rng.sample(range(n), n))
                if len(parts(a, b)) == 1:
                    break
            A, B = [
                tuple(d[i] for i in range(n))
                for d in [centralizer(dict(enumerate(x)), rng) for x in (a, b)]
            ]
            data = (a, A, b, B)
            check(data)
            s, r = score(*data)
            kinds.add((s == n + 2 * r, r == 1))
    for m in range(1, 12):
        for j in range(6):
            arr = list(range(1, 2 * m + 1))
            for k in range(1 + (j % 2)):
                arr[k::2] = [rng.choice([1, -1]) * i for i in rng.sample(arr[k::2], m)]
            if j % 2 == 0:
                eliminate(short(arr), 2 * m)
            data = path(arr)
            check(data, arr)
            s, r = score(*data)
            kinds.add((s == 2 * m + 1 + 2 * r, r == 1))
    assert len(kinds) == 4
    print(
        "Free words, signed permutations, and all four orbit and equality cases verified."
    )


if __name__ == "__main__":
    main()
