"""Test coset projection and return labels in the commuting mother."""

from random import Random

from verify_all_commuting_registers import HORIZONTAL, H, K, R, based
from verify_fixed_coset_joins import joint
from verify_residue_complements import clock, cycles, inv, mul, prefix
from verify_signed_dual_pair import count, rank
from verify_simultaneous_forest import orbits


def check(r, s, v, seen):
    m = len(r)
    h = mul(v, inv(s))
    w = mul(s, r)
    big = mul(v, r, s)
    prod = mul(big, r)
    assert mul(h, w, w) == prod and mul(h, s) == v
    k = m - count(prod)
    groups = orbits(h, prod)
    bad = {groups[i] for i in range(m) if prod[i] != i}
    core = {i for i in range(m) if groups[i] in bad}
    exc = core | {w[i] for i in core}
    assert {w[i] for i in exc} == {h[i] for i in exc} == exc
    hs = cycles(h)
    n = len(hs)
    vertex = {i: j for j, row in enumerate(hs) for i in row}
    marks = {vertex[i] for i in exc}
    p = len(marks)
    gw = orbits(h, w)
    q = len({gw[i] for i in exc})
    assert p <= 3 * k and q <= k
    assert sum(row[0] in exc for row in cycles(mul(w, w))) <= 4 * k
    ss = tuple(vertex[s[row[0]]] for row in hs)
    j = tuple(i if i in marks else vertex[w[row[0]]] for i, row in enumerate(hs))
    assert mul(j, j) == tuple(range(n))
    assert all(ss[vertex[i]] == vertex[s[i]] for i in range(m))
    assert all(i in exc or j[vertex[i]] == vertex[w[i]] for i in range(m))
    rr = mul(inv(ss), j)
    rr0 = cycles(rr)
    nohit = [row for row in rr0 if not set(row) & marks]
    # Columns for s values and opposite values at both ends of ordinary pairs.
    pairs = [i for i in range(n) if i < j[i]]
    size = n + len(pairs)

    def unit(i):
        return [int(i == z) for z in range(size)]

    def add(x, y, sgn=1):
        return [a + sgn * b for a, b in zip(x, y, strict=True)]

    def total(xs):
        ans = unit(-1)
        for row in xs:
            ans = add(ans, row)
        return ans

    steps = []
    for i in range(n):
        x = unit(-1)
        if i != j[i]:
            x = add(x, unit(n + pairs.index(min(i, j[i]))), 1 if i < j[i] else -1)
        steps.append(add(x, unit(rr[i]), -1))
    paths = [total(steps[i] for i in row) for row in nohit]
    for i in marks:
        path = steps[i]
        a = rr[i]
        while a not in marks:
            path = add(path, steps[a])
            a = rr[a]
        paths.append(path)
    rx = [steps[vertex[w[i]] if i in exc else vertex[i]] for i in range(m)]
    projected = []
    for perm, values in [(r, rx), (big, [rx[i] for i in inv(r)])]:
        projected.extend(total(values[i] for i in row) for row in cycles(perm))
    prime = 101
    assert rank(paths + projected, prime) == rank(paths, prime)
    words = based((r, s, v), [(2, 3, -2, -3), HORIZONTAL, R, H, K])
    matrix = []
    for row in words:
        vec = [0] * (3 * m)
        for x in row:
            vec[abs(x) - 1] += 1 if x > 0 else -1
        matrix.append(vec)
    if rank(matrix, prime) < 3 * m:
        return
    o = joint(ss, j)
    # Potentials on exceptional orbits agree across each path.
    idx = list(gw)
    for i in marks:
        a = rr[i]
        while a not in marks:
            a = rr[a]
        x, y = idx[hs[i][0]], idx[hs[a][0]]
        idx = [x if z == y else z for z in idx]
    q0 = len({idx[i] for i in exc})
    assert size - rank(paths, prime) == n - p + q0 - 1
    assert count(rr) - len(nohit) == o + q0 - 1
    assert count(ss) == o and prefix(j, ss)
    assert len(nohit) >= len(pairs) + 1 - q
    g2 = n + 2 * o - count(ss) - count(j) - count(rr)
    assert g2 == 0
    if not k:
        assert prefix(j, ss) and count(ss) == 1
        seen.add("empty")
    if 0 < p < n:
        seen.add("mixed")
    if len(pairs) > 0:
        seen.add("paired")


def main():
    rng = Random(517)
    seen = set()
    for m in range(1, 10):
        one = tuple(range(m))
        r = clock(m)
        check(r, inv(r), inv(r), seen)
        for _ in range(24):
            s = tuple(rng.sample(one, m))
            check(r, s, rng.choice((inv(s), one, s)), seen)
        swap = tuple(range(m, 2 * m)) + one
        check(r + tuple(m + i for i in one), swap, swap, seen)
    assert seen == {"empty", "mixed", "paired"}, seen
    print("Verified exceptional cycles, path sums, rank and the projected pair.")


if __name__ == "__main__":
    main()
