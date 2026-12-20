"""Construct all three registrations and verify actual permutations and joins."""

from collections import Counter, defaultdict, deque
from itertools import pairwise
from random import Random

from quarter_route import quarter
from verify_alternating_transport_products import many
from verify_cross_cycle_label_exchanges import reduced_group
from verify_residue_complements import cycles, from_cycles, inv, length


def face(p, q):
    return many((inv(p), q, p, inv(q)))


def labels(p):
    a = [None] * len(p)
    for c in cycles(p):
        for j in c:
            a[j] = c[0]
    return a


class Components:
    def __init__(self, edges=()):
        self.roots = {}
        for i, j in edges:
            self.link(i, j)

    def __call__(self, i):
        d = self.roots
        d.setdefault(i, i)
        while d[i] != i:
            d[i] = d[d[i]]
            i = d[i]
        return i

    def link(self, i, j):
        i, j = self(i), self(j)
        if i == j:
            return False
        self.roots[i] = j
        return True

    def add(self, i, j):
        assert self.link(i, j)


class Pair:
    def __init__(self, p, q):
        self.p, self.q = list(p), list(q)
        self.prev = list(inv(p))

    def pad(self, i):
        n = len(self.p)
        self.p.extend((n + 1, n))
        self.prev.extend((n + 1, n))
        self.q.extend((self.q[i], n + 1))
        self.q[i] = n
        return n, n + 1

    def dual(self, i):
        n = len(self.p)
        a = self.prev[i]
        self.q.extend((n + 1, n))
        self.p.extend((i, n + 1))
        self.p[a] = n
        self.prev.extend((a, n + 1))
        self.prev[i] = n
        return n, n + 1

    def value(self):
        assert inv(self.p) == tuple(self.prev)
        return tuple(self.p), tuple(self.q)


def first(t, d):
    a = []
    for i in range(d):
        v = t[i]
        while v >= d:
            v = t[v]
        a.append(v)
    return tuple(a)


def check_positive(p, q):
    a = cycles(p)
    assert len(a) == len(cycles(q)) == 1 + length(face(p, q)) // 2
    assert length(face(p, q)) == 2 * len(a) - 2
    if len(p) < 80:
        lookup = {i: j for j, c in enumerate(a, 1) for i in c}
        words = [tuple(lookup[i] for i in c) for c in cycles(q)]
        assert reduced_group(len(a), words) == ([], [])


def universal(n):
    # rho = (u_0 w_0 u_1 w_1 ...), so the u and then w generators die.
    ps = []
    qs = []
    for i in range(n):
        a, b, d = 3 * i, 3 * i + 1, 3 * i + 2
        h = 3 * n + 2 * i
        ps.extend(((b, d, h + 2 * n + 1), (a, h + 2 * n)))
        qs.extend(((a, b, h), (d, h + 1)))
    for k in range(2 * n):
        ps.append((3 * n + k, 7 * n + (k + 1) % (2 * n)))
        qs.append((5 * n + k, 7 * n + k))
    p, q = from_cycles(ps), from_cycles(qs)
    for side, step, w in (
        (p, q, range(3 * n, 7 * n)),
        (q, inv(p), [*range(3 * n, 5 * n), *range(7 * n, 9 * n)]),
    ):
        h = labels(side)
        assert set(h) == {h[i] for i in w} == {h[step[i]] for i in w}
    check_positive(p, q)
    return p, q


def pairing(f, p):
    z = labels(f)
    adj = defaultdict(list)
    for i, j in enumerate(p):
        adj[z[i]].append((z[j], i, 1))
        adj[z[j]].append((z[i], i, -1))
    todo = [0]
    parent = {0: None}
    for i in todo:
        for v, s, b in adj[i]:
            if v not in parent:
                parent[v] = (i, s, b)
                todo.append(v)
    assert set(todo) == set(z)
    paths = []
    carry = defaultdict(list)
    for c in cycles(f):
        if len(c) % 2 == 0:
            carry[c[0]].append((c[0], []))
    for v in reversed(todo):
        a = carry[v]
        while len(a) >= 2:
            x, b = a.pop()
            y, c = a.pop()
            paths.append((x, y, b + [(i, -s) for i, s in c]))
        if a:
            i, h = a.pop()
            w, j, s = parent[v]
            carry[w].append((i, h + [(j, -s)]))
    return paths


