"""Decode both sorts of outside darts from mixed vertex covers of scalar charts."""

from random import Random

from verify_masked_successor_inverse import binary_rank, cycles, inverse, mul
from verify_one_sided_scalar_components import parts, rotation


def check(psi, t, rng):
    m = len(t)
    n = 4 * m
    sq = mul(t, t)
    fixed = [(4 * i, 4 * sq[i] + 2) for i in range(m)]
    moving = [(4 * i + 3, 4 * t[i] + 1) for i in range(m)]
    edge = rotation([list(e) for e in fixed + moving], n)
    full = parts(psi, fixed + moving)
    if len(cycles(psi)) + len(cycles(mul(psi, edge))) != 2 * m + 2 * len(set(full)):
        return (0, 0, 0)
    q = parts(psi, fixed)
    mark = {q[e[rng.randrange(2)]] for e in moving}
    forest = {}
    components = {v: v for v in q}
    for i, (a, b) in enumerate(moving):
        v, w = components[q[a]], components[q[b]]
        if v != w:
            forest[i] = (q[a], q[b])
            components = {j: v if c == w else c for j, c in components.items()}
    while True:
        leaves = {v for v in set(q) - mark if sum(v in e for e in forest.values()) == 1}
        if not leaves:
            break
        forest = {i: e for i, e in forest.items() if leaves.isdisjoint(e)}
    used = {full[i] for i in range(n) if q[i] in mark}
    assert len(forest) <= 2 * (len(mark) - len(used))
    core_edges = fixed + [moving[i] for i in forest]
    comp = parts(psi, core_edges)
    centers = {comp[i] for i in range(n) if q[i] in mark}
    internal = rotation([list(e) for e in core_edges], n)
    faces = cycles(mul(psi, internal))
    ind = {x: j for j, f in enumerate(faces) for x in f}
    sites = {x for x in range(n) if x % 2}
    anchors = {x for x in sites if comp[x] in centers and comp[edge[x]] in centers}
    outs = sites - {x for x in sites if comp[x] in centers}
    r = list(range(n))
    for c in set(comp) - centers:
        block = {x for x in outs if comp[x] == c}
        if not block:
            continue
        paired = {edge[x] for x in block}
        assert {ind[x] for x in block} == {ind[min(block)]}
        assert {ind[x] for x in paired} == {ind[min(paired)]}
        f = [x for x in faces[ind[min(block)]] if x in block]
        g = [x for x in reversed(faces[ind[min(paired)]]) if x in paired]
        for j in range(len(f)):
            r[f[j - 1]] = f[j]
            r[g[j - 1]] = g[j]
    jp = rotation([[4 * i + 1, 4 * i + 3] for i in range(m)], n)
    p = tuple(4 * sq[x // 4] + 3 if x % 4 == 3 else x for x in range(n))
    b = rotation([list(e) for e in moving], n)
    d = mul(p, b)
    second = mul(p, r, inverse(p))
    assert mul(b, r, b) == tuple(r)
    assert second == mul(d, r, inverse(d)) and mul(d, jp) == mul(jp, d)
    seen = {x: d[x] for x in anchors}
    todo = list(seen)
    while todo:
        x = todo.pop()
        y = seen[x]
        for a, z in ((r[x], second[y]), (jp[x], jp[y]), (y, 4 * sq[x // 4] + x % 4)):
            if a not in seen:
                seen[a] = z
                todo.append(a)
    assert all(d[x] == y for x, y in seen.items())
    orbs = parts(r, list(enumerate(d)) + list(enumerate(jp)))
    vs = parts(psi, [])
    hubs = {v: i for i, v in enumerate(sorted(set(vs)))}
    rows = []
    for i in range(m):
        summands = [
            4 * i,
            4 * sq[i] + 2,
            4 * i + 3,
            4 * sq[i] + 1,
            4 * t[i] + 3,
            4 * t[i] + 1,
        ]
        row = 0
        for x in summands:
            row ^= 1 << hubs[vs[x]]
        rows.append(row)
    defect = len(hubs) - binary_rank(rows) - len(set(full))
    miss = {orbs[x] for x in sites if x not in seen}
    for val in miss:
        pot = {comp[x] for x in outs if orbs[x] == val}
        assert pot and pot.isdisjoint(centers)
        for x in sites:
            assert ((comp[x] in pot) ^ (comp[b[x]] in pot)) == (orbs[x] == val)
    assert len(miss) <= defect
    return (
        1,
        int(defect == 0),
        int(any(x % 4 == 1 for x in outs) and any(x % 4 == 3 for x in outs)),
    )


def main():
    rng = Random(170733)
    totals = [0, 0, 0]
    for m in (2, 4, 7, 13, 28):
        for _ in range(75):
            t = tuple(rng.sample(range(m), m))
            sq = mul(t, t)
            fan = [[4 * i, 4 * sq[i] + 2] for i in range(m)]
            outside = []
            anchor = {row[0] for row in cycles(t)}
            free = list(set(range(m)) - anchor)
            rng.shuffle(free)
            while free:
                width = rng.randint(1, 5)
                batch, free = free[:width], free[width:]
                outer, inner = [], []
                for i in batch:
                    a, b = 4 * i + 3, 4 * t[i] + 1
                    if rng.randrange(2):
                        a, b = b, a
                    outer.append(a)
                    inner.append(b)
                outside.append(outer)
                fan.append(inner[::-1])
            fan.extend([4 * i + 3, 4 * t[i] + 1] for i in anchor)
            rng.shuffle(fan)
            outside.append([x for row in fan for x in row])
            for psi in (
                rotation(outside, 4 * m),
                tuple(rng.sample(range(4 * m), 4 * m)),
            ):
                totals = [
                    a + b for a, b in zip(totals, check(psi, t, rng), strict=True)
                ]
    assert totals[1] >= 375 and totals[2] > 50
    print(
        f"Verified {totals[0]} plane mixed-cover records, including {totals[1]} "
        f"with zero binary defect and {totals[2]} with both sorts of outside dart."
    )


if __name__ == "__main__":
    main()
