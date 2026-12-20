"""First returns on marked slots and the three-coefficient positive word test."""

from itertools import product
from random import Random

from verify_all_commuting_registers import invariants
from verify_commuting_tree_slope import ONE, S3, compose, word
from verify_five_directed_returns import parts
from verify_monotone_interval_forests import (
    full_rank,
    lift,
    lower,
    marker,
    solutions,
    test,
)
from verify_order_on_run_ends import first, paths
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm, transitive


def restrict(g, sites):
    ret = first(g, sites)
    return tuple(sites.index(ret[i]) for i in sites)


def power(u, k):
    v = perm(len(u))
    for _ in range(k):
        v = mul(v, u)
    return v


def cut(r, s):
    m = len(r)
    p = perm(m, list(range(m)))
    ends = [i for i in range(m) if s[i] < lift(s, i + 1, m)]
    f = first(p, ends)
    e = mul(p, inv(f))
    x = [e[j] for j in ends]
    t = sorted({v % m for v in s})
    d, tag, names = paths(r, e, ends)
    assert len(names) == len(ends)
    label = {j: k for k, j in enumerate(ends)}
    tau = [label[tag[i]] for i in t]
    data = []
    for j in ends:
        row = [-names[tag[s[j] % m]]]
        for i in range(s[j], j):
            if i % m in label:
                row.extend([names[i % m], -names[d[f[i % m]]]])
        data.append(row)
    return x, t, e, tau, data


def compressed(r, s):
    if not full_rank(r, s) or not test(r, s):
        return False
    x, t, e, tau, data = cut(r, s)
    keep = sorted(set(x + t))
    m = len(r)
    n = len(keep)
    d = mul(e, inv(r))
    e2, d2 = restrict(e, keep), restrict(d, keep)
    r2 = mul(inv(d2), e2)
    s2 = [lower(keep, s[i], m) for i in keep]
    assert cycles(r2) == cycles(r) - (m - n)
    assert len(parts(e, d)) == len(parts(e2, d2))
    assert full_rank(r2, s2) and test(r2, s2)
    x2, t2, e3, tau2, data2 = cut(r2, s2)
    order = [x.index(keep[i]) for i in x2]
    assert [keep[i] for i in t2] == t
    assert e2 == e3 and [order[i] for i in tau2] == tau
    for a, row in enumerate(data2):
        assert [(1 if t > 0 else -1) * (order[abs(t) - 1] + 1) for t in row] == data[
            order[a]
        ]
    return n < m


def positive(j, z, u, w):
    b = len(j)
    windows = []
    for i in range(b):
        row = []
        for _ in range(w):
            row.append(i + 1)
            i = u[i]
        windows.append(row)
    rows = [[i + 1] + windows[inv(j)[u[i]]] + inverse(windows[z[i]]) for i in range(b)]
    return windows, rows


def check_group(j, z, u, w, f, delta, h, r, s):
    m = len(r)
    b = len(j)
    order = parts(f)[0]
    windows, rows = positive(j, z, u, w)

    def run(i):
        return [x % m + 1 for x in range(s[i], i)]

    native = [run(i) + [i + 1] + inverse(run(r[i])) for i in range(m)]
    assert invariants(m, native) == invariants(b, rows)
    if b > 3 or m - cycles(r) > 3:
        return

    def evaluate(row, p):
        return word(p[k - 1] if k > 0 else inv(p[-k - 1]) for k in row)

    out = set()
    for p in product(S3, repeat=b):
        if not all(evaluate(row, p) == ONE for row in rows):
            continue
        v = [evaluate(a, p) for a in windows]
        for i in range(b):
            assert p[i] == compose(v[z[i]], inv(v[inv(j)[u[i]]]))
        labels = [v[inv(delta)[i]] for i in range(b)]
        q = [labels[a] for i in order for a in (delta[i], h[i])]
        y = tuple(compose(inv(q[i]), q[r[i]]) for i in range(m))
        assert all(evaluate(run(i), y) == q[i] for i in range(m))
        assert y not in out
        out.add(y)
    assert out == set(solutions(r, s))


def build(j, z, y, u, w):
    b = len(j)
    delta = inv(mul(z, j))
    h = mul(delta, j)
    b0 = mul(inv(j), y, j)
    f = mul(inv(j), u, j)
    order = parts(f)[0]
    assert len(order) == b
    numeric = mul(y, power(u, w), z) == mul(power(u, w), inv(j), u)
    assert numeric == (
        mul(h, inv(power(f, w)), b0, power(f, w), inv(h)) == mul(delta, f)
    )
    plane = (
        cycles(j) + cycles(z) + cycles(y) + cycles(mul(inv(mul(j, z)), y)) == 2 * b + 2
    )

    def pos(i):
        return 2 * order.index(i)

    r = tuple(a for i in order for a in (pos(j[i]), pos(inv(h)[i]) + 1))
    bb = tuple(a for i in order for a in (pos(i) + 1, pos(b0[i])))
    assert transitive(r, bb) == transitive(j, z, y)
    assert plane == (cycles(r) + cycles(bb) + cycles(mul(inv(r), bb)) == 2 * b + 2)
    s = [i - 2 * w + 1 - i % 2 for i in range(2 * b)]
    _, markers = marker(r, s)
    assert markers is not None
    assert numeric == (inv(markers) == bb)
    if numeric:
        assert test(r, s) == (transitive(j, z, y) and plane)
    ends = [pos(i) + 1 for i in range(b)]
    e = perm(2 * b, *[(a - 1, a) for a in ends])
    d, tag, _ = paths(r, e, ends)
    assert tuple(ends.index(d[i]) for i in ends) == delta
    assert tuple(ends.index(tag[i]) for i in ends) == h
    assert restrict(bb, ends) == b0
    assert restrict(perm(2 * b, list(range(2 * b))), ends) == f
    check_group(j, z, u, w, f, delta, h, r, s)


def main():
    rng = Random(287)
    seen = False
    for n in range(1, 10):
        for _ in range(120):
            r = tuple(rng.sample(range(n), n))
            s = sorted(rng.choices(range(n), k=n))
            z = max(v - i for i, v in enumerate(s)) + rng.choice([0, 1, n + 2])
            seen |= compressed(r, [v - z for v in s])
    assert seen
    for b in range(1, 9):
        for w in [1, 2, b + 1]:
            for _ in range(4):
                j, z = (tuple(rng.sample(range(b), b)) for _ in range(2))
                u = perm(b, rng.sample(range(b), b))
                y = mul(power(u, w), inv(j), u, inv(z), inv(power(u, w)))
                build(j, z, y, u, w)
                if b > 1:
                    build(j, z, mul(y, perm(b, (0, 1))), u, w)
    print(
        "Marked subsets, lifted offsets, numerical equations and positive presentations verified."
    )


if __name__ == "__main__":
    main()
