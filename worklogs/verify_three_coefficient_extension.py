"""Check the two rotations and numerical group reductions on positive words."""

from collections import Counter, defaultdict
from random import Random

from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm, transitive
from verify_universal_three_block_actions import eliminate


def nullity(n, rows):
    pivots = {}
    for row in rows:
        x = 0
        for i in row:
            x ^= 1 << i
        while x:
            j = x.bit_length()
            if j not in pivots:
                pivots[j] = x
                break
            x ^= pivots[j]
    return n - len(pivots)


def verify(p, alpha, beta, success=False):
    n = len(p)
    a = mul(p, p, alpha, inv(p), inv(p), inv(p))
    b = mul(p, p, beta, inv(alpha))
    p3 = mul(p, p, p)
    r = mul(p, b)
    assert mul(p, p, inv(b), p, p, beta) == mul(a, p3)
    assert p == mul(inv(p), a, p, p, p, inv(beta), inv(p), inv(p), b)
    assert mul(r, r) == mul(p3, beta, inv(p3), inv(a), p3, b)
    raw = []
    chart = defaultdict(list)
    reduced = []
    for i in range(n):
        x = lambda j: j + 1
        y = lambda j: j + n + 1
        x1, x2, x3 = x(i), x(p[i]), x(p[p[i]])
        raw.append([x1, x2, y(i)])
        raw.append([x1, x2, x3, y(alpha[i]), y(beta[i])])
        reduced.append(
            [x1, x2, x3]
            + inverse([x(j) for j in (beta[i], p[beta[i]], alpha[i], p[alpha[i]])])
        )
        for src, dst in (
            (x1, x2),
            (x2, y(i)),
            (y(i), x1),
            (x1, x2),
            (x2, x3),
            (x3, y(alpha[i])),
            (y(alpha[i]), y(beta[i])),
            (y(beta[i]), x1),
        ):
            chart[src].append(dst)
    t = perm(
        8 * n,
        *[
            list(range(8 * i + k, 8 * i + l))
            for i in range(n)
            for k, l in ((0, 3), (3, 8))
        ],
    )
    labels = [j for word in raw for j in word]
    occs = defaultdict(dict)
    for k, j in enumerate(labels):
        occs[j][k % 8] = k
    v = perm(
        8 * n,
        *[
            [occs[j][k] for k in ((3, 0, 4, 1, 5) if j <= n else (2, 6, 7))]
            for j in range(1, 2 * n + 1)
        ],
    )
    assert cycles(t) == cycles(v) == 2 * n
    assert len(parts(t, v)) <= len(parts(a, b, beta))
    assert len(parts(v, mul(inv(t), inv(v), t))) == len(parts(a, b, beta))
    assert Counter((j, k) for j, vals in chart.items() for k in vals) == Counter(
        (j, labels[t[i]]) for i, j in enumerate(labels)
    )
    for i in range(n):
        assert Counter(chart[x(inv(p)[i])]) == Counter(
            [x(i)] * 3 + [y(inv(p)[inv(p)[k]]) for k in (i, a[i])]
        )
        assert Counter(chart[y(i)]) == Counter(
            [x(i), x(inv(beta)[i]), y(inv(p)[inv(p)[b[i]]])]
        )
    circuit = cycles(mul(inv(t), v, t, inv(v)))
    visible = cycles(a) + cycles(beta) + cycles(mul(b, inv(a))) + cycles(mul(b, beta))
    assert circuit == 2 * n + visible
    if success:
        assert visible == 2 * n + 2 and transitive(a, b, beta)
        assert eliminate(2 * n, raw) == (set(), [])
        assert eliminate(n, reduced) == (set(), [])
    if p3 == perm(n):
        W = mul(beta, inv(a), b)
        assert W == mul(r, r)
        assert alpha == mul(inv(r), beta)
        rows = [[abs(i) - 1 for i in word] for word in reduced]
        rows.extend([[i, p[i], p[p[i]]] for i in range(n)])
        sets = parts(r)
        owner = {j: k for k, row in enumerate(sets) for j in row}
        assert nullity(n, rows) == nullity(
            len(sets), [[owner[i] for i in row] for row in parts(p)]
        )


if __name__ == "__main__":
    rng = Random(134802)
    count = 0
    for n in range(1, 31):
        one = perm(n)
        order = tuple(rng.sample(range(n), n))
        p = perm(n, order)
        beta = perm(n, *[order[i : i + 2] for i in range(0, n - 2, 3)])
        verify(p, mul(p, beta), beta, success=True)
        for step in [1, 3, None]:
            new = tuple(rng.sample(range(n), n))
            q = (
                perm(n, *[order[i : i + step] for i in range(0, n - step + 1, step)])
                if step
                else new
            )
            verify(q, new, tuple(rng.sample(range(n), n)))
            count += 1
        q = perm(n, *[order[i : i + 3] for i in range(0, n - 2, 3)])
        for k in (2, 4):
            r = perm(n, *[new[i : i + k] for i in range(0, n - k + 1, k)])
            verify(q, mul(inv(r), beta), beta)
            count += 1
    print("30 passing systems and", count, "rotation and equation checks passed.")
