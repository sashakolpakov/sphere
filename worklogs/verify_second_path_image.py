"""Free words, prefix classes and anonymous recovery for the second image.

Run with python3 -B worklogs/verify_second_path_image.py.
"""

from collections import Counter
from random import Random


def inverse(p):
    return tuple(p.index(j) for j in range(len(p)))


def compose(p, q):
    return tuple(p[i] for i in q)


def renamed(p, order):
    return compose(inverse(order), compose(p, order))


def orbits(*ps):
    target = set(range(len(ps[0])))
    parts = []
    while target:
        start = min(target)
        todo, done = [start], {start}
        while todo:
            i = todo.pop()
            for p in ps:
                if p[i] not in done:
                    todo.append(p[i])
                    done.add(p[i])
        parts.append(done)
        target -= done
    return parts


def reverse(word):
    return tuple(-i for i in reversed(word))


def reduce_free(word):
    a = []
    for i in word:
        if a and a[-1] == -i:
            a.pop()
        elif i:
            a.append(i)
    return tuple(a)


def folded(words):
    edges = []
    top = 0
    for w in words:
        a = 0
        for t, x in enumerate(w):
            b = 0
            if t + 1 < len(w):
                top += 1
                b = top
            edges.extend([(a, x, b), (b, -x, a)])
            a = b
    while True:
        read = {}
        for a, x, b in edges:
            old = read.setdefault((a, x), b)
            if old != b:
                u, v = sorted((old, b))
                edges = [
                    (u if i == v else i, z, u if j == v else j)
                    for i, z, j in edges
                ]
                break
        else:
            break
    for w in words:
        a = 0
        for x in w:
            a = read[a, x]
        assert a == 0
    r = len(read) // 2 + 1 - len({0} | {a for a, _ in read})
    initials = {x for (a, x) in read if a == 0}
    assert len(initials) <= 2 * r
    return r, initials


def nc(order, p):
    stack = []
    seen = set()
    for i in order:
        if i == p[i]:
            continue
        if p[i] in seen:
            if not stack or stack.pop() != i:
                return False
        else:
            stack.append(p[i])
        seen.add(i)
    return not stack


def noninterlaced(seq):
    closed = set()
    stack = []
    for i in seq:
        if i in closed:
            return False
        if i in stack:
            while stack[-1] != i:
                closed.add(stack.pop())
        else:
            stack.append(i)
    return True


def coordinates(H, F, subset, ordered):
    # Encoder. The two position matchings are stored by noncrossing records.
    assert set(ordered) == subset
    assert nc(ordered, H) and nc(ordered, F)
    return ordered[0], tuple(tuple(ordered.index(p[i]) for i in ordered) for p in (H, F))


def local_order(H, F, chart):
    start, ps = chart
    found = {0: start}
    todo = [0]
    while todo:
        i = todo.pop()
        for q, p in zip(ps, (H, F), strict=True):
            if q[i] not in found:
                found[q[i]] = p[found[i]]
                todo.append(q[i])
            assert found[q[i]] == p[found[i]]
    assert len(found) == len(ps[0])
    return tuple(found[i] for i in range(len(found)))


def contour(seq, signs):
    return (
        [i for i in seq if signs[i] == 0]
        + [i for i in seq if signs[i] == 1]
        + [i for i in reversed(seq) if signs[i] == -1]
    )


def decode(B, H, F, signs, charts, exceptions, pattern, records):
    groups = [local_order(H, F, chart) for chart in charts]
    orders = []
    for i, group in enumerate(groups):
        if i not in exceptions:
            orders.append(contour(group, signs))
    by_vertex = []
    for j in exceptions:
        seq = groups[j]
        queue = []
        while seq:
            m = 1 if H[seq[0]] == seq[0] else 2
            block, seq = seq[:m], seq[m:]
            assert H[block[0]] == block[-1]
            queue.append(block)
        by_vertex.append(queue)
    union = []
    for j in pattern:
        union.extend(by_vertex[j].pop(0))
    orders.append(contour(union, signs))
    G = [None] * len(B)
    for seq, p in zip(orders, records, strict=True):
        for i, j in enumerate(p):
            G[seq[i]] = seq[j]
    J = compose(B, compose(G, inverse(B)))
    K = compose(H, J)
    t = next(i for i, j in enumerate(J) if i == j)
    order = [t]
    for _ in range(len(B) - 1):
        order.append(K[order[-1]])
    return renamed(B, order), renamed(G, order)


