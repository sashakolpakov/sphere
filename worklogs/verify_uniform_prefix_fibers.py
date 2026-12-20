"""Direct ordered-fiber and S3 tests for uniform prefixes, including width one."""

from random import Random

from verify_all_commuting_registers import invariants
from verify_alternating_paired_products import back, literal, read
from verify_ordered_fiber_cubic import maps, noncrossing
from verify_positive_three_letter_return import cycles, inv, mul, orbits, perm
from verify_uniform_eight_cycle import inverse


def chain(m, d, rng):
    sites = rng.sample(range(m), m)
    slots = [[] for _ in range(d + 1)]
    for i in range(1, m):
        slots[rng.randrange(d + 1)].append(perm(m, (sites[i], sites[rng.randrange(i)])))
    h = perm(m)
    out = []
    for step in slots:
        for t in step:
            h = mul(t, h)
        out.append(h)
    assert cycles(h) == 1
    order = tuple(next(orbits(h)))
    return [mul(inv(order), v, order) for v in out]


def forward(f, lists):
    ans = [[] for _ in f]
    for i, w in enumerate(lists):
        ans[f[i]] = [f[f[j]] for j in w]
    return ans


def lists(m, d, A):
    out = [[] for _ in range(m * d)]
    for b in reversed(range(d)):
        for i in range(m):
            out[d * A[b][i]].append(d * i + b)
    return out


def verify(A, C, p, rng):
    m, d = len(p), len(A) - 1
    F = perm(m, list(range(m)))
    assert A[d] == C[d] == F
    n = m * d
    f = perm(n, list(range(n)))
    none = [[] for _ in f]
    left = lists(m, d, A)
    right = forward(f, lists(m, d, C))
    for w, ok in ((A, noncrossing(left, none)), (C, noncrossing(none, right))):
        length = sum(
            m - cycles(mul(w[b], inv(w[b - 1] if b else perm(m)))) for b in range(d + 1)
        )
        assert ok == (length == m - 1)
    h, t = maps(left, none), maps(none, right)
    layers = [p]
    for b in range(d):
        layers.append(mul(inv(C[b]), p, A[b], inv(layers[-1])))
    k = tuple(f[d * layers[b][i] + b] for i in range(m) for b in range(d))
    assert mul(k, h) == mul(t, k, k) or layers[d] != mul(inv(F), p, F)
    ok = layers[d] == mul(inv(F), p, F)
    assert ok == all(right[k[i]] == [k[k[j]] for j in z] for i, z in enumerate(left))
    g = [A[0], mul(A[1], p)]
    for b in range(d - 1):
        g.append(mul(A[b + 2], inv(C[b]), p, g[b]))
    assert ok == (mul(p, g[d]) == mul(F, inv(C[d - 1]), p, g[d - 1]))
    for i in range(m):
        j = d * i
        for b in range(d):
            assert h[j] == d * g[b][i]
            j = k[j]
        assert j == d * g[d][i]
    if d % 2 and len(set(A[:-1] + C[:-1])) == 1:
        s = d // 2
        B = mul(F, inv(A[0]))
        lhs = mul(inv(B), p, B)
        rhs = mul(*([p] * (s + 1) + [A[0], inv(p), inv(A[0])] + [inv(p)] * s))
        assert ok == (lhs == rhs)
    # The word elimination itself only needs the paths, even on a failed test.
    raw = [[i + 1, k[i] + 1, -h[i] - 1] for i in range(n)]
    rows = []
    for i in range(m):
        even = [z[i] + 1 for z in g[0::2]]
        odd = [i + 1] + [z[i] + 1 for z in g[1::2]]
        rows.append(odd + inverse(even))
    assert invariants(n, raw) == invariants(m, rows)
    for _ in range(8):
        x = [rng.randrange(6) for i in range(m)]
        y = [None] * n
        for i in range(m):
            j = d * i
            y[j] = x[i]
            for _ in range(d - 1):
                y[k[j]] = read((back[y[j]], x[h[j] // d]))
                j = k[j]
        assert literal(raw, y) == literal(rows, x)
    return ok


def main():
    rng = Random(31251)
    for m in (1, 2, 4, 7):
        F = perm(m, list(range(m)))
        for d in (1, 2, 3, 4, 5):
            A, C = chain(m, d, rng), chain(m, d, rng)
            one = [perm(m)] * d + [F]
            p = tuple(rng.sample(range(m), m))
            verify(A, C, p, rng)
            verify(A, A, p, rng)
            assert verify(A, A, perm(m), rng)
            if d % 2:
                refl = tuple((-i) % m for i in range(m))
                shift = -2 * pow(d, -1, m)
                coeff = tuple((shift - i) % m for i in range(m))
                assert verify(one, [coeff] * d + [F], refl, rng)
            else:
                assert verify(one, one, F, rng)
            # Check that failure of the chain condition is detected.
            bad = [tuple(rng.sample(range(m), m)) for _ in range(d)] + [F]
            verify(bad, C, p, rng)
    print(
        "Verified uniform prefix orders, permutation closure, torsion and noncommutative words."
    )


if __name__ == "__main__":
    main()
