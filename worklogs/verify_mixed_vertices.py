"""Check the signed segment argument for switched cubic permutations."""

from collections import Counter
from random import Random

from verify_cubic_flow_square import flow_basis
from verify_minimum_prefix_rank import res
from verify_third_permutation_alternating import det
from verify_two_hub_rotations import c, cyc, inv, mul, orbs


def components(n, edges):
    p = list(range(n))
    for x, y in edges:
        a, b = p[x], p[y]
        if a != b:
            p = [a if v == b else v for v in p]
    return p


def check(F, A, J, stats):
    m = len(F) // 2
    verts = orbs(F)
    p = len(verts) - 1
    a = m - p
    face = orbs(mul(F, J))
    assert len(face) == a + 1
    idx = {i: j for j, v in enumerate(verts) for i in v}
    mixed = {j for j, v in enumerate(verts) if min(v) < m <= max(v)}
    d = len(mixed)
    assert d
    sg = lambda x: 1 if x >= m else -1
    es = [(idx[i], idx[J[i]]) for i in range(m)]
    pure = [(x, y) for x, y in es if x not in mixed and y not in mixed]
    R = len(pure)
    L = sum(x in mixed and y in mixed for x, y in es)
    proj = components(p + 1, pure)
    beta = R - p - 1 + len(set(proj))
    nodes = {}
    for i, (x, y) in enumerate(es):
        val = (
            (0, i)
            if x in mixed and y in mixed
            else (1, proj[x if x not in mixed else y])
        )
        nodes[i] = nodes[J[i]] = val
    other = {v: j + len(face) for j, v in enumerate(sorted(set(nodes.values())))}
    segs = []
    exc = 0
    for j, z in enumerate(face):
        exception = sum(map(sg, z)) % 3 != 0
        exc += int(exception)
        starts = [h for h, i in enumerate(z) if idx[i] in mixed]
        assert len(starts) >= 2 - int(exception)
        ext = z + z
        before = len(segs)
        for h, k in zip(starts, starts[1:] + [starts[0] + len(z)]):
            seg = ext[h:k]
            assert len({nodes[i] for i in seg}) == 1
            sumseg = sum(map(sg, seg))
            assert abs(sumseg) <= 1
            segs.append((j, other[nodes[seg[0]]], sumseg))
        if not exception and any(v for _, _, v in segs[before:]):
            assert len(starts) >= 3
    assert exc == 2
    assert len(segs) == m + L - R
    for node in other.values():
        assert sum(q for _, y, q in segs if y == node) == 0
    hc = components(len(face) + len(other), [(x, y) for x, y, _ in segs])
    assert len(set(hc)) == 1
    ell = len(segs) - len(hc) + 1
    assert ell == d - 1 - beta
    n = len({x for x, _, z in segs if z})
    assert n >= L + 1 - ell
    assert R + beta <= p - a + d

    groups = orbs(A)
    for choice in (0, 1):
        known = mixed.union(e[choice] for e in pure)
        assert all(x in known or y in known for x, y in es)
        init = len(known)
        while True:
            prev = len(known)
            for block in groups:
                if any(idx[i] in known and idx[J[i]] in known for i in block):
                    for i in block:
                        assert idx[i] in known or idx[J[i]] in known
                        known.update((idx[i], idx[J[i]]))
            if prev == len(known):
                break
        assert len(known) == p + 1
        stats["propagation"] += int(init < p + 1)
    if p == a:
        leaf_check(F, A, J, stats)
    stats["actions"] += 1
    stats["one mixed"] += int(d == 1)
    stats["long block"] += int(any(len(g) > 2 for g in groups))
    stats["charged ordinary"] += int(n > 2)
    stats["positive cycle rank"] += int(ell > 0)
    stats["pure edge"] += int(R > 0)


