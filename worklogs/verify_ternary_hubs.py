"""Check the cut forest, its signed words and plane tests.
From the repo, run PYTHONPATH=worklogs python3 -B /tmp/verify_ternary_hubs.py.
"""

from collections import Counter
from itertools import combinations, permutations
from random import Random

from verify_ternary_orders import inverse, multiply, orders, rank, rows, tree
from verify_ternary_series import graph, join, partition


def perm_rows(p):
    t, out = set(p), []
    while t:
        i, c = min(t), []
        while i in t:
            t.remove(i)
            c.append(i)
            i = p[i]
        out.append(c)
    return out


def first(p, cuts):
    q = {}
    for i in cuts:
        j = p[i]
        while j not in cuts:
            j = p[j]
        q[i] = j
    return q


def interval(a, b, n):
    return [(a + i + 1) % n for i in range((b - a - 1) % n + 1)]


def cut_data(cuts, pi):
    n, rev = 2 * len(pi), inverse(pi)
    succ = dict(zip(cuts, cuts[1:] + cuts[:1]))
    paths = {c: interval(cuts[j - 1], c, n) for j, c in enumerate(cuts)}
    owner = {i: c for c in cuts for i in paths[c]}
    # Matching from a slot to its partner, then predecessor.
    p = {
        i: 2 * pi[i // 2] if not i % 2 else (2 * rev[i // 2] - 1) % n for i in range(n)
    }
    rho = first(p, cuts)
    lam = {i: succ[rho[i]] for i in cuts}
    return succ, paths, owner, rho, lam


def split_edges(cuts, owner, pi):
    part = list(range(2 * len(pi)))
    beta = 0
    for i, j in enumerate(pi):
        beta += not join(part, owner[2 * i], owner[2 * j + 1])
    return {c: part[c] for c in cuts}, beta


def rotate(w):
    return min(tuple(w[j:] + w[:j]) for j in range(len(w)))


def inv_word(w):
    return [-z for z in reversed(w)]


def verify_forest(cuts, pi, data):
    _succ, paths, owner, rho, lam = data
    part, beta = split_edges(cuts, owner, pi)
    assert beta == 0
    comps = perm_rows(lam)
    assert len(comps) == len(cuts) - len(pi)
    assert all(len({part[c] for c in cc}) == 1 for cc in comps)
    # Contract matched letters symbolically in the actual forward path rows.
    # Separate letters per marker, even at occurrences of the same hub.
    n = 2 * len(pi)
    rev = inverse(pi)
    x = [-(i // 2 + 1) if not i % 2 else rev[i // 2] + 1 for i in range(n)]
    marker = {c: n + c + 1 for c in cuts}
    w = [
        [x[j] for j in paths[c]] + [marker[c], -marker[cuts[k - 1]]]
        for k, c in enumerate(cuts)
    ]
    for i in range(1, len(pi) + 1):
        a = next(t for t in w if i in t)
        b = next(t for t in w if -i in t)
        assert a is not b
        j, k = a.index(i), b.index(-i)
        w.remove(a)
        w.remove(b)
        w.append(a[j + 1 :] + a[:j] + b[k + 1 :] + b[:k])
    forward = [rotate(inv_word(t)) for t in w]
    expected = [
        rotate([z for c in cc for z in (-marker[c], marker[rho[c]])]) for cc in comps
    ]
    assert sorted(forward) == sorted(expected)
    # Decode a forest from plane trees, one marked gap per vertex and Lambda.
    mate = {}
    for i, j in enumerate(pi):
        mate[2 * i] = 2 * j + 1
        mate[2 * j + 1] = 2 * i
    # Permute the slots and decode only from an anonymous rotation, gap
    # markers and a root per component. The path labels come from Lambda.
    rename = list(range(n))
    Random(509).shuffle(rename)
    anon = {rename[i]: rename[j] for i, j in mate.items()}
    back = {
        rename[i]: rename[P[k - 1]] for P in paths.values() for k, i in enumerate(P)
    }
    gaps = {rename[c] for c in cuts}
    restore = {}
    for cc in comps:
        origin = rename[cc[0]]
        d = origin
        k = 0
        while True:
            if d in gaps:
                x = d
                for j in reversed(paths[cc[k]]):
                    restore[x] = j
                    x = back[x]
                assert x == d
                k += 1
            d = back[anon[d]]
            if d == origin:
                break
        assert k == len(cc)
    assert len(restore) == n
    assert all(restore[anon[i]] == mate[restore[i]] for i in anon)


def planar(a, b):
    return (
        len(set(partition(len(a), a, b))) == 1
        and len(rows(a)) + len(rows(b)) + len(rows(multiply(a, b))) == len(a) + 2
    )


def restrict(a, turns, labels):
    idx = {j: i for i, j in enumerate(labels)}
    return tuple(idx[a[j]] for j in labels), tuple(idx[turns[j]] for j in labels)


def xor(w):
    v = 0
    for k in w:
        v ^= 1 << abs(k)
    return v


def solve(shape, bits, pi, stats, example=False):
    r = len(pi)
    n = 2 * r
    t = tuple(range(1, r)) + (0,)
    tp = multiply(t, pi)
    b = orders(shape, bits, pi)[4]
    u = inverse(tuple(x // 2 for x in b[::2]))
    v = tuple(x // 2 for x in b[1::2])
    l = multiply(v, inverse(t))
    h = graph(shape, bits, pi)[0]
    cuts = [i for i in range(n) if h.count(h[i]) > 1]
    hubs = {h[i] for i in cuts}
    assert len(cuts) == r - 1 + len(hubs)
    fixed = (
        {2, 9}
        if example
        else {next(h[i] for i in cuts if i % 2 == k) for k in range(2)}
    )
    w = [
        [
            s * (a + 1)
            for s, a in (
                (1, h[2 * i]),
                (-1, h[2 * i - 1]),
                (1, h[2 * j + 1]),
                (-1, h[2 * j]),
            )
            if a not in fixed
        ]
        for i, j in enumerate(pi)
    ]
    full = rank([xor(q) for q in w]) == r - 1
    data = cut_data(cuts, pi)
    succ, _paths, owner, rho, lam = data
    part, beta = split_edges(cuts, owner, pi)
    stats["pairs"] += 1
    if beta:
        assert not full
        return
    stats["forests"] += 1
    verify_forest(cuts, pi, data)
    reduced = [
        [z for c in cc for z in (h[c], h[rho[c]]) if z not in fixed]
        for cc in perm_rows(lam)
    ]
    assert full == (rank([xor(q) for q in reduced]) == len(hubs) - 2)
    i0 = [i for i in range(r) if 2 * i in cuts]
    i1 = [i for i in range(r) if (2 * i - 1) % n in cuts]
    a = first(pi, i0)
    d = first(tp, i1)
    assert all(rho[((2 * d[i] - 1) % n)] == (2 * i - 1) % n for i in i1)
    assert all(rho[2 * i] == 2 * a[i] for i in i0)
    for native, turn, rr, inds in ((u, pi, a, i0), (l, tp, d, i1)):
        aa, bb = restrict(native, rr, inds)
        assert len(rows(turn)) == len(rows(bb))
        assert len(rows(multiply(native, turn))) == len(rows(multiply(aa, bb)))
        assert planar(native, turn) == planar(aa, bb)
    if not full:
        return
    stats["full"] += 1
    count = sum(len(rows(z)) for z in (pi, tp, multiply(u, pi), multiply(v, pi)))
    assert (count >= r + 3) == (planar(u, pi) and planar(l, tp))
    if example:
        assert count == r + 3
        for i in (1, 0, 4, 5, 10, 11):
            assert any(
                abs(q[k]) == i + 1
                and (len(q) == 1 or (len(q) == 3 and q[k - 1] == -q[k - 2]))
                for q in w
                for k in range(len(q))
            )
            w = [[k for k in q if abs(k) != i + 1] for q in w]
    # Delete arbitrary entire repeated vertices.  Keep one hub per type.
    for s in range(1, min(4, len(hubs) - 1)):
        for gone in combinations(sorted(hubs), s):
            keep = [i for i in cuts if h[i] not in gone]
            if len({i % 2 for i in keep}) < 2:
                continue
            stats["omissions"] += 1
            removed = [i for i in cuts if h[i] in gone]
            p = list(range(n))
            restore = [c for c in removed if not join(p, part[c], part[succ[c]])]
            _, pp, oo, _, _ = cut_data(keep, pi)
            _, defect = split_edges(keep, oo, pi)
            assert len(restore) == defect <= len(removed) - len(gone)
            if example and gone == (1,):
                assert defect == 1
                assert all(
                    len({h[(q[0] - 1) % n], *(h[i] for i in q)}) == len(q) + 1
                    for q in pp.values()
                )
            keep2 = sorted(keep + restore)
            verify_forest(keep2, pi, cut_data(keep2, pi))
            if count != r + 3:
                continue
            # Every removed hub has a plane one-cycle restriction.
            for z in gone:
                indices = [i for i in cuts if h[i] == z]
                turn = first(rho, indices)
                # U acts in the forward order. On V use the reversed order
                # together with the inverse first return, hence still forward.
                k = len(indices)
                rr = tuple(indices.index(turn[i]) for i in indices)
                assert planar(tuple(range(1, k)) + (0,), rr)
            closed = {
                i
                for c in perm_rows(rho)
                if len({h[a] for a in c}) == 1 and h[c[0]] in gone
                for i in c
            }
            p = list(range(n))
            extra = [
                c
                for c in removed
                if c not in closed and not join(p, part[c], part[succ[c]])
            ]
            assert len(extra) <= defect
            if len(extra) < defect:
                stats["free_savings"] += 1
            keep3 = sorted(keep + list(closed) + extra)
            target = first(rho, keep3)
            # Record successor slots only at extra positions, peeling in
            # reverse. A new singleton points to itself.
            q = target.copy()
            todo = []
            for c in reversed(extra):
                todo.append((c, q[c]))
                q = first(q, [a for a in q if a != c])
            assert q == {**first(rho, keep), **{c: rho[c] for c in closed}}
            for c, d in reversed(todo):
                if d != c:
                    a = next(x for x in q if q[x] == d)
                    q[a] = c
                q[c] = d
            assert q == target
            verify_forest(keep3, pi, cut_data(keep3, pi))


def main():
    rng = Random(461)
    stats = Counter()
    t = (None, None, None)
    solve(
        (None, (None, None, (None, t, None)), (None, t, None)),
        (0, 1, 0, 1, 1, 0),
        (1, 6, 5, 4, 2, 3, 0),
        stats,
        True,
    )
    for r in (3, 5, 7, 9, 21):
        for _ in range(10):
            shape = tree(r - 1, rng)
            bits = rng.sample([0, 1] * ((r - 1) // 2), r - 1)
            for pi in (
                permutations(range(r))
                if r <= 5
                else [tuple(rng.sample(range(r), r)) for _ in range(50)]
            ):
                solve(shape, bits, pi, stats)
    print(stats)


if __name__ == "__main__":
    main()
