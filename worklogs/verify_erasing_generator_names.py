"""Erasure, comparisons and anonymous readings in complete two-vertex folds."""

from itertools import combinations, pairwise
from random import Random

from verify_complete_fold_lifts import complete
from verify_local_pair_slopes import permutation, roots
from verify_pinned_cycle_products import letters
from verify_transport_folds import inverse as inv
from verify_transport_folds import multiply as mul
from verify_transport_folds import rows
from verify_visible_fold_chains import resolve
from verify_whitehead_pins import components, cycles


def encode(s, t, rng):
    k = mul(s, t)
    z0 = letters(t)
    rename = {i: 2 * i for i in range(len(t))}
    si, ki = inv(s), inv(k)
    sd = mul(k, t)
    r, a, z = {}, {}, {}
    for i in range(len(t)):
        r[rename[i]] = rename[ki[sd[i]]] + 1
        r[rename[ki[i]] + 1] = rename[si[i]]
        a[2 * i] = 2 * ki[i] + 1
        a[2 * ki[i] + 1] = 2 * i
        z[2 * i] = z0[i]
        z[2 * i + 1] = -z0[i]
    th = resolve(r, a, z, dict.fromkeys(z.values(), 1))
    c = {i: a[th[i]] for i in r if i % 2 == 0}
    pair = {i: th[i ^ 1] for i in c}
    assert len(cycles(c)) - len(c) // 2 + len(rows(k)) == 2
    assert len(components(c, pair)) == 1
    tags = rng.sample(range(len(c)), len(c))
    # independent naming of visits, with each theta pair made consecutive
    ix = {i: 2 * tags[i // 2] for i in c}
    ix.update({th[i]: ix[i] + 1 for i in c})

    def remap(f):
        return {ix[i]: ix[j] for i, j in f.items()}

    return (remap(c), remap(pair), remap(r), {ix[i]: j for i, j in z.items()})


def joins(v, edges):
    parts = {x: x for x in v}
    for x, y in edges:
        a, b = parts[x], parts[y]
        if a != b:
            for t in v:
                if parts[t] == b:
                    parts[t] = a
    return parts


def check(data, B, rng):
    c, pair, r, z = data
    psi = {x: pair[x & ~1] + 1 - x % 2 for x in r}
    alpha = {x + 1: c[x] for x in c}
    alpha.update({y: x for x, y in alpha.items()})
    hi = {x for x in r if abs(z[x]) in B}
    low = set(r) - hi
    assert all(z[x] == -z[psi[x]] for x in r)
    base = list(alpha.items()) + [(x, x ^ 1) for x in low] + [(x, psi[x]) for x in hi]
    p = joins(r, base)
    ib = {x: pair[x] if x in hi else x for x in c}
    assert len(set(p.values())) == len(cycles({x: c[ib[x]] for x in c}))
    fixes = []
    for x in sorted(hi):
        if p[x] != p[x ^ 1]:
            fixes.append((x, x ^ 1))
            p = joins(r, base + fixes)
    assert len(set(p.values())) == len(components(c, ib))
    assert len(fixes) <= len(B)
    ids = sorted({z[x] for x in low})
    values = rng.sample(range(len(r) + len(ids)), len(r) + len(ids))
    hub = dict(zip(ids, values[len(r) :], strict=True))
    b = {x: hub[z[x]] - values[x] for x in low}
    dr = {x: values[y] - values[x] for x, y in r.items()}
    known = [
        (x, y, values[y] - values[x])
        for x, y in list(alpha.items()) + [(x, psi[x]) for x in hi] + fixes
    ]
    known.extend((x, x ^ 1, b[x] - b[x ^ 1]) for x in low)
    assert decode(list(r), psi, b, dr, known, rng) == r
    return len(fixes)


def decode(sites, psi, b, dr, known, rng):
    while True:
        graph = {x: [] for x in sites}
        for x, y, v in known:
            graph[x].append((y, v))
            graph[y].append((x, -v))
        tag, d = {}, {}
        for x in sites:
            if x in tag:
                continue
            tag[x], d[x] = x, 0
            todo = [x]
            while todo:
                i = todo.pop()
                for j, w in graph[i]:
                    if j not in tag:
                        tag[j], d[j] = x, d[i] + w
                        todo.append(j)
                    assert d[j] == d[i] + w
        if len(set(tag.values())) == 1:
            lookup = {i: x for x, i in d.items()}
            return {x: lookup[d[x] + dr[x]] for x in sites}
        todo = [
            (psi[x], psi[y])
            for x, y in combinations(b, 2)
            if tag[x] == tag[y]
            and d[x] + b[x] == d[y] + b[y]
            and tag[psi[x]] != tag[psi[y]]
        ]
        x, y = rng.choice(todo)
        known.append((x, y, b[x] - b[y]))


def long_orders(ds):
    sets = []
    j = 0
    for d in ds:
        sets.append(list(range(j, j + 2 * d)))
        j += 2 * d
    t = permutation(sets)
    s = list(inv(mul(t, t)))
    for a in sets:
        i, j = a[:2]
        s[i], s[j] = s[j], s[i]
    for a, b in pairwise(sets):
        i, j = a[0], b[0]
        s[i], s[j] = s[j], s[i]
    s = tuple(s)
    assert len(rows(s)) == 1 and len(rows(mul(s, t))) == len(ds) + 1 and complete(s, t)
    return s, t


def main():
    rng = Random(43131)
    n = used = 0

    def inputs():
        for t, s in roots():
            if complete(s, t) and len(rows(mul(s, t))) == 1 + len(rows(t)):
                yield s, t
        for ds in [[4], [4, 5], [2, 4, 7], [4, 4, 8, 10], [15, 6, 3, 1, 2]]:
            yield long_orders(ds)

    for s, t in inputs():
        data = encode(s, t, rng)
        m = len(rows(t))
        for mask in range(1 << m):
            part = {j + 1 for j in range(m) if mask >> j & 1}
            used += check(data, part, rng)
            n += 1
    assert used > 0
    print(n, "erasure patterns recovered,", used, "repairs")


if __name__ == "__main__":
    main()