def leaf_check(F, A, J, stats):
    m = len(F) // 2
    p = m // 2
    verts = orbs(F)
    assert len(verts) == p + 1
    V = {i: j for j, z in enumerate(verts) for i in z}
    classes = {}
    cls = {}
    leaves = 0
    for side in (0, 1):
        adj = [[] for z in verts]
        for i in range(side * m, side * m + m):
            x, y = V[i], V[A[i]]
            z = (side, min(x, y), max(x, y)) if x != y else None
            cls[i] = classes.setdefault(z, len(classes) + 1) if z else 0
            adj[x].append(y)
        leaves += sum(all(x == y for y in adj[x]) for x in range(p + 1))
    edges = []
    local = []

    def node(i):
        return 2 * (cls[i] - 1) + int(V[i] > V[A[i]])

    for i in range(m):
        x, y = cls[i], cls[J[i]]
        if i < A[i]:
            edges.append((x, y))
        if x and y:
            local.append((node(i), node(J[i])))
    g = components(len(classes) + 1, edges)
    h = components(2 * len(classes), local)
    r = len(classes) - p
    assert 0 <= r <= 2 * (leaves - 2)
    assert len(set(g)) == 1 + r
    for comp in set(g) - {g[0]}:
        assert len({h[node(i)] for i in cls if g[cls[i]] == comp}) == 2
    # Decode by local order and repeated applications of J.
    known = {}
    need = []
    hit = {g[0]}
    for i, val in cls.items():
        if not val or g[val] not in hit:
            hit.add(g[val])
            need.append((i, A[i]))
    for i, j in need:
        if i in known:
            assert j == known[i]
            continue
        known[i] = j
        known[j] = i
        need.append((J[i], J[j]))
        if cls[i]:
            x = [t for t in verts[V[i]] if cls[t] == cls[i]]
            y = [t for t in verts[V[j]] if cls[t] == cls[i]]
            assert len(x) == len(y)
            for q, t in enumerate(x):
                need.append((t, y[(y.index(j) + x.index(i) - q) % len(y)]))
    assert tuple(known[i] for i in range(2 * m)) == A
    stats["checked projections"] += 1
    stats["free components"] += r
    stats["positive tail"] += int(r > 0)


def run(u, w, P, stats):
    k = len(P)
    p = k - c(P)
    T = mul(inv(w), u)
    assert c(T) == 1 and c(mul(inv(P), T)) == p + 1
    Q = mul(inv(u), P, u)
    if c(mul(T, Q)) != p + 1:
        return
    v = mul(inv(P), w, P)
    if c(mul(inv(v), u)) != p + 1:
        return
    basis = flow_basis(u, w)
    D = [[row[i] - row[z[0]] for row in basis] for z in orbs(P) for i in z[1:]]
    if abs(det(D)) != 1:
        return
    F = tuple(k + i for i in u) + inv(v)
    A = P + tuple(k + i for i in inv(P))
    J = tuple(range(k, 2 * k)) + tuple(range(k))
    keep = [i for i, x in enumerate(A) if x != i]
    check(res(F, keep), res(A, keep), res(J, keep), stats)


def main():
    rng = Random(37120)
    stats = Counter()
    u = (0, 2, 3, 1, 5, 6, 4, 8, 9, 7, 11, 12, 10)
    v = (4, 11, 12, 6, 8, 5, 9, 1, 0, 3, 2, 7, 10)
    P = cyc(13, (0, 12), (2, 4), (3, 11), (7, 9))
    run(u, mul(P, v, P), P, stats)
    assert stats["positive tail"]
    for k in (7, 13, 19):
        I = list(range(k))
        p = (k - 1) // 3
        for _ in range(1800):
            rng.shuffle(I)
            u = cyc(k, *(I[j : j + 3] for j in range(1, k, 3)))
            rng.shuffle(I)
            w = cyc(k, *(I[j : j + 3] for j in range(1, k, 3)))
            T = mul(inv(w), u)
            if c(T) != 1:
                continue
            order = orbs(T)[0]
            for _ in range(15):
                rng.shuffle(I)
                names = sorted(I[: 2 * p])
                pairs = cyc(
                    k, *[(order[i], order[j]) for i, j in zip(names[::2], names[1::2])]
                )
                run(u, w, pairs, stats)
                long = cyc(k, tuple(order[i] for i in sorted(I[: p + 1])))
                run(u, w, long, stats)
    print(stats)


if __name__ == "__main__":
    main()
