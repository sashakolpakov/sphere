"""Check the involutive bank formula, side graphs and cubic inverse."""

from collections import Counter, defaultdict
from random import Random

from verify_batched_rotation_faces import UnionFind, cyclic_reduce, invert_word
from verify_residue_complements import clock, cycles, from_cycles, inv, mul, prefix
from verify_six_tree_batches import cc, summary, transitive


def canonical(row):
    w = cyclic_reduce(k for k in row if k)
    return min(
        (v[i:] + v[:i] for v in (w, invert_word(w)) for i in range(len(v))),
        default=(),
    )


def words(p, t):
    return [tuple(t[i] for i in c if t[i]) for c in cycles(p)]


def signed(p, t):
    return Counter(w for row in words(p, t) if (w := canonical(row)))


def pair(a):
    return from_cycles([(2 * i + 1, 2 * j) for i, j in enumerate(a)])


def banks(a, b):
    return tuple(v for i, j in zip(a, b, strict=True) for v in (2 * i, 2 * j + 1))


def opposite(q):
    return tuple(q[2 * i + 1] // 2 for i in range(len(q) // 2))


def involution(p, perfect=False):
    return all(p[j] == i and (not perfect or i != j) for i, j in enumerate(p))


def reversal(lam, rng, perfect=False):
    # Pair cycles of each length or choose a reflection within a single cycle.
    bysize = defaultdict(list)
    for c in cycles(lam):
        bysize[len(c)].append(c)
    u = [-1] * len(lam)
    for d, lst in bysize.items():
        rng.shuffle(lst)
        while lst:
            c = lst.pop()
            e = lst.pop() if perfect or (lst and rng.randrange(3)) else c
            k = rng.randrange(d)
            for j, i in enumerate(c):
                l = e[(k - j) % d]
                u[i], u[l] = l, i
    u = tuple(u)
    assert involution(u, perfect)
    assert mul(u, lam, u) == inv(lam)
    return u


def signed_generators(lam, u):
    t = [0] * len(lam)
    g = 0
    for c in cycles(lam):
        if t[c[0]] or u[c[0]] in c:
            continue
        g += 1
        for i in c:
            t[i], t[u[i]] = g, -g
    return tuple(t), g


def check_graphs(a, b, lam, u, v, t, g):
    # Pin a local side forest on each shore; add an independent free part.
    m = len(a)
    ranks = []
    count = []
    relative = []
    tree = UnionFind(2 * m)
    both = UnionFind(2 * m)
    for j, (p, f) in enumerate(((a, u), (inv(b), v))):
        side = UnionFind(m)
        for perm in (p, lam):
            for i, k in enumerate(perm):
                side.join(i, k)
                tree.join(j * m + i, j * m + k)
                both.join(j * m + i, j * m + k)
        nodes = len({side.root(i) for i in range(m)})
        count.append(nodes)
        assert cc(p) + cc(lam) + cc(mul(p, lam)) == m + 2 * nodes
        removed = set()
        for c in cycles(lam):
            i = c[0]
            k = u[i]
            assert side.root(k) == side.root(v[i])
            if side.join(i, k):
                removed.add(abs(t[i]))
            both.join(j * m + i, j * m + k)
        ranks.append(len(removed))
        for row in words(mul(p, f), t):
            relative.append(
                tuple(
                    (1 if x > 0 else -1) * (j * g + abs(x))
                    for x in row
                    if x and abs(x) not in removed
                )
            )
    assert sum(count) == cc(lam) + 1
    free = 0
    for c in cycles(lam):
        i = c[0]
        assert tree.join(i, m + i)
        if t[i] >= 0 and not both.join(i, m + i):
            free += 1
    assert free == sum(ranks) - g
    # Unused side-forest variables are placeholders. Renumber even if a variable
    # does not occur in any nonempty reduced word.
    if g <= 4:
        raw = words(mul(a, u), t) + words(mul(inv(b), v), t)
        keep = sorted({abs(x) for row in relative for x in row})
        assert len(keep) + free == g
        names = {x: i + 1 for i, x in enumerate(keep)}
        rel = [
            tuple((1 if x > 0 else -1) * names[abs(x)] for x in row) for row in relative
        ]
        assert summary(g, raw) == summary(g, rel)
    return free


def test_banks(a, b, lam, u):
    m = len(a)
    s = mul(a, b)
    rho = mul(a, lam)
    assert cc(s) == 1 and prefix(a, s) and prefix(rho, s)
    v = mul(lam, u)
    assert involution(u) and involution(v)
    x = mul(a, v, inv(a))
    p = banks(x, u)
    q, r = pair(a), pair(rho)
    y = tuple(i + 1 if i % 2 == 0 else 2 * s[i // 2] for i in range(2 * m))
    assert cc(y) == 1
    assert involution(q, True) and involution(r, True)
    assert prefix(q, y) and prefix(r, y)
    assert mul(p, r) == mul(q, p)
    w = mul(y, q)
    last = mul(w, p)
    assert w == banks(mul(a, b, inv(a)), a)
    # Full clock and the two coefficients suffice to read the signed data.
    assert opposite(q) == a and opposite(r) == rho
    assert mul(inv(opposite(q)), opposite(r)) == lam
    assert tuple(p[2 * i + 1] // 2 for i in range(m)) == u
    t, g = signed_generators(lam, u)
    assert involution(p, True) == all(t)
    assert involution(w) == (involution(a) and involution(b))
    # Restore numerical names and verify the forced reflection and cycle types.
    assert tuple(mul(q, r)[2 * i + 1] // 2 for i in range(m)) == lam
    if involution(w):
        assert sum(i == j for i, j in enumerate(w)) == 2
        root = next(i for i, j in enumerate(w) if i == j)
        order = [root]
        for _ in range(2 * m - 1):
            order.append(y[order[-1]])
        assert mul(inv(order), y, order) == clock(2 * m)
        assert mul(inv(order), q, order) == tuple(reversed(range(2 * m)))
    r0 = inv(rho)
    z = tuple(t[j] for i in range(m) for j in (r0[i], i))
    assert all(z[j] == z[i] for i, j in enumerate(r))
    assert not signed(p, z)
    assert signed(last, z) == signed(mul(a, u), t) + signed(mul(inv(b), v), t)
    # Dualize the complete numerical data, even when the last list is long.
    q1 = mul(w, q, inv(w))
    assert prefix(q1, inv(y)) and prefix(r, inv(y))
    assert mul(last, r) == mul(q1, last)
    assert mul(inv(y), q1) == inv(w)
    assert mul(inv(w), last) == p
    free = check_graphs(a, b, lam, u, v, t, g)
    if m <= 8:
        raw = tuple(j + 1 for i in range(m) for j in (inv(rho)[i], i))
        assert summary(m, words(p, raw) + words(last, raw)) == summary(
            g, words(mul(a, u), t) + words(mul(inv(b), v), t)
        )
    return free


def complete(a, lam):
    uf = UnionFind(len(a))
    for i, j in enumerate(a):
        uf.join(i, j)
    b = list(range(len(a)))
    for c in cycles(lam):
        for i in reversed(c[1:]):
            if uf.join(c[0], i):
                b[c[0]], b[i] = b[i], b[c[0]]
    b = tuple(b)
    assert prefix(b, lam) and cc(mul(a, b)) == 1
    return b


def path_matching(a, lam):
    pairs = []
    for c in cycles(lam):
        assert not len(c) % 2
        pairs.extend(zip(c[::2], c[1::2], strict=True))
    b = list(from_cycles(pairs))
    circuit = UnionFind(len(a))
    for p in (a, b):
        for i, j in enumerate(p):
            circuit.join(i, j)
    assert prefix(tuple(b), lam)
    for x, y in enumerate(lam):
        if circuit.join(x, y):
            i, j = b[x], b[y]
            b[x], b[y], b[i], b[j] = y, x, j, i
            assert prefix(tuple(b), lam)
    assert transitive(a, tuple(b))
    j = b[0]
    b[0], b[j] = 0, j
    assert prefix(tuple(b), lam) and cc(mul(a, tuple(b))) == 1
    return tuple(b)


def doubled(a, lam, u):
    a1 = tuple(2 * a[i // 2] + 1 - i % 2 for i in range(2 * len(a)))
    u1 = tuple(2 * u[i // 2] + 1 - i % 2 for i in range(2 * len(a)))
    l1 = tuple(i + 1 if not i % 2 else 2 * lam[i // 2] for i in range(2 * len(a)))
    assert mul(l1, a1) == banks(mul(lam, a), a)
    assert mul(a1, u1) == banks(mul(a, u), mul(a, u))
    assert mul(u1, l1, u1) == inv(l1)
    assert transitive(a1, l1)
    for original, new in zip(
        (a, lam, u), (mul(inv(l1), a1), mul(l1, l1), mul(inv(l1), u1)), strict=True
    ):
        assert tuple(new[2 * i] for i in range(len(a))) == tuple(
            2 * j for j in original
        )
    return a1, l1, u1


def signed_input(a, lam, u, rng):
    m = len(a)
    assert involution(a, True) and involution(u, True)
    assert all(len(c) == 3 for c in cycles(lam))
    assert cc(a) + cc(lam) + cc(mul(a, lam)) == m + 2 and transitive(a, lam)
    b = complete(a, lam)
    assert test_banks(a, b, lam, u) == 0
    t, _ = signed_generators(lam, u)
    assert not signed(mul(inv(b), lam, u), t)
    assert max(map(len, cycles(b))) <= 3
    a1, l1, u1 = doubled(a, lam, u)
    b1 = path_matching(a1, l1)
    assert involution(b1)
    assert test_banks(a1, b1, l1, u1) == 0
    t1, _ = signed_generators(l1, u1)
    assert not signed(mul(inv(b1), l1, u1), t1)
    assert signed(mul(a1, u1), t1) == signed(mul(a, u), t) + signed(mul(a, u), t)
    # Re-pair the doubled poles. Their bit displacement must be a character.
    j = reversal(l1, rng, True)
    z, _ = signed_generators(l1, j)
    assert not signed(mul(inv(b1), l1, j), z)
    char = {abs(z[i]): 1 - ((i ^ j[i]) & 1) for i in range(2 * m)}
    assert all(char[abs(z[i])] == 1 - ((i ^ j[i]) & 1) for i in range(2 * m))
    assert all(sum(char[abs(x)] for x in row) % 2 == 0 for row in words(mul(a1, j), z))
    for i in range(0, 2 * m, 2):
        if not char[abs(z[i])]:
            assert j[i + 1] == j[i] - 1


def cubic_rotations(size, rng):
    # Plane K4; replace any pole by a triangle repeatedly.
    rot = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (9, 10, 11)]
    edges = [(0, 3), (1, 6), (2, 9), (4, 11), (5, 7), (8, 10)]
    for _ in range(size - 1):
        a, b, c = rot.pop(rng.randrange(len(rot)))
        n = 2 * len(edges)
        rot.extend([(a, n, n + 1), (b, n + 2, n + 3), (c, n + 4, n + 5)])
        edges.extend([(n, n + 3), (n + 2, n + 5), (n + 4, n + 1)])
    return from_cycles(edges), from_cycles(rot)


def random_prefix(s, rng):
    p = s
    for _ in range(rng.randrange(len(s))):
        c = rng.choice(cycles(p))
        if len(c) > 1:
            i, j = rng.sample(c, 2)
            r = list(p)
            r[i], r[j] = r[j], r[i]
            p = tuple(r)
    return p


def main():
    rng = Random(20261220)
    tests = Counter()
    for m in (1, 2, 3, 4, 5, 6, 7, 8, 12, 18, 28, 45):
        s = clock(m)
        for _ in range(22):
            a = random_prefix(s, rng)
            rho = random_prefix(s, rng)
            lam = mul(inv(a), rho)
            u = reversal(lam, rng)
            free = test_banks(a, mul(inv(a), s), lam, u)
            tests["quotient with free cycles" if free else "tree quotient"] += 1
    for size in (1, 2, 3, 4, 7, 14, 24):
        for _ in range(4):
            a, lam = cubic_rotations(size, rng)
            signed_input(a, lam, reversal(lam, rng, True), rng)
            tests["cubic and doubled"] += 1
    print(dict(tests))


if __name__ == "__main__":
    main()