def check(B, rng, stats):
    n, k = len(B), len(B) // 2
    H = tuple((1 - i) % n for i in range(n))
    J = tuple(-i % n for i in range(n))
    F = compose(B, compose(H, inverse(B)))
    G = compose(inverse(B), compose(J, B))
    assert nc(range(n), G)
    signed = lambda i: i if i <= k else i - n
    v = lambda i: i - 1 if 0 < i <= k else (-i) % n
    # Positive integers v+1 encode the unpinned u variables.
    path = [0] + [j for i in range(1, k + 1) for j in (i, n - i)]
    walk = [
        (1 if i <= k else -1) * (v(B.index(i)) + 1)
        for i in path[1:]
    ]
    R = [reduce_free(walk[: 2 * i]) for i in range(k + 1)]

    # Compare direct iteration in z with the unpinned free words.
    images = {}
    for i in range(n):
        end = H[G[i]]
        images[signed(B[i])] = reduce_free(
            signed((i + j) % n) for j in range((end - i) % n)
        )
    assert not images[0]
    assert all(images[-j] == reverse(images[j]) for j in range(1, k + 1))
    words = []
    for i in range(n):
        twice = reduce_free(y for j in images[signed(B[i])] for y in images[j])
        lifted = reduce_free(
            y for j in twice for y in (v(j % n) + 1, -1 - v((-j) % n))
        )
        d = reduce_free(reverse(R[v(i)]) + R[v(G[i])])
        assert d == lifted
        words.append(d)
    r, letters = folded(words)
    if not r:
        assert len(orbits(B, H)) == 1
    plane = len(orbits(B, H)) == 1 and len(orbits(B)) + len(orbits(compose(B, H))) == k + 2
    if plane and not r and any(images.values()):
        stats["plane nontrivial first image and trivial second image"] += 1
    stats["plane"] += plane
    stats["trials"] += 1

    active = set()
    for a in range(k + 1):
        for b in range(a + 1, k + 1):
            part = path[2 * a + 1 : 2 * b + 1]
            closed = all(F[x] != x and F[x] in part for x in part)
            assert (R[a] == R[b]) == (closed and nc(part, F))
            if R[a] == R[b]:
                active.update(part)
    marked = tuple(x if i in active else i for i, x in enumerate(F))
    assert nc(path, marked) and noninterlaced(R)
    special = {R[v(i)] for i, word in enumerate(words) if word}
    assert len(special) <= 4 * r
    for x in letters:
        assert len({R[v(i)] for i, w in enumerate(words) if w and w[0] == x}) <= 2

    # Hide the numerical names. Give only local ordered records, the
    # restricted partition and its assignment and the matching records.
    p = tuple(rng.sample(range(n), n))
    h, f, b = (renamed(s, p) for s in (H, marked, B))
    groups = orbits(h, f)
    labels = {}
    charts = []
    for i, group in enumerate(groups):
        value = R[v(p[min(group)])]
        assert value not in labels and all(R[v(p[x])] == value for x in group)
        labels[value] = i
        order = sorted(group, key=lambda j: path.index(p[j]))
        charts.append(coordinates(h, f, group, order))
    assert set(R) == labels.keys()
    seen = []
    pattern = []
    for val in R:
        if val in special:
            if val not in seen:
                seen.append(val)
            pattern.append(seen.index(val))
    ex = [labels[val] for val in seen]
    masks = [group for j, group in enumerate(groups) if j not in ex]
    masks.append(set().union(*(groups[j] for j in ex)))
    records = []
    for mask in masks:
        order = sorted(p[x] for x in mask)
        assert nc(order, G)
        records.append([order.index(G[x]) for x in order])
    signs = [int(0 < j <= k) - int(j > k) for j in p]
    assert decode(b, h, f, signs, charts, ex, pattern, records) == (B, G)


def random_case(k, rng):
    n = 2 * k + 1
    fixed = rng.randrange(n)
    B = [0] * n
    out = rng.sample(range(1, k + 1), k)

    def build(seq):
        if not seq:
            return
        j = rng.randrange(1, len(seq), 2)
        u, v = seq[0], seq[j]
        r = out.pop()
        if rng.randrange(2):
            u, v = v, u
        B[u], B[v] = r, n - r
        build(seq[1:j])
        build(seq[j + 1 :])

    build([j for j in range(n) if j != fixed])
    return tuple(B)


def nilpotent(m):
    # A doubled adjacent pair and a loop per block.
    n = 6 * m + 1
    B = [0] * n
    for i in range(m):
        a, b, c, d, e, f = (-3 * i, 3 * i + 1, -3 * i - 1, 3 * i + 2, -3 * i - 2, 3 * i + 3)
        for x, y in [(e, c), (f, b), (a, d), (c, e), (b, f), (d, -f)]:
            B[x] = y % n
    return tuple(B)


if __name__ == "__main__":
    rng = Random(81703)
    stats = Counter()
    for k in (1, 2, 4, 7, 13, 21):
        n = 2 * k + 1
        check(tuple((i + k) % n for i in range(n)), rng, stats)
        for _ in range(12):
            check(random_case(k, rng), rng, stats)
    for m in (1, 2, 3, 7, 15):
        check(nilpotent(m), rng, stats)
    assert stats["plane nontrivial first image and trivial second image"] >= 5
    print(dict(stats))
