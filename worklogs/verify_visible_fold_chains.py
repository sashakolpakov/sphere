"""Targeted checks for visible-links-in-complete-folds-of-the-cubic-mother.md. Run with PYTHONPATH=worklogs."""

from itertools import combinations

from verify_complete_fold_lifts import complete
from verify_local_pair_slopes import roots
from verify_pinned_cycle_products import letters
from verify_transport_folds import inverse as inv
from verify_transport_folds import multiply as mul
from verify_transport_folds import rows
from verify_whitehead_pins import components, cycles, fold, inverse


def check_nc(orders, lab):
    for row in orders:
        for i, j, k, l in combinations(row, 4):
            if lab[i] == lab[k] and lab[j] == lab[l] and lab[i] != lab[j]:
                return False
    return True


def merge(rep, x, y):
    a, b = rep[x], rep[y]
    if a == b:
        return False
    for t in rep:
        if rep[t] == b:
            rep[t] = a
    return True


def resolve(r, a, z, sign):
    count, first = fold(r, a, z, sign)
    assert count == 2
    if first is None:
        assert all(r[r[i]] == i != r[i] for i in r)
        return r.copy()
    x, y = first
    rr = r.copy()
    rr[x], rr[y] = rr[y], rr[x]
    left = next(c for c in components(rr, a) if x ^ 1 not in c)
    ins = {d for d in left if z[d] == z[x]}
    drop = ins | {d ^ 1 for d in ins}
    u, v = ((i if sign[z[x]] == 1 else r[i]) ^ 1 for i in first)
    rr[u], rr[v] = rr[v], rr[u]
    flags = sign.copy()
    if sign[z[x]] == 1:
        ri = inverse(rr)
        for d in left:
            rr[d] = ri[d]
            if d not in ins and d ^ 1 not in left:
                flags[z[d]] = flags[-z[d]] = -sign[z[d]]
    rr = {d: rr[d] for d in rr if d not in drop}
    aa = {}
    for d in rr:
        w = a[d]
        while w in drop:
            w = a[w ^ 1]
        aa[d] = w
    local = resolve(rr, aa, z, flags)
    prev = len(components(local, aa))
    for d in ins:
        w = a[d]
        while w not in ins:
            w = a[local[w]]
        local[d] = w
        local[d ^ 1] = w ^ 1
    assert all(local[i] != i == local[local[i]] for i in r)
    assert all(local[i ^ 1] == local[i] ^ 1 for i in r)
    assert all((local[i] ^ i) & 1 for i in r)
    assert check_nc(cycles(r), {i: min(i, local[i]) for i in r})
    assert len(components(a, local)) == prev + len(ins) // 2
    return local


def test(orders, words):
    r = {x: y for row in orders for x, y in zip(row, row[1:] + row[:1])}
    a = {}
    z = {}
    p = 0
    for word in words:
        for j, h in enumerate(word):
            u = p + 2 * j
            v = p + 2 * ((j - 1) % len(word)) + 1
            a[u], a[v] = v, u
            z[u], z[u + 1] = h, -h
        p += 2 * len(word)
    theta = resolve(r, a, z, dict.fromkeys(z.values(), 1))
    c = {i: a[theta[i]] for i in r if not i % 2}
    pair = {i: theta[i ^ 1] for i in c}
    assert all(pair[pair[i]] == i for i in c)
    assert len(components(c, pair)) == 1
    f = {i: c[pair[i]] for i in c}
    assert f == {i: a[i ^ 1] for i in c}
    assert len(cycles(c)) - len(c) // 2 + len(cycles(f)) == 2
    l = {i: min(i, theta[i]) for i in r}
    g = {d: j for j, row in enumerate(components(a, theta)) for d in row}
    steps = []
    while len(set(l.values())) > len(orders):
        todo = []
        for row in orders:
            for x, y in combinations(row, 2):
                if g[x] != g[y] or l[x] == l[y]:
                    continue
                trial = l.copy()
                merge(trial, x, y)
                merge(trial, x ^ 1, y ^ 1)
                if check_nc(orders, trial):
                    todo.append((x, y))
        x, y = min(todo)
        assert merge(l, x, y)
        assert merge(l, x ^ 1, y ^ 1)
        assert merge(g, x ^ 1, y ^ 1)
        steps.append((x, y))
    assert len(set(g.values())) == 1
    return len(steps)


test(
    [[0, 11, 4, 19, 6, 15], [1, 10, 5, 18, 7, 14], [2, 13, 8, 17], [3, 12, 9, 16]],
    [[1, 2, 1, 1, 2], [-1, -2, -1], [-2, -1]],
)
test([[0, 7], [1, 6], [2, 5], [3, 4]], [[1, 2], [-2], [-1]])
sat = [0, 1, 2, 3, 3, 2, 1, 0]
assert check_nc([list(range(8))], sat)
assert merge(sat, 1, 2)
assert check_nc([list(range(8))], sat)
assert merge(sat, 0, 3)
assert not check_nc([list(range(8))], sat)


def check_signed_rotations():
    seen = set()
    for t, s in roots():
        k = mul(s, t)
        if not complete(s, t) or len(rows(k)) != 1 + len(rows(t)):
            continue
        w = rows(k)
        word_sites = [i for cycle in w for i in cycle]
        rename = {i: 2 * j for j, i in enumerate(word_sites)}
        si = inv(s)
        sd = mul(k, t)
        ki = inv(k)
        z = letters(t)
        r = {}
        for i in range(len(t)):
            r[rename[i]] = rename[ki[sd[i]]] + 1
            r[rename[ki[i]] + 1] = rename[si[i]]
        steps = test(cycles(r), [[z[i] for i in c] for c in w])
        assert steps == len(t) // 2 - len(rows(t))
        seen.update(map(len, rows(t)))
    assert seen == {2, 4, 6}
    print(
        "Resolutions, visible forests and local comparisons passed at degrees",
        sorted(seen),
    )


if __name__ == "__main__":
    check_signed_rotations()
