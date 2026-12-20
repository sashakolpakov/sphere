"""Compare the two path products with the raw Schreier crossing words."""

from collections import defaultdict
from itertools import count, pairwise
from random import Random

from verify_permutation_crossing_coordinates import coordinates, inverse, metric, mul


def edge(a, b):
    return min(a, b), max(a, b)


def build(d, choose):
    names = count(1)
    nodes = []

    def make(a, b):
        if b - a == 1:
            p = next(names)
            w = {(2 * a, 2 * a + 1): [p]}
            nodes.append((p, [], [], [], []))
            return [2 * a, 2 * a + 1], w, w.copy(), {2 * a}
        c = (a + b) // 2
        lt, lx, ly, lc = make(a, c)
        ht, hx, hy, hc = make(c, b)
        cut, cut2 = choose(lc, hc)
        assert cut <= lc and cut2 <= hc and len(cut) == len(cut2)
        k = len(cut)

        def runs(t, cuts):
            r = [[]]
            for i in t:
                r[-1].append(i)
                if i in cuts:
                    r.append([])
            return r

        l, h = runs(lt, cut), runs(ht, cut2)
        p = next(names)
        w = [next(names) for _ in l]
        v = [next(names) for _ in h]
        t = [i for pair in zip(l, h, strict=True) for run in pair for i in run]
        pos = {
            i: j
            for j, pair in enumerate(zip(l, h, strict=True))
            for run in pair
            for i in run
        }

        def child(left, right):
            out = {}
            for e, u in left.items():
                if e[0] not in cut or e[1] != e[0] + 1:
                    out[e] = u + [-w[pos[e[0]]]]
            for e, u in right.items():
                if e[0] not in cut2 or e[1] != e[0] + 1:
                    out[e] = [v[pos[e[1]]]] + u
            return out

        x, y = child(lx, hx), child(ly, hy)
        y[2 * c - 1, 2 * c] = [v[0], p, -w[-1]]
        pr = []
        rr = []
        for j in range(k + 1):
            pi = [v[j], p, -w[j]]
            e = (l[j][-1], h[j][0])
            x[e] = pi
            pr.append(e)
            if j < k:
                e = (l[j + 1][0], h[j][-1])
                rr.append(e)
                x[e] = [v[j], p, -w[j + 1]]
                y[l[j][-1], l[j + 1][0]] = pi
                y[h[j][-1], h[j + 1][0]] = [v[j + 1], p, -w[j + 1]]
        nodes.append((p, w, v, pr, rr))
        return t, x, y, (lc - cut) | (hc - cut2)

    t, x, y, _ = make(0, 1 << d)
    return t, x, y, nodes[::-1]


def ev(u, images):
    return mul(*(images[i] if i > 0 else inverse(images[-i]) for i in u))


def verify(t, x, y, nodes):
    n = len(t) - 1
    assert len(x) == len(y) == n
    z = [x[edge(a, b)] if a < b else inverse(x[edge(a, b)]) for a, b in pairwise(t)]
    q = coordinates(t, z, iter([[]] * n))[0]
    for j, u in enumerate(q):
        assert y[j, j + 1] == (u if t.index(j) < t.index(j + 1) else inverse(u))
    rec = {}
    for p, w, v, pr, rr in nodes:

        def strip(e, p=p):
            u = x[e]
            j = u.index(p)
            return mul(inverse(ev(u[: j - 1], rec)), u, inverse(ev(u[j + 2 :], rec)))

        if w:
            ps = list(map(strip, pr))
            rs = list(map(strip, rr))
            rec[w[0]] = [w[0]]
            rec[v[0]] = [v[0]]
            rec[p] = mul([-v[0]], ps[0], [w[0]])
            for j, r in enumerate(rs):
                rec[w[j + 1]] = mul(inverse(r), ps[j], rec[w[j]])
                rec[v[j + 1]] = mul(ps[j + 1], rec[w[j + 1]], inverse(rec[p]))
        else:
            for u in x.values():
                if p in u:
                    j = u.index(p)
                    rec[p] = mul(
                        inverse(ev(u[:j], rec)), u, inverse(ev(u[j + 1 :], rec))
                    )
                    break
    assert len(rec) == n + 2 * sum(bool(w) for _, w, *_ in nodes)
    assert all(u == [i] for i, u in rec.items())


