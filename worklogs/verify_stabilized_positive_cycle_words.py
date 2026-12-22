"""Check stabilization, common projected spanning trees and uncrossing."""

from collections import Counter, deque
from itertools import combinations, permutations

from verify_padded_positive_cycle_words import accepts, index
from verify_three_letter_square_root import c, inv, mul, orbits, rank2


def comm(p, q):
    return mul(p, inv(q), inv(p), q)


def nullity(p, q):
    a = index(p)
    return rank2(c(p), [[1 + a[i] for i in block] for block in orbits(q)])


def skip(p, m):
    result = []
    for i in range(m):
        j = p[i]
        while j >= m:
            j = p[j]
        result.append(j)
    return tuple(result)


def selected(p, F, outward):
    edges = [[] for _ in range(max(F) + 1)]
    for i, j in enumerate(p):
        u, v = F[i], F[j]
        if not outward:
            u, v = v, u
        edges[u].append((v, i))
    queue = [F[0]]
    seen = set(queue)
    tree = []
    for u in queue:
        for v, i in edges[u]:
            if v not in seen:
                queue.append(v)
                seen.add(v)
                tree.append(i)
    assert len(tree) == max(F)
    return tree


def pad(p, q, sparse=True):
    m = len(p)
    d = comm(p, q)
    old = d
    F = index(d)
    if sparse:
        pinv = inv(p)
        primal = selected(p, F, False)
        second = [pinv[q[i]] for i in selected(q, F, True)]
    else:
        primal = second = range(m)
    for dual, sites in enumerate((primal, second)):
        for i in sites:
            x = len(p)
            y = x + 1
            P = list(p) + ([x, y])
            Q = list(q) + ([x, y])
            D = list(d) + ([x, y])
            a = p[i]
            b = inv(q)[a] if dual else i
            P[x], P[i if dual else y] = P[i if dual else y], P[x]
            Q[x], Q[y if dual else i] = Q[y if dual else i], Q[x]
            first, second = (y, x) if dual else (x, y)
            D[b], D[first] = D[first], D[b]
            j = D.index(a)
            D[j], D[second] = D[second], D[j]
            p, q, d = tuple(P), tuple(Q), tuple(D)
            assert d == comm(p, q)
            assert skip(d, m) == old
            fd = index(d)
            assert fd[:m] == F and fd[first] == fd[b] and fd[second] == fd[a]
    assert nullity(p, q) == 0 and c(p) == c(q)
    return p, q, d


def rank(a, faces):
    roots = list(range(max(a) + 1))

    def join(i, j):
        x, y = roots[a[i]], roots[a[j]]
        if x != y:
            for s, v in enumerate(roots):
                if v == x:
                    roots[s] = y

    for f in faces:
        for i in f[1:]:
            join(f[0], i)
    return len(roots) - len(set(roots))


def verify_ranks(P, Q, d):
    f = orbits(d)
    a, b = index(P), index(Q)
    for mask in range(1 << len(f)):
        ra = rank(a, (u for j, u in enumerate(f) if mask >> j & 1))
        rb = rank(b, (u for j, u in enumerate(f) if not mask >> j & 1))
        assert ra + rb >= max(a)


def expression(forest, project):
    adj = [[] for _ in range(max(project) + 1)]
    for e in forest:
        a, b = map(project.__getitem__, e)
        adj[a].append((b, e))
        adj[b].append((a, e))
    roots = {}
    coords = {}
    for s in range(len(adj)):
        if s in roots:
            continue
        roots[s] = s
        coords[s] = set()
        queue = [s]
        for i in queue:
            for j, e in adj[i]:
                if j in roots:
                    continue
                roots[j] = s
                coords[j] = coords[i] | {e}
                queue.append(j)
    assert len(set(roots.values())) + len(forest) == len(adj)

    def terms(e):
        i, j = map(project.__getitem__, e)
        if roots[i] != roots[j]:
            return None
        return coords[i] ^ coords[j]

    return terms


