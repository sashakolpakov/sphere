"""Two matching trees, arbitrary overlaps and interleavings."""

from collections import Counter
from random import Random


def compose(*f):
    p = list(range(len(f[0])))
    for q in reversed(f):
        p = [q[i] for i in p]
    return p


def inv(p):
    q = [0] * len(p)
    for i in range(len(p)):
        j = p[i]
        q[j] = i
    return q


def cycles(p):
    used = set()
    result = []
    for v in range(len(p)):
        if v in used:
            continue
        block = []
        while v not in used:
            used.add(v)
            block.append(v)
            v = p[v]
        result.append(block)
    return result


def turns(blocks):
    return {i: j for b in blocks for i, j in zip(b, b[1:] + b[:1])}


def components(n, edges):
    adj = [[] for _ in range(n)]
    for i, j in edges:
        adj[i].append(j)
        adj[j].append(i)
    color = [-1] * n
    count = 0
    for root in range(n):
        if color[root] != -1:
            continue
        color[root] = count
        todo = [root]
        while todo:
            for j in adj[todo.pop()]:
                if color[j] == -1:
                    color[j] = count
                    todo.append(j)
        count += 1
    return count, color


def make(rng, k, excess=0, odd=1):
    # Recursive trees with independent vertex shuffles.
    def tree():
        a = list(range(k))
        rng.shuffle(a)
        return [(a[i], a[rng.randrange(i)]) for i in range(1, k)] + [
            (rng.randrange(k), rng.randrange(k)) for _ in range(excess)
        ]

    d, e = tree(), tree()
    needs = [Counter(i for pair in t for i in pair) for t in [d, e]]
    n = 0
    lists = []
    for i in range(k):
        length = max(1, needs[0][i], needs[1][i]) + rng.randrange(3)
        length += (length + (i < odd)) % 2
        lists.append(list(range(n, n + length)))
        n += length
    s = turns(lists)

    def ports(t):
        a = [b.copy() for b in lists]
        for b in a:
            rng.shuffle(b)
        out = [list(range(n)), list(range(n))]
        for i, j in t:
            x, y = a[i].pop(), a[j].pop()
            bit = rng.randrange(2)
            out[bit][x], out[bit][y] = y, x
        return out

    return [s[i] for i in range(n)], ports(d), ports(e)


def chart(slots, d, e, shift):
    lists = []
    for orbit in slots:
        ports = []
        for a in orbit:
            i, digit = divmod(a, 2)
            for name, p in [(0, d[digit ^ shift]), (1, e[digit])]:
                if p[i] != i:
                    ports.append((name, i, p[i]))
        lists.append(ports)
    here = {x: v for v, b in enumerate(lists) for x in b}
    rotation = turns(lists)
    face = {x: rotation[c, j, i] for x in rotation for c, i, j in [x]}
    darts = list(face)
    lookup = {x: i for i, x in enumerate(darts)}
    faces = len(cycles([lookup[face[x]] for x in darts])) + lists.count([])
    edges = [[], []]
    for (c, i, j), v in here.items():
        if i < j:
            edges[c].append((v, here[c, j, i]))
    return lists, edges, faces


def check(s, d, e, extension=False):
    n = len(s)
    p = [n + i for i in d[0]] + d[1]
    t = [n + s[i] for i in e[0]] + compose(e[1], inv(s))
    f = compose(inv(t), p, t, inv(p))
    k = len(cycles(s))
    w = sum(i != j for f in d for i, j in enumerate(f)) // 2
    assert len(cycles(t)) == len(cycles(p)) == n - w
    slots = cycles([2 * s[i] + 1 - a for i in range(n) for a in range(2)])
    which = {x: j for j, b in enumerate(slots) for x in b}
    L = [which[b[0] ^ 1] for b in slots]
    m = len(slots)
    assert m == 2 * k - sum(len(b) % 2 for b in cycles(s))
    X, ex, fx = chart(slots, d, e, 1)
    Y, ey, fy = chart([slots[i] for i in L], d, e, 0)
    assert fx == len(cycles(f[:n]))
    assert fy == len(cycles([i - n for i in f[n:]]))
    if not extension:
        assert fx + fy <= 2 * k
    assert sorted(ex[0]) == sorted(ey[0])
    assert sorted(ey[1]) == sorted((L[u], L[v]) for u, v in ex[1])
    assert turns([[x for x in b if not x[0]] for b in X]) == turns(
        [[x for x in b if not x[0]] for b in Y]
    )
    ox, a = components(m, ex[0] + ex[1])
    oy, b = components(m, ey[0] + ey[1])
    nd, names = components(m, ex[0])
    h = [(a[names.index(j)], ox + b[names.index(j)]) for j in range(nd)]
    if extension:
        oh = components(ox + oy, h)[0]
        assert oh <= 1 + (0 if any(i == j for i, j in enumerate(L)) else 1)
        g2 = 2 * (ox + oy) - 2 * m + 4 * w - fx - fy
        assert g2 >= 0 and g2 % 2 == 0
        ne, color = components(m, ex[1])
        blocks = [[i for i in range(m) if color[i] == c] for c in range(ne)]
        q = turns(blocks)
        qprime = turns([[L[i] for i in block] for block in blocks])
        assert components(m, list(q.items()) + list(qprime.items()))[0] <= 2
        if fx + fy != 2 * w + 2:
            return "other"
        assert ox + oy == m + 1 - w + g2 // 2
        assert g2 // 2 <= w - m + min(nd, ne) + 1
        assert nd - (ox + oy) + oh == w - m + nd - g2 // 2 + oh - 1
        return ("equality", g2 > 0, oh)
    assert nd == k
    assert components(ox + oy, h)[0] == 1
    if fx + fy != 2 * k:
        return "strict"
    assert ox + oy == k + 1 and fx == 2 * ox - 1 and fy == 2 * oy - 1

    # Full-cycle argument works for any chosen corresponding E orders.
    ne, color = components(m, ex[1])
    assert ne == k
    blocks = [[i for i in range(m) if color[i] == c] for c in range(k)]
    q = turns(blocks)
    qprime = turns([[L[i] for i in block] for block in blocks])
    z = compose(qprime, inv(q))
    (orbit,) = cycles(z)
    assert all(L[i] == orbit[-j] for j, i in enumerate(orbit))
    for block in X + Y:
        changes = sum(i[0] != j[0] for i, j in zip(block, block[1:] + block[:1]))
        if changes >= 4:
            return "interleaved equality"
    return "consecutive equality"


if __name__ == "__main__":
    rng = Random(2049)
    counts = Counter(check(*make(rng, k)) for k in range(1, 14) for _ in range(250))
    assert len(counts) == 3
    print(dict(counts))
    ext = Counter(
        check(*make(rng, k, rng.randrange(1, 5), rng.randrange(k + 1)), extension=True)
        for k in range(1, 10)
        for _ in range(250)
    )
    assert ("equality", True, 1) in ext
    print(dict(ext))
