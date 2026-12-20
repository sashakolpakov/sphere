"""Check the minimal products, exact alternating rows and two-edge decoding."""

from itertools import combinations
from random import Random

from verify_alternating_transport_products import many
from verify_batched_rotation_faces import UnionFind
from verify_residue_complements import cycles, inv, length
from verify_six_tree_batches import summary


def joined(d, edges):
    uf = UnionFind(d)
    tree = []
    for slot in edges:
        _i, u, v = slot
        if uf.join(u, v):
            tree.append(slot)
    return uf, tree


def check_internal(d, t, tree, arrows):
    # Contract the chosen tree in the cyclic slot orders. Read a balanced
    # parenthesis string per component and recover the internal arrows.
    lists = [
        [(i, u, 0) for i in range(t)] + [(i, u, 1) for i in reversed(range(t))]
        for u in range(d)
    ]
    for i, u, v in tree:
        a = (i, u, 0)
        b = (i, v, 1)
        l = next(row for row in lists if a in row)
        r = next(row for row in lists if b in row)
        assert l is not r
        lists.remove(l)
        lists.remove(r)
        j = l.index(a)
        k = r.index(b)
        lists.append(l[j + 1 :] + l[:j] + r[k + 1 :] + r[:k])
    mates = {}
    for i, u, v in arrows - set(tree):
        a = (i, u, 0)
        b = (i, v, 1)
        mates[a] = b
        mates[b] = a
    seen = set()
    for order in lists:
        live = set(order)
        stack = []
        for a in order:
            if a not in mates or mates[a] not in live:
                continue
            if a in seen:
                assert stack.pop() == mates[a]
            else:
                stack.append(a)
                seen.add(mates[a])
        assert not stack
    return {
        (i, u, v) for i, u, v in arrows if (i, u, 0) in seen or (i, v, 1) in seen
    } | set(tree)


def decode(r, p, f, given):
    d = len(r[0])
    all_arrows = {(i, u, v) for i, g in enumerate(f) for u, v in enumerate(g)}
    known = {e for e in all_arrows if e[0] in given}
    _, tree = joined(d, sorted(known))
    for i, g in enumerate(r):
        if i in given:
            continue
        for cyc in cycles(g):
            for a, b in combinations(cyc, 2):
                ab = [(i, x, f[i][x]) for x in (a, b)]
                if len(joined(d, tree + ab)[1]) == len(tree) + 2:
                    tree += ab
                    known.add(ab[0])
                    break
    known |= check_internal(d, len(r), tree, all_arrows)
    for i, a, b in list(known):
        x, y = a, b
        while True:
            x, y = r[i][x], p[i][y]
            known.add((i, x, y))
            if x == a:
                break
    assert known <= all_arrows
    _, end = joined(d, sorted(known))
    assert len(end) == d - 1
    assert check_internal(d, len(r), end, all_arrows) == all_arrows


def check(r, p, f):
    d = len(r[0])
    e = tuple(range(d))
    H = many(r)
    assert H == many(p) and length(H) == d - 1 == sum(map(length, r))
    regs = []
    for u, v, g in zip(r, p, f, strict=True):
        assert many([u, g]) == many([g, v])
        for cyc in cycles(u):
            for i in cyc[:-1]:
                regs.append(tuple(x for x in [-i, u[i], -g[u[i]], g[i]] if x))
    a = [many((inv(x), y)) for x, y in zip([e] + f, f + [e], strict=True)]
    b = p + [inv(H)]
    w = []
    for i in e:
        j = i
        row = []
        for x, y in zip(a, b, strict=True):
            k = x[j]
            j = y[k]
            row.extend(z for z in [-k, j] if z)
        assert j == i
        w.append(tuple(row))
    ans = summary(d - 1, regs)
    assert ans == summary(d - 1, w)
    if not ans[0] and all(t % 2 for t in ans[1]) and sum(map(length, a)) == 2 * d - 2:
        for given in [set(), {0}, {1}]:
            decode(r, p, f, given)
        return True
    return False


def conjugator(g, h, rng):
    a = list(cycles(g))
    b = list(cycles(h))
    rng.shuffle(b)
    m = [None] * len(g)
    for q in a:
        z = next(v for v in b if len(v) == len(q))
        b.remove(z)
        k = rng.randrange(len(z))
        for i, j in zip(q, z[k:] + z[:k], strict=True):
            m[i] = j
    return tuple(m)


def main():
    rng = Random(307)
    ok = False
    for m in range(1, 6):
        d = 2 * m + 1
        r = tuple((1 - i) % d for i in range(d))
        R = tuple((-i) % d for i in range(d))
        P = many([R, r, R])
        for _ in range(16):
            pi = conjugator(r, R, rng)
            for sig in [many([inv(pi), R]), conjugator(R, P, rng)]:
                val = check([r, R], [R, P], [pi, sig])
                if sig == many([inv(pi), R]):
                    rows = [
                        tuple(x for x in [-j, g[j], -z[g[j]], z[j]] if x)
                        for g, z in [(r, pi), (R, sig)]
                        for j in range(d)
                        if j < g[j]
                    ]
                    assert summary(d - 1, rows) == (0, (), 1)
                if val and m > 1:
                    a = list(range(d))
                    a[0], a[1] = 1, 0
                    a = tuple(a)
                    b = many([inv(pi), a, pi])
                    assert check(
                        [a, many([a, r]), R], [b, many([b, R]), P], [pi, pi, sig]
                    )
                    ok = True
    assert ok
    print("Minimal products, based groups and contraction decoder agree.")


if __name__ == "__main__":
    main()