def make_odd(p, q):
    f = face(p, q)
    a, b = pairing(f, p), pairing(f, q)
    adj = defaultdict(list)
    for i, j, _ in a + b:
        adj[i].append(j)
        adj[j].append(i)
    sign = {}
    for x in adj:
        todo = [x]
        sign.setdefault(x, 1)
        for u in todo:
            for v in adj[u]:
                if v not in sign:
                    sign[v] = -sign[u]
                    todo.append(v)
                assert sign[v] == -sign[u]
    k = [1] * len(f)
    for i, j, path in a:
        for v, s in path:
            k[v] += sign[i] * s
    t = Pair(p, q)
    for i, m in enumerate(k):
        assert 0 <= m <= 2
        for _ in range(m):
            t.pad(i)
    r, s = t.value()
    assert (first(r, len(f)), first(s, len(f))) == (p, q)
    assert all(len(c) % 2 for c in cycles(face(r, s)))
    return r, s


def subdivide(p, q):
    r = []
    s = []
    for i in range(len(p)):
        x = 5 * i
        r.extend((5 * p[i], x + 2, x + 1, x + 4, x + 3))
        s.extend((x + 1, x, x + 3, x + 2, 5 * q[i] + 4))
    f0, f = face(p, q), face(r, s)
    for i in range(len(p)):
        a = inv(p)[i]
        chain = (
            5 * i,
            5 * a + 3,
            5 * q[a] + 2,
            5 * q[f0[i]] + 1,
            5 * f0[i] + 4,
            5 * f0[i],
        )
        assert all(f[x] == y for x, y in pairwise(chain))
        j = 5 * i
        assert r[s[r[s[j]]]] == j + 4
        assert r[j] == 5 * p[i] and s[j + 4] == 5 * q[i] + 4
    return tuple(r), tuple(s)


def deficiencies(p, q, step=1):
    f = face(p, q)
    cc = sorted(cycles(f), key=lambda c: min(x for x in c if x % step == 0))
    for l in (p, q):
        h = labels(l)
        for m in range(1 << len(cc)):
            selected = [c for j, c in enumerate(cc) if m >> j & 1]
            S = {i for c in selected for i in c}
            B = sum(l[i] not in S for i in S)
            D = Components()
            r = sum(D.link(h[i], h[f[i]]) for i in S)
            yield len(S) - len(selected) - 2 * r, B


