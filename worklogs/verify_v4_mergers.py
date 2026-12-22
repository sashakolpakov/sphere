"""Binary rank checks for simultaneous cuts, with imported seed in the same folder."""

from itertools import combinations, pairwise
from random import Random

from verify_v4_paths import R71, brank, comps, cyc, ell, inv, mul


def count(*p):
    return len(list(comps(*p)))


def chain(length, random):
    n = 1 + 6 * length
    identity = tuple(range(n))
    stack = []
    for j in range(length):
        old = list(range(1 + 6 * j))
        a = [random.choice(old)] + list(range(1 + 6 * j, 7 + 6 * j))
        random.shuffle(a)
        reorder = list(range(2))
        random.shuffle(reorder)
        g = random.randrange(6)
        for row in R71[g:] + R71[:g]:
            out = []
            for i in reorder[:2]:
                b = list(identity)
                for k in range(7):
                    b[a[k]] = a[row[i][k]]
                out.append(tuple(b))
            stack.append(tuple(out))
    for _ in range(len(stack) * 4):
        i = random.randrange(len(stack) - 1)
        p, _h = stack[i]
        q, k = stack[i + 1]
        if all(p[j] == j or q[j] == j for j in range(n)):
            stack[i], stack[i + 1] = stack[i + 1], stack[i]
    return stack


def support(p):
    return [i for i, z in enumerate(p) if i != z]


def prepare(R):
    n = 1 + len(R)
    eye = tuple(range(n))
    p = h = a = eye
    rows = []
    for u, v in R:
        b = mul(p, u, v, inv(p))
        assert support(u) == support(v)
        assert mul(inv(p), a, p) == mul(inv(p), h)
        for source, perm in [(p, u), (h, v), (mul(inv(p), h), mul(u, v))]:
            for orbit in cyc(perm):
                if len(orbit) == 1:
                    continue
                x, y = orbit
                for cycle in cyc(source):
                    if x in cycle and y in cycle:
                        delta = cycle.index(y) - cycle.index(x)
                        assert source[x] in cycle
                        assert cycle[(cycle.index(x) + delta) % len(cycle)] == y
                        assert cycle[(cycle.index(y) - delta) % len(cycle)] == x
        rows.append((u, v, b))
        p, h, a = mul(p, u), mul(h, v), mul(a, b)
        assert a == mul(h, inv(p))
    assert p == h == a == eye
    for chart in zip(*rows):
        assert brank([[i + 1 for i in support(e)] for e in chart]) == n - 1
        assert count(*chart) == 1
    return rows


def check(rows, cuts):
    n = 1 + len(rows)
    eye = tuple(range(n))

    def seg(r):
        a, b, d = zip(*r) if r else ((), (), ())
        m = len(r)
        p, h, w = (mul(eye, *l) for l in (a, b, d))
        t = count(p, h)
        c = count(eye, *a, *b)
        assert 2 * m == 2 * (n - count(eye, *a)) - ell(p)
        assert 2 * m == 2 * (n - count(eye, *b)) - ell(h)
        assert 2 * m == 2 * (n - count(eye, *d)) - ell(w)
        assert ell(mul(h, inv(p))) == ell(w)
        return p, h, w, t, c

    bounds = [0] + list(cuts) + [len(rows)]
    parts = [seg(rows[i:j]) for i, j in pairwise(bounds)]
    P, H, B, T, C = zip(*parts)
    central = list(comps(*P, *H))
    assert sum(T) == len(central) + sum(C) - 1
    for family in [P, H, B]:
        assert sum(ell(p) for p in family) == 2 * (n - count(*family))
    if len(parts) == 3:
        for X in central:
            idx = {x: i for i, x in enumerate(X)}

            def proj(p, idx=idx, X=X):
                return tuple(idx[p[x]] for x in X)

            s = 0
            g = 0
            for p, h, w, t, c in parts:
                pp, hh, ww = map(proj, (p, h, w))
                ns = count(pp, hh)
                g += (ell(pp) + ell(hh) + ell(ww)) // 2 - len(X) + ns
                s += ns
            assert g == s - sum(count(*map(proj, K)) for K in [P, H, B])
            assert g >= 0
        tJ, cJ = seg(rows[: cuts[-1]])[3:]
        assert tJ == T[2] == cJ + C[2] - 1
        assert n - C[0] - C[1] + cJ == n - T[0] - T[1] + len(central)


def test():
    rng = Random(427)
    total = 0
    for j in [1, 2, 3, 4, 6]:
        R = chain(j, rng)
        for g in range(min(len(R), 6)):
            rows = prepare(R[g:] + R[:g])
            if j == 1:
                for s in range(6):
                    for cuts in combinations(range(1, 6), s):
                        check(rows, cuts)
                        total += 1
            for _ in range(30):
                k = rng.randrange(1, len(R))
                check(rows, sorted(rng.sample(range(1, len(R)), k)))
                check(rows, sorted(rng.sample(range(1, len(R) + 1), 2)))
                total += 2
    print(
        f"Verified {total} simultaneous cuts, transported columns and merge identities."
    )


if __name__ == "__main__":
    test()