def transform(x, y, nodes, choose):
    by_node = defaultdict(list)
    ps = {p for p, *_ in nodes}
    for u in [*x.values(), *y.values()]:
        (p,) = ps.intersection(u)
        by_node[p].append(u)
    img = {}
    cost = 0
    for p, w, v, _, _ in nodes:
        words = by_node[p]
        if not words:
            continue
        if not w:
            u, a = words
            assert a == u
            i = u.index(p)
            img[p] = mul(inverse(ev(u[:i], img)), [p], inverse(ev(u[i + 1 :], img)))
            cost += 2
            continue
        lists = defaultdict(list)
        for u in words:
            j = u.index(p)
            lists[u[j - 1]].append(ev(u[: j - 1], img))
            lists[-u[j + 1]].append(ev(inverse(u[j + 2 :]), img))
        assert set(lists) == set(w + v)
        img[p] = [p]
        cost += 3 * len(words)
        for i, bag in lists.items():
            assert len(bag) in (2, 4)
            if len(bag) == 2:
                assert bag[0] == bag[1]
            else:
                assert all(bag.count(u) in (2, 4) for u in bag)
            shift = inverse(choose(bag))
            img[i] = shift + [i]
            cost += sum(len(mul(u, shift)) for u in bag)
    assert cost == metric(ev(u, img) for u in [*x.values(), *y.values()])
    return cost


def rare(d, rng):
    def choose(l, h):
        k = len(l | h)
        r = min(len(l), len(h), max(0, k // (3 * d)))
        return set(rng.sample(sorted(l), r)), set(rng.sample(sorted(h), r))

    return build(d, choose)


def endpoint_price(t, nodes):
    # Recover runs just from the final order and known value blocks.
    it = iter(nodes)

    def visit(seq, a, b, c, d):
        _, w, v, _, _ = next(it)
        if b - a == 2:
            return 2 if t.index(a + 1) == t.index(a) + 1 else 0
        mid = (a + b) // 2
        parts = [[]]
        for i in seq:
            if parts[-1] and (parts[-1][0] < mid) != (i < mid):
                parts.append([])
            parts[-1].append(i)
        assert len(parts) == 2 * len(w)
        cost = 3 * (4 * len(w) - 2)

        def descend(runs, alphabet, old, left):
            nonlocal cost
            nxt = {}
            for j, (r, name) in enumerate(zip(runs, alphabet, strict=True)):
                first, last = old[r[0]], old[r[-1]]
                if left and j == 0:
                    z = last
                elif not left and j == len(runs) - 1:
                    z = first
                else:
                    cost += 2 * len(mul(first, inverse(last)))
                    z = min(first, last)
                for i in r:
                    nxt[i] = mul(old[i], inverse(z), [name])
            return nxt

        nc = descend(parts[::2], w, c, True)
        nd = descend(parts[1::2], v, d, False)
        return cost + visit(list(nd), mid, b, c, nd) + visit(list(nc), a, mid, nc, d)

    empty = {i: [] for i in t}
    return visit(t, 0, len(t), empty, empty)


def main():
    rng = Random(19041)

    def choose(l, h):
        k = rng.randrange(min(len(l), len(h)) + 1)
        return set(rng.sample(sorted(l), k)), set(rng.sample(sorted(h), k))

    n = 0
    for d in range(8):
        for t, x, y, nodes in [rare(max(1, d), rng)] + [
            build(d, choose) for _ in range(6)
        ]:
            verify(t, x, y, nodes)
            assert endpoint_price(t, nodes) == transform(x, y, nodes, min)
            transform(x, y, nodes, rng.choice)
            transform(x, y, nodes, lambda bag: [])
            n += 1
    print(
        "Crossings, inverse switch coordinates and both reset costs passed on",
        n,
        "orders.",
    )


if __name__ == "__main__":
    main()
