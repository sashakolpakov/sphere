"""Eliminate the power labels on a tree and compare the two incidence graphs."""

from itertools import product
from random import Random

from verify_all_commuting_registers import invariants
from verify_commuting_tree_slope import ONE, S3, word
from verify_dual_plane_coefficients import tree
from verify_five_directed_returns import parts
from verify_three_coefficients_free_mother import positive, power
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm, transitive


def merge(c, i, j):
    if c[i] == c[j]:
        return False
    c[:] = [c[i] if x == c[j] else x for x in c]
    return True


def closure(n, d, edges):
    first = list(range(n))
    second = list(range(d))
    change = True
    while change:
        change = False
        for i, j, a, b, _ in edges:
            if second[a] == second[b]:
                change |= merge(first, i, j)
            if first[i] == first[j]:
                change |= merge(second, a, b)
    return len(set(second)) == 1


def val(x, row):
    return word(x[i - 1] if i > 0 else inv(x[-i - 1]) for i in row)


def diff(a, b):
    return ([a] if a else []) + ([-b] if b else [])


def check(j, z, ell, rng):
    n = len(j)
    u = perm(n, list(range(n)))
    v = power(u, ell)
    w = mul(inv(j), u, inv(z))
    y = mul(v, w, inv(v))
    r = inv(mul(z, v))
    b = mul(r, w, inv(r))
    a = mul(inv(u), j, u)
    k = mul(z, a, inv(b))
    d = cycles(k)
    if (
        cycles(j) + cycles(z) + cycles(y) + d != 2 * n + 2
        or not transitive(j, z, y)
        or not transitive(z, a, b)
    ):
        return 0
    idx = {x: i for i, seq in enumerate(parts(k)) for x in seq}
    edges = []
    for g, h, s in [(z, perm(n), -1), (j, inv(w), -1), (w, r, 1)]:
        for seq in parts(g):
            skip = rng.choice(seq)
            for i in seq:
                if i != skip:
                    edges.append((i, g[i], idx[h[i]], idx[h[g[i]]], s))
    rng.shuffle(edges)
    assert len(edges) == n + d - 2
    spanning = tree([(i, j) for i, j, *_ in edges], range(len(edges))) if n > 1 else []
    p = [diff(idx[inv(v)[i]], idx[b[inv(v)[i]]]) for i in range(n)]
    q = {0: [x for t in range(ell) for x in p[t % n]]}
    while len(q) < n:
        for e in spanning:
            i, h, x, y0, s = edges[e]
            if h in q:
                i, h, x, y0 = h, i, y0, x
            if i in q and h not in q:
                q[h] = diff(y0, x) + q[i] if s > 0 else q[i] + diff(x, y0)
    rows = []
    inc = []
    for e, (i, h, x, y0, s) in enumerate(edges):
        if e not in spanning:
            rhs = diff(y0, x) + q[i] if s > 0 else q[i] + diff(x, y0)
            rows.append(rhs + inverse(q[h]))
        inc.append(
            diff(h, i)
            + [s * (n - 1 + abs(t)) * (1 if t > 0 else -1) for t in diff(x, y0)]
        )
    _, native = positive(j, z, u, ell)
    invs = invariants(n, native)
    assert (invariants(d - 1, rows) if rows else (0, [])) == invs
    assert (invariants(n + d - 2, inc) if inc else (0, [])) == invs
    forced = closure(n, d, edges)
    if forced:
        assert invs == (0, [])
    if d <= 3 or (d <= 5 and rng.randrange(25) == 0):
        found = 0
        for f in product(S3, repeat=d - 1):
            if any(val(f, row) != ONE for row in rows):
                continue
            found += 1
            pv = [val(f, row) for row in p]
            for i in range(n):
                assert val(f, q[i]) == word(pv[(i + l) % n] for l in range(ell))
            assert all(val(pv, row) == ONE for row in native)
        if forced:
            assert found == 1
    return 1 + (d > 1) + (d > 1 and forced)


def main():
    rng = Random(905)
    seen = set()
    for n in range(1, 10):
        for it in range(350):
            j = tuple(rng.sample(range(n), n)) if it % 3 else perm(n)
            z = tuple(rng.sample(range(n), n))
            seen.add(check(j, z, rng.randint(1, 3 * n), rng))
    assert {1, 2, 3} <= seen
    print(
        "Both incidence graphs, integral invariants, tree elimination and power words checked."
    )


if __name__ == "__main__":
    main()