def tree_quota(f, h):
    # Augment a capacitated forest by shortest exchanges.
    cc = cycles(f)
    z = labels(f)
    pool = {c[0]: c for c in cc}
    chosen = set()
    edges = [(h[i], h[j]) for i, j in enumerate(f)]

    def path(s, t, g):
        parent = {s: None}
        q = deque([s])
        while q:
            i = q.popleft()
            if i == t:
                a = []
                while parent[i] is not None:
                    i, e = parent[i]
                    a.append(e)
                return a
            for j, e in g[i]:
                if j not in parent:
                    parent[j] = (i, e)
                    q.append(j)
        return None

    for c in cc:
        for _ in range(len(c) // 2):
            g = defaultdict(list)
            for e in chosen:
                i, j = edges[e]
                g[i].append((j, e))
                g[j].append((i, e))
            q = deque(set(c) - chosen)
            prev = dict.fromkeys(q)
            while q:
                e = q.popleft()
                if e in chosen:
                    near = (x for x in pool[z[e]] if x not in chosen)
                else:
                    near = path(*edges[e], g)
                    if near is None:
                        while e is not None:
                            chosen.symmetric_difference_update([e])
                            e = prev[e]
                        break
                for x in near:
                    if x not in prev:
                        prev[x] = e
                        q.append(x)
            else:
                raise AssertionError("No augmenting path")
    d = Components()
    for i in chosen:
        d.add(*edges[i])
    assert len(chosen) + 1 == len(set(h))
    return [[edges[i] for i in c if i in chosen] for c in cc]


def recursive_hubs(P, Q):
    W, a, _ = quarter(P, Q)
    m = len(P) - 1
    N = len(a)
    # Contract the final reflection and equal old Q labels.
    z = [(i, ((N + 1) // 2 - i) % N) for i in range(N) if i < ((N + 1) // 2 - i) % N]
    seen = {}
    for i, k in enumerate(Q):
        z.append((i, seen.setdefault(k, i)))
    stack = []
    parent = {}
    for i in sorted(W):
        if i < W[i]:
            parent[i] = stack[-1] if stack else 0
            stack.append(W[i])
        else:
            assert stack.pop() == i
    # The W edges form a tree here. Reattach one end of each.
    E = {i: (i, W[i]) for i in parent}
    hubs = {}
    for i, j in parent.items():
        del E[i]
        H = Components(z)
        for x, y in E.values():
            H.add(x, y)
        assert H(i) != H(W[i])
        x = i if H(i) != H(j) else W[i]
        H.add(x, j)
        E[i] = (x, j)
        hubs[i] = x
    fresh = object()
    b = list(Q) + [None] * (N - m - 1)
    pattern = []
    stack = [pattern]
    todo = [Q[0]]
    for i in sorted(W):
        if i < W[i]:
            j = W[i]
            flip = hubs[i] == i
            b[i], b[j] = (todo[-1], (fresh, i)) if flip else ((fresh, i), todo[-1])
            sub = []
            stack[-1].append((flip, sub))
            stack.append(sub)
            todo.append(b[j])
        else:
            stack.pop()
            todo.pop()
    test = Components()
    for i in range(N):
        j = ((N + 1) // 2 - i) % N
        if i < j:
            test.add(b[i], b[j])
    assert len({test(i) for i in b}) == 1
    return pattern, a, b


def choose_intervals(p, q):
    f = face(p, q)
    sides = [labels(p), labels(q)]
    trees = [tree_quota(f, h) for h in sides]
    patterns = {}
    for j, c in enumerate(cycles(f)):
        if len(c) == 1:
            continue
        n = len(c)
        PQ = []
        for h, tree in zip(sides, trees):
            d = Components(e for k, t in enumerate(tree) if k != j for e in t)
            u = [d(h[i]) for i in c]
            assert len(set(u)) == n // 2 + 1
            PQ.append(u)
        pc, qc = map(Counter, PQ)
        k = next(i for i in range(n) if pc[PQ[0][i]] > 1 and qc[PQ[1][i]] > 1)
        c = c[k:] + c[:k]
        P, Q = [u[k:] + u[:k] for u in PQ]
        # The special marker changes the P-label at zero.
        P[0] = P[-1]
        patterns[c[0]], a, b = recursive_hubs(P, Q)
        N = len(a)
        for z, (h, tree, lab) in enumerate(zip(sides, trees, (a, b))):
            t = [h[i] for i in c]
            if z == 0:
                t[0] = t[-1]
            names = {lab[0]: t[0]}
            for i, x in enumerate(lab[n:], n):
                t.append(names.setdefault(x, (j, i)))
            tree[j] = []
            for i in range(N):
                y = (z * ((N + 1) // 2) - i) % N
                if i < y:
                    tree[j].append((t[i], t[y]))
            d = Components()
            for g in tree:
                for x, y in g:
                    d.add(x, y)
    return patterns


def use(n, triples):
    p = list(range(n))
    q = p[:]
    for a, b, c in triples:
        assert len({a, b, c}) == 3 and all(p[i] == i == q[i] for i in (a, b, c))
        p[a], p[b] = b, a
        q[b], q[c] = c, b
    return tuple(p), tuple(q)


def realize(p0, q0, patterns, complete, *, return_action=False):
    d = len(p0)
    a = Pair(p0, q0)
    f0 = face(p0, q0)
    markers = {}
    for i in range(d):
        x, y = a.pad(i)
        z, w = a.dual(x)
        markers[i] = (x, y, z, w)
    phases = [[] for _ in range(2)]
    back = inv(p0)
    blocks = []
    reps = []
    for i in range(d):
        x, y, z, w = markers[i]
        slots = (z, w, i, markers[back[i]][1], markers[f0[i]][0])
        if i in patterns:
            blocks.append((slots, ((0, 1, 4),), ((0, 3), (1, 2))))
            reps.append(z)
        else:
            blocks.append((slots, ((0, 1), (2, 4)), ((1, 3, 2),)))
            reps.append(i)
    pairs = []

    def family(z, forest):
        if not forest:
            return []
        result = []
        helpers = []
        t = z
        for j, (flip, kids) in enumerate(forest):
            b, y = a.pad(t)
            if flip:
                c, f = a.dual(y)
                g, h = a.dual(f)
                l, m = a.dual(g)
                blocks.append(
                    ((g, l, y, m, h, c, b), ((0, 3, 6), (4, 5)), ((0, 1), (2, 6, 5)))
                )
                result += [f, *family(g, kids), g]
                pairs.append((f, g, z))
            else:
                c, f = a.pad(b)
                g, h = a.dual(y)
                l, m = a.dual(f)
                blocks.extend(
                    (
                        ((h, y, g, m, f), ((0, 3, 4),), ((0, 1), (2, 4))),
                        ((l, c, b), ((0, 2),), ((0, 1),)),
                    )
                )
                result += [h, *family(l, kids), l]
                pairs.append((l, h, z))
            if j != len(forest) - 1:
                t, w = a.dual(b)
                helpers.append((t, w))
        r = len(helpers)
        xy = [(z, None), *reversed(helpers)]
        seen = {0}
        todo = [0]
        for i in todo:
            for j in (0, 1):
                s = (1 - j - i) % (r + 1)
                if s in seen:
                    continue
                phases[j].append((*xy[s], xy[i][0]))
                seen.add(s)
                todo.append(s)
        assert len(seen) == r + 1
        return result

    wanted = {i: family(markers[i][2], pat) for i, pat in patterns.items()}
    p, q = a.value()
    n = len(p)
    assert first(p, d) == p0 and first(q, d) == q0
    D = face(p, q)
    h = Components(enumerate(p))
    g = Components(enumerate(q))
    BB = list(range(n))
    SS = BB.copy()
    for slots, pb, ps in blocks:
        for perm, cc in [(BB, pb), (SS, ps)]:
            for row in cc:
                for u, v in zip(row, row[1:] + row[:1]):
                    assert perm[slots[u]] == slots[u]
                    perm[slots[u]] = slots[v]
    bu, su = use(n, phases[0])
    bv, sv = use(n, phases[1])
    bb = many((bu, BB))
    ss = many((su, SS))
    regs = [(bb, ss)]
    assert length(bb) == length(ss) == length(BB) + len(phases[0])

    def gamma(x, y):
        return many((y, x, inv(y)))

    assert gamma(bb, ss) == many((gamma(bu, su), gamma(BB, SS)))

    def process(b, s, D):
        W = many((inv(b), D, gamma(b, s)))
        assert length(W) == length(D) - 2 * length(b)
        for perm, u in ((b, h), (s, g)):
            for row in cycles(perm):
                for x, y in pairwise(row):
                    u.add(x, y)
        return W

    D = process(bb, ss, D)
    D = process(bv, sv, D)
    back_f = inv(f0)
    for i in range(d):
        assert h(reps[i]) == h(back_f[i] if i in patterns else i)
        assert g(reps[i]) == g(i)
    for i, j in enumerate(f0):
        chain = (reps[i], *wanted.get(j, []), reps[j])
        assert all(D[s] == t for s, t in pairwise(chain))
    for x, y, z in pairs:
        assert h(x) == h(y)
        assert g(x) == g(z) != g(y)
    assert len({h(i) for i in range(n)}) == len(cycles(p0)) + len(pairs)
    assert len({g(i) for i in range(n)}) == len(cycles(q0)) + len(pairs)
    if not complete:
        return n
    b = list(range(n))
    s = b[:]
    for c in cycles(f0):
        if len(c) == 1:
            continue
        k = next(j for j, i in enumerate(c) if i in wanted)
        c = c[k:] + c[:k]
        slots = [reps[i] for i in c] + wanted[c[0]]
        m = len(slots)
        for j, i in enumerate(slots):
            b[i] = slots[-j % m]
            s[i] = slots[((m + 1) // 2 - j) % m]
            if i < b[i]:
                h.add(i, b[i])
            if i < s[i]:
                g.add(i, s[i])
    assert len({h(i) for i in range(n)}) == len({g(i) for i in range(n)}) == 1
    assert many((b, s, b, s)) == D
    for i in range(n):
        if bv[i] != i or sv[i] != i:
            assert b[i] == i == s[i]
    regs.append((many((bv, b)), many((sv, s))))
    verify_action(p, q, regs)
    if return_action:
        return p, q, regs
    return n


def check_helper(b, s):
    # Kill variables when only one occurrence remains in a positive row.
    v = labels(b)
    rows = cycles(s)
    occur = defaultdict(list)
    degree = []
    remaining = []
    ready = deque()
    for j, row in enumerate(rows):
        degree.append(len(row))
        remaining.append(sum(v[i] for i in row))
        if len(row) == 1:
            ready.append(j)
        for i in row:
            occur[v[i]].append(j)
    dead = set()
    while ready:
        j = ready.popleft()
        if not degree[j]:
            continue
        t = remaining[j]
        assert t not in dead
        dead.add(t)
        for k in occur[t]:
            degree[k] -= 1
            remaining[k] -= t
            if degree[k] == 1:
                ready.append(k)
    assert dead == set(v)


def verify_action(p, q, regs):
    d = len(p)
    e = tuple(range(d))
    targets = [p]
    regs0 = [q]
    for b, s in regs:
        check_helper(b, s)
        targets.append(b)
        regs0.append(s)
    assert len(targets) == 3
    sources = [many((s, b, inv(s))) for b, s in zip(targets, regs0)]
    H = many(targets)
    assert H == many(sources)
    assert length(H) == sum(map(length, targets)) == d - 1
    if d <= 5000:
        basis = {}
        for t, f in zip(sources, regs0):
            for c in cycles(t):
                for i in c[:-1]:
                    u = (1 << i) ^ (1 << t[i]) ^ (1 << f[i]) ^ (1 << f[t[i]])
                    while u:
                        k = u.bit_length() - 1
                        if k not in basis:
                            basis[k] = u
                            break
                        u ^= basis[k]
        assert len(basis) == d - 1
    if d <= 210:
        rows = []
        for t, f in zip(sources, regs0):
            for c in cycles(t):
                for i in c[:-1]:
                    rows.append(tuple(j for j in (-i, t[i], -f[t[i]], f[i]) if j))
        assert reduced_group(d - 1, rows) == ([], [])
    a = [many((inv(x), y)) for x, y in pairwise([e] + regs0 + [e])]
    b = [*targets, inv(H)]
    assert many(a) == many(b) == many([t for ab in zip(a, b) for t in ab]) == e
    assert sum(map(length, a)) == sum(map(length, b)) == 2 * d - 2


def arbitrary():
    rng = Random(159)

    def forest(m):
        y = []
        while m:
            t = rng.randrange(m)
            y.append((rng.randrange(2), forest(t)))
            m -= t + 1
        return y

    for _ in range(40):
        d = rng.randint(1, 8)
        p, q = [tuple(rng.sample(range(d), d)) for _ in range(2)]
        realize(
            p,
            q,
            {c[0]: forest(rng.randint(1, 9)) for c in cycles(face(p, q)) if len(c) > 1},
            False,
        )


def main():
    arbitrary()
    samples = [((1, 0, 2), (0, 2, 1)), ((0,), (0,))]
    for p, q in samples:
        check_positive(p, q)
        print(
            "Small positive input", len(p), realize(p, q, choose_intervals(p, q), True)
        )
    for n in (1, 2, 3):
        p, q = universal(n)
        assert all(a <= b for a, b in deficiencies(p, q))
        r, s = make_odd(p, q)
        assert all(a <= 3 * b for a, b in deficiencies(r, s))
        u, v = subdivide(r, s)
        assert all(a <= 0 for a, b in deficiencies(u, v))
        assert all(
            a - 4 * b >= c
            for (a, b), (c, _) in zip(
                deficiencies(r, s), deficiencies(u, v, 5), strict=True
            )
        )
        pat = choose_intervals(u, v)
        z = realize(u, v, pat, True)
        assert z <= 1500 * len(p)
        print(
            "Universal positive input",
            len(p),
            "odd",
            len(r),
            "subdivided",
            len(u),
            "final",
            z,
        )


if __name__ == "__main__":
    main()
