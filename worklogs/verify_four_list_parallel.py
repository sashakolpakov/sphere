"""Check the four-list count via the parallel classes on both colours."""

import itertools as it
from collections import Counter, defaultdict
from random import Random

from verify_bank_parity import labels, lift, matching, prefixes
from verify_binary_four_return_rank import rank
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def diagram(r, t):
    m = len(r)
    p = tuple(range(1, 2 * m)) + (0,)
    d = tuple(range(1, m)) + (0,)
    f, g = inv(r), mul(inv(d), t)
    F, E = matching(f), matching(g)
    w = mul(inv(p), F)
    lab = labels(w)
    # Each slot i has copies 2i (E) and 2i+1 (F).
    mate = tuple(2 * (F if z % 2 else E)[z // 2] + z % 2 for z in range(4 * m))
    rot = tuple(2 * w[z // 2] if z % 2 else z + 1 for z in range(4 * m))
    assert c(rot) + c(mate) + c(mul(rot, mate)) == 4 * m + 2
    assert o(rot, mate) == 1
    perm = list(range(4 * m))
    for vertex in orbs(rot):
        groups = defaultdict(list)
        for z in vertex:
            groups[lab[mate[z] // 2]].append(z)
        u = cyc(4 * m, *groups.values())
        for z in vertex:
            perm[z] = u[z]
        assert c(mul(inv(u), cyc(4 * m, vertex))) + c(u) == 8 * m + 1 - len(vertex)
    perm = tuple(perm)
    assert mul(mate, perm, mate) == inv(perm)

    def edges(q):
        return [(lab[i], lab[q[i]]) for i in range(0, 2 * m, 2)]

    src, dst = edges(F), edges(E)
    assert len(set(src)) == m
    l = len(set(dst) - set(src))
    assert c(perm) == 2 * (m + l)
    return d, f, g, w, src, dst, l, perm, mate


def check(r, t, x, data, stats):
    m = len(r)
    d, f, g, w, src, dst, l, perm, mate = data
    rows = [
        sum(1 << i for i in v)
        for z in (x, mul(r, x), mul(t, x), mul(r, inv(d), t, x))
        for v in orbs(z)
    ]
    if rank(rows) != m:
        return
    u = lift(f, g, x)
    count = o(u, w)
    cols = []
    for i in range(m):
        row = 0
        for z in src[i] + dst[x[i]]:
            row ^= 1 << z
        cols.append(row)
    assert rank(cols) == m + 1 - count
    local = cyc(4 * m, *((2 * i + 1, 2 * u[i]) for i in range(2 * m)))
    assert mul(mate, local, mate) == local
    comps = orbs(perm, local)
    size = len(comps) // 2
    assert len(comps) == 2 * size
    assert 0 <= size + 1 - count <= max(0, l - 1)
    stats["verified"] += 1
    stats["positive exponent"] += size + 1 > count
    stats["disconnected"] += count > 2
    # Extend a single incidence image per component by both local operations.
    out = {}
    rev = inv(perm)
    for v in comps:
        i = v[0]
        if i // 2 % 2:
            continue
        todo = [i]
        out[i] = mate[i]
        for a in todo:
            for b, h in ((perm[a], rev[out[a]]), (local[a], local[out[a]])):
                if b not in out:
                    out[b] = h
                    todo.append(b)
                assert out[b] == h
        assert set(todo) == set(v)
    assert len(out) == 2 * m and all(out[z] == mate[z] for z in out)


def check_group(r, t, x, data, stats):
    d, f, g, w, src, dst, _, _, _ = data
    m = len(r)
    u = lift(f, g, x)
    olist = labels(u, w)
    if c(u) + c(mul(inv(w), u)) != m - 1 + 2 * len(set(olist)):
        return
    # The components of the functional graph are the edges of Delta.
    ids = {i: i for i in src + dst}
    for i, a in enumerate(src):
        s, b = ids[a], ids[dst[x[i]]]
        ids = {j: s if v == b else v for j, v in ids.items()}
    forest = {z: z for z in olist}
    extra = []
    for a, b in sorted(set(ids.values())):
        e, h = forest[olist[a]], forest[olist[b]]
        if e == h:
            extra.append((a, b))
        else:
            forest = {i: e if v == h else v for i, v in forest.items()}
    assert len(set(forest.values())) == 1
    ident = (0, 1, 2)
    group = list(it.permutations(ident))
    reduced = 0
    for g0 in it.product(group, repeat=len(extra)):
        vals = dict(zip(extra, g0))
        potential = {src[0][0]: ident}
        for _ in range(m):
            for a, b in src:
                q = vals.get(ids[a, b], ident)
                if a in potential:
                    potential[b] = mul(inv(q), potential[a])
                elif b in potential:
                    potential[a] = mul(q, potential[b])
        reduced += all(
            mul(potential[a], inv(potential[b])) == vals.get(ids[a, b], ident)
            for a, b in src + dst
        )
    rows = [v for z in (x, mul(r, x), mul(t, x), mul(r, inv(d), t, x)) for v in orbs(z)]
    # Remove forced singleton values before enumerating assignments.
    live = set(range(m))
    for _ in range(m):
        for row in rows:
            q = live.intersection(row)
            if len(q) == 1:
                live -= q
    raw = 0
    for assignment in it.product(group, repeat=len(live)):
        vals = dict(zip(sorted(live), assignment))
        raw += all(mul(*(vals.get(i, ident) for i in row)) == ident for row in rows)
    assert reduced == raw
    stats["group checks"] += 1
    stats["nontrivial characters"] += raw > 1


def main():
    stats = Counter()
    rnd = Random(6351)
    for m in range(1, 6):
        d = tuple(range(1, m)) + (0,)
        nc = prefixes(d)
        for r, t in it.product(nc, nc):
            data = diagram(r, t)
            for x in (
                it.permutations(range(m))
                if m < 5
                else [tuple(rnd.sample(range(m), m)) for _ in range(6)]
            ):
                check(r, t, x, data, stats)
                if m <= 4:
                    check_group(r, t, x, data, stats)
    for h in range(1, 17):
        m = 3 * h
        r = cyc(m, *((i, i + 1) for i in range(0, m, 3)))
        t = cyc(m, *((i, i + 1, i + 2) for i in range(0, m, 3)))
        data = diagram(r, t)
        d = data[0]
        assert data[6] == 0
        assert m - c(mul(inv(r), t)) == h
        assert m - c(mul(r, inv(d), t)) == 2 * h - 1
    assert all(stats.values())
    print(stats)


if __name__ == "__main__":
    main()