def augment(forest, all_edges, a, b, cnt):
    pterms = expression(forest, a)
    qterms = expression(forest, b)
    arrows = {e: [] for e in all_edges}
    starts = []
    ends = set()
    for e in all_edges - forest:
        p, q = pterms(e), qterms(e)
        if p is None:
            starts.append(e)
        else:
            for f in p:
                arrows[f].append(e)
        if q is None:
            ends.add(e)
        else:
            arrows[e].extend(q)
    parent = dict.fromkeys(starts)
    queue = deque(starts)
    while queue:
        e = queue.popleft()
        if e in ends:
            length = 0
            while e is not None:
                length += 1
                forest.symmetric_difference_update({e})
                e = parent[e]
            cnt["augmentations"] += 1
            if length > 1:
                cnt["exchanges"] += 1
            return
        for f in arrows[e]:
            if f not in parent:
                parent[f] = e
                queue.append(f)
    raise AssertionError("No augmentation")


def uncross(forest, a, b, faces, cnt):
    pos = {v: (i, len(f)) for f in faces for i, v in enumerate(f)}

    def length(e):
        i, j = e
        s = abs(pos[i][0] - pos[j][0])
        return s * (pos[i][1] - s)

    ids = {v: i for i, f in enumerate(faces) for v in f}

    def ordered(i, j):
        return tuple(sorted((i, j)))

    while True:
        for ac, bd in combinations(sorted(forest), 2):
            if ids[ac[0]] != ids[bd[0]] or len(set(ac + bd)) < 4:
                continue
            i, j, k, l = sorted(ac + bd, key=pos.__getitem__)
            if ordered(i, k) not in (ac, bd):
                continue
            smaller = forest - {ac, bd}

            def works(e, f, smaller=smaller):
                for project in (a, b):
                    if expression(smaller, project)(e) is not None:
                        return False
                    if expression(smaller | {e}, project)(f) is not None:
                        return False
                return True

            perimeter = [ordered(i, j), ordered(j, k), ordered(k, l), ordered(l, i)]
            options = [(perimeter[0], perimeter[2]), (perimeter[1], perimeter[3])]
            options.extend((e, f) for e in (ac, bd) for f in perimeter)
            for e, f in options:
                if length(e) + length(f) >= length(ac) + length(bd):
                    continue
                if works(e, f):
                    cnt["crossings repaired"] += 1
                    if e in (ac, bd):
                        cnt["one edge retained"] += 1
                    forest = smaller | {e, f}
                    break
            else:
                raise AssertionError("No shorter tree")
            break
        else:
            return forest


def common_clock(P, Q, d, cnt):
    a, b = index(P), index(Q)
    faces = orbits(inv(d))
    all_edges = {tuple(sorted(e)) for f in faces for e in combinations(f, 2)}
    forest = set()
    for _ in range(max(a)):
        augment(forest, all_edges, a, b, cnt)
    forest = uncross(forest, a, b, faces, cnt)
    expression(forest, a)
    expression(forest, b)
    labels = list(range(len(P)))
    for i, j in forest:
        x, y = labels[i], labels[j]
        labels = [x if v == y else v for v in labels]
    U = list(range(len(P)))
    for f in faces:
        for x in {labels[i] for i in f}:
            h = [i for i in f if labels[i] == x]
            for i, j in zip(h, h[1:] + h[:1]):
                U[i] = j
    U = tuple(U)
    V = mul(U, P)
    assert c(U) == len(P) - max(a)
    assert c(mul(U, d)) == c(U)
    assert c(V) == 1 and accepts(P, Q, V)


def cycle_types(n, start=1):
    if n == 0:
        yield ()
    for k in range(start, n + 1):
        for tail in cycle_types(n - k, k):
            yield tuple(range(1, k)) + (0,) + tuple(k + i for i in tail)


def run():
    total = Counter()
    for m in range(1, 7):
        cnt = Counter()
        for p in cycle_types(m):
            g = c(p)
            if g > (m + 1) // 2:
                continue
            for q in permutations(range(m)):
                if c(q) != g:
                    continue
                d = comm(p, q)
                if c(d) != m + 2 - 2 * g or len(orbits(d, p)) != 1 or nullity(p, q):
                    continue
                assert len(orbits(d, q)) == 1
                for sparse in (True, False):
                    P, Q, D = pad(p, q, sparse)
                    assert len(P) == (m + 4 * (c(d) - 1) if sparse else 5 * m)
                    assert skip(P, m) == p and skip(Q, m) == q and skip(D, m) == d
                    verify_ranks(P, Q, D)
                    common_clock(P, Q, D, cnt)
                cnt["inputs"] += 1
        print(m, dict(cnt))
        total.update(cnt)
    assert total["exchanges"] and total["crossings repaired"]


if __name__ == "__main__":
    run()
