"""Active prism transfer, symbolic compression, singleton forest and signed words."""

from collections import Counter
from itertools import combinations, product
from random import Random

from verify_prism_products import product_test
from verify_prism_windows import indices, nullity
from verify_single_group_walks import normalize
from verify_three_letter_square_root import (
    c,
    inv,
    mul,
    orbits,
    reduce_word,
    reverse,
    simplify,
)


def forest(edges, rng):
    keys = list(edges)
    rng.shuffle(keys)
    owner = {v: v for pair in edges.values() for v in pair}

    def find(x):
        if owner[x] != x:
            owner[x] = find(owner[x])
        return owner[x]

    tree = []
    for x in keys:
        a, b = map(find, edges[x])
        if a != b:
            tree.append(x)
            owner[a] = b
    return tree, {v: find(v) for v in owner}


def perm(n, cycles):
    out = list(range(n))
    for cyc in cycles:
        for i, x in enumerate(cyc):
            out[cyc[i - 1]] = x
    return tuple(out)


def restrict(p, keep):
    return perm(len(p), [[x for x in cyc if x in keep] for cyc in orbits(p)])


def cyclic(word):
    w = reduce_word(word)
    return min((w[k:] + w[:k] for k in range(len(w))), default=())


def original(sig, slots, alpha, gamma, H, E):
    """Recover the original edges as signed words and compare both lists."""
    b, h = len(sig), len(sig[0])
    old = [
        {j: (i, r) for j, r in indices(orbits(p)).items()} for i, p in enumerate(sig)
    ]
    poses = {}
    edges = {}
    for x, (i, j) in enumerate(slots):
        path = [old[i][j]]
        t = (i + 1) % b
        while t != slots[alpha[x]][0]:
            path.append(old[t][j])
            t = (t + 1) % b
        poses[x] = path
        if len(path) == 1:
            assert edges.setdefault(path[0], (E[x],)) == (E[x],)
    for x, path in poses.items():
        if len(path) > 1:
            first = edges.setdefault(path[0], ())
            for t in path[1:-1]:
                assert t not in edges
                edges[t] = ()
            assert path[-1] not in edges
            edges[path[-1]] = reverse(first) + (E[x],)
    assert set(edges) == {e for d in old for e in d.values()}
    parts = [indices(orbits(sig[i - 1], sig[i])) for i in range(b)]
    assert sum(not w for w in edges.values()) == sum(
        len(set(q.values())) for q in parts
    ) - len(set(H.values()))
    assert len({(H[x], i, parts[i][j]) for x, (i, j) in enumerate(slots)}) == len(
        set(H.values())
    )
    for kind, step in enumerate((alpha, gamma)):
        follow = tuple(
            (i + 1) % b * h + (inv(s)[j] if kind else j)
            for i, s in enumerate(sig)
            for j in range(h)
        )
        lhs = [
            cyclic(y for x in w for y in edges[old[x // h][x % h]])
            for w in orbits(follow)
        ]
        rhs = [cyclic(E[x] for x in w) for w in orbits(step)]
        assert sorted(lhs) == sorted(rhs)


def rotations(slots, R, alpha, gamma, eta, H, E, rng):
    """Subdivide the walks, test both local rotations and read them back."""
    n = len(slots)
    v = len(set(H.values()))
    graph = {}
    for x in range(n):
        edge = H[x], H[alpha[x]]
        assert graph.setdefault(E[x], edge) == edge
    halves = []
    orders = []
    seq = [[(k, x) for x in w] for k, p in enumerate((alpha, gamma)) for w in orbits(p)]
    rng.shuffle(seq)
    for w in seq:
        r = rng.randrange(len(w))
        w[:] = w[r:] + w[:r]
    flat = [item for w in seq for item in w]
    slot = {item: i for i, item in enumerate(flat)}
    F = [i for i, (k, x) in enumerate(flat) if not k]
    row = perm(2 * n, [[slot[item] for item in w] for w in seq])
    read = {}
    for j, cyc in enumerate(orbits(eta)):
        a, b = graph[j + 1]
        halves.extend(((a, v + j), (b, v + j)))
        order = [slot[k, x] for x in cyc for k in (0, 1)]
        flip = slots[cyc[0]][0] % 2
        start = order[::-1] if flip else order
        orders.extend(([2 * i for i in start], [2 * i + 1 for i in reversed(start)]))
        assert len(cyc) == 1 or slots[alpha[cyc[0]]][0] % 2 != flip
        # Read by F marks and order bit, independent of the first position.
        m = rng.randrange(len(start))
        restored = start[m:] + start[:m]
        if flip:
            restored.reverse()
        for i, x in enumerate(restored):
            if x in F:
                read[x] = restored[(i + 1) % len(restored)]
    rows = [[2 * (E[x] - 1) + k for _, x in w for k in (0, 1)] for w in seq]
    normalize(v + c(eta), halves, rows, orders)
    assert set(read) == set(F) and set(read.values()) == set(range(2 * n)) - set(F)
    back = {y: x for x, y in read.items()}
    order = tuple(flat[i][1] for i in F)
    pos = {x: j for j, x in enumerate(F)}
    a = tuple(pos[row[i]] for i in F)
    g = tuple(pos[back[row[read[i]]]] for i in F)
    assert a == mul(inv(order), alpha, order)
    assert mul(a, inv(g)) == mul(inv(order), R, order)
    return graph


def gap(R, alpha, gamma, L, H, E, graph, rng, stats):
    if not L:
        return
    n = len(R)
    left = sorted(L)
    rest = set(range(n)) - L
    v = len(set(H.values()))
    K = {alpha[x] for x in L}
    inner = {E[x]: graph[E[x]] for x in rest}
    tree, comp = forest(inner, rng)
    owner = {x: comp.get(H[x], H[x]) for x in range(n)}
    v0 = len(set(owner.values()))
    assert len(tree) == v - v0
    stats["disconnected cuts"] += v0 > 1
    stats["nonempty remainder"] += bool(rest)

    def path(f, x):
        w = ()
        while x not in L:
            w += (E[x],)
            x = f[x]
        return x, w

    P = {k: path(alpha, k) for k in K}
    Q = {k: path(gamma, inv(R)[k]) for k in K}
    ip = {P[k][0]: k for k in K}
    assert set(ip) == L == {Q[k][0] for k in K}
    theta = {i: Q[ip[i]][0] for i in L}
    X, Y = [tuple(left.index(restrict(p, L)[x]) for x in left) for p in (alpha, gamma)]
    d = mul(Y, inv(X))
    assert all(
        left[d[j]] == theta[x] and owner[theta[x]] == owner[x]
        for j, x in enumerate(left)
    )
    assert all(ip[left[X[j]]] == alpha[x] for j, x in enumerate(left))
    o = len(orbits(X, Y))
    assert c(X) + c(Y) + c(d) == len(L) + 2 * o and c(d) == o + v0 - 1
    joint = indices(orbits(X, Y))
    connectors = {w[0]: ((0, joint[w[0]]), (1, owner[left[w[0]]])) for w in orbits(d)}
    assert len(forest(connectors, rng)[0]) == len(connectors)
    # Internal signed words independent of registration.
    inside = [
        tuple(E[x] for x in w)
        for p in (alpha, gamma)
        for w in orbits(p)
        if L.isdisjoint(w)
    ]
    boundary = {i: reverse(P[k][1]) + Q[k][1] for i, k in ip.items()}
    local = inside + [tuple(y for j in w for y in boundary[left[j]]) for w in orbits(d)]
    assert sum(map(len, local)) == 2 * len(rest)
    assert (
        nullity(len(graph) + 1, ([abs(x) for x in w] for w in local))
        == 1 + len(L) + v - v0
    )

    xx, yy = indices(orbits(X)), indices(orbits(Y))
    T = forest({E[x]: ((0, xx[j]), (1, yy[j])) for j, x in enumerate(left)}, rng)[0]
    pins = {E[x] for x in L} - set(T)
    assert len(pins) == v0 - 1
    assert len(forest({x: graph[x] for x in pins | set(tree)}, rng)[0]) == v - 1
    words = []
    for p in (alpha, gamma):
        for w in orbits(p):
            row = tuple(E[x] for x in w if E[x] not in pins)
            words.append(row if p is alpha else reverse(row))
    for x in T:
        a, b = [[i for i, w in enumerate(words) if s in w] for s in (x, -x)]
        assert len(a) == len(b) == 1 and a != b
        s, t = words[a[0]], words[b[0]]
        i, j = s.index(x), t.index(-x)
        words = [w for k, w in enumerate(words) if k not in (a[0], b[0])]
        words.append(s[i + 1 :] + s[:i] + t[j + 1 :] + t[:j])
    assert len(words) == o + len(inside)
    assert Counter(x for w in words for x in w) == Counter(
        t * E[x] for x in rest for t in (-1, 1)
    )
    assert (
        nullity(len(graph) + 1, ([abs(x) for x in w] for w in words))
        == 1 + len(L) + v - v0
    )
    stats["solved signed examples"] += not simplify(words + [(x,) for x in tree])


def check(sig, rng, stats):
    dim = product_test(sig)[0]
    b = len(sig)
    slots = [(i, j) for i, q in enumerate(sig) for j in range(len(q)) if j != q[j]]
    n = len(slots)
    pos = {x: i for i, x in enumerate(slots)}
    R = tuple(pos[i, sig[i][j]] for i, j in slots)
    alpha = tuple(
        next(pos[(i + k) % b, j] for k in range(1, b + 1) if ((i + k) % b, j) in pos)
        for i, j in slots
    )
    gamma = mul(inv(R), alpha)
    marks = {x for x, (i, j) in enumerate(slots) if ((i + 1) % b, j) not in pos}
    eta = restrict(R, set(range(n)) - marks)
    A = mul(alpha, eta, inv(alpha))
    H = indices(orbits(R, A))
    E = {x: i + 1 for x, i in indices(orbits(eta)).items()}
    v = len(set(H.values()))
    assert c(mul(eta, inv(R))) == n + c(R) - c(eta)
    assert c(mul(R, A)) == n + 2 * v - c(R) - c(eta)
    rows = [[E[i] - 1 for i in w] for p in (alpha, gamma) for w in orbits(p)]
    assert nullity(c(eta), rows) - v + 1 == dim
    original(sig, slots, alpha, gamma, H, E)
    graph = rotations(slots, R, alpha, gamma, eta, H, E, rng)
    stats["compressed"] += 1
    if not dim:
        assert n + 2 - c(R) - c(alpha) - c(gamma) <= c(mul(R, A)) - v
        fixed = {i for i in range(n) if eta[i] == i}
        for L in (marks, fixed, {x for x in fixed if rng.randrange(2)}):
            gap(R, alpha, gamma, L, H, E, graph, rng, stats)
        stats["binary passes"] += 1
        stats["mixed cycle"] += any(1 < len(set(w) - marks) < len(w) for w in orbits(R))


def main():
    rng = Random(47075)
    stats = Counter()
    for h, b in ((2, 4), (3, 4), (3, 6)):
        row = tuple(range(h))
        ops = [row]
        for i, j in combinations(row, 2):
            ops.append(perm(h, [(i, j)]))
        for sig in product(ops, repeat=b):
            if len(orbits(*sig)) == 1:
                check(sig, rng, stats)
    for h in (3, 5, 8):
        f = tuple(range(1, h)) + (0,)
        u = perm(h, [(0, 1)])
        z = perm(h, [tuple(range(h - 1))])
        for sig in ((f, inv(f)) * 3, (u, u, f, inv(f)), (z, inv(z), f, inv(f))):
            check(sig, rng, stats)
    assert all(stats.values())
    print(dict(stats))


if __name__ == "__main__":
    main()
