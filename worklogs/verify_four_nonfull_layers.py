"""Compare four marked layers with the based component graph."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_batched_rotation_faces import UnionFind, invert_word
from verify_cross_cycle_label_exchanges import owners
from verify_residue_complements import cycles, inv, mul
from verify_six_tree_batches import (
    cc,
    construct,
    examples,
    summary,
    switch,
    trace,
    transitive,
)


def orbits(p, matching):
    parts = cycles(p)
    own = owners(parts)
    uf = UnionFind(len(parts))
    for i, j in matching:
        uf.join(own[i], own[j])
    groups = {}
    o = [groups.setdefault(uf.root(own[i]), len(groups)) for i in range(len(p))]
    gap = len(matching) + 2 * len(groups) - len(parts) - cc(switch(p, matching))
    assert gap >= 0 and gap % 2 == 0
    return len(groups), o, gap // 2


def pin(edges):
    """Pin tree edges, number all others from one."""
    own = {}
    for x, y in edges:
        for j in [x, y]:
            own.setdefault(j, len(own))
    uf = UnionFind(len(own))
    gens = 0
    words = []
    for x, y in edges:
        if uf.join(own[x], own[y]):
            words.append(())
        else:
            gens += 1
            words.append((gens,))
    assert len(edges) - gens == len(own) - 1
    return words, gens


def raw_table(p, a, b):
    """Pin directly in the four-colour graph and read all six returns."""
    n = len(p)
    ident = tuple(range(n))
    table = [ident, switch(ident, a), p, switch(p, b)]
    labels, gens = pin(
        [(i, n + t) for matching in table for i, t in enumerate(matching)]
    )
    words = []
    for j, k in combinations(range(4), 2):
        t = mul(inv(table[k]), table[j])
        for c in cycles(t):
            word = ()
            for i in c:
                word += labels[n * j + i] + invert_word(labels[n * k + t[i]])
            words.append(word)
    return summary(gens, words)


def first(p, a, b):
    """Dart differences after pinning on the P graph."""
    d = a + b
    own = owners(cycles(p))
    labels, gens = pin([(own[i], own[j]) for i, j in d])
    z = {}
    for (i, j), word in zip(d, labels, strict=True):
        z[i], z[j] = word, invert_word(word)
    words = []
    for used in (a, b, d):
        live = {i for pair in used for i in pair}
        for row in cycles(switch(p, used)):
            words.append(tuple(x for i in row if i in live for x in z[i]))
    return summary(gens, words)


def second(p, a, b, u, v, r):
    """Potential edges g,h on the p,v,u classes, ordered g then h."""
    edges = []
    index = []
    for perm, src, end in ((switch(p, b), r, v), (p, v, u)):
        t = len(index)
        ids = {}
        for row in cycles(perm):
            assert len({(src[i], end[i]) for i in row}) == 1
            ids.update(dict.fromkeys(row, len(edges)))
            edges.append(((t, src[row[0]]), (t + 1, end[row[0]])))
        index.append(ids)
    labels, gens = pin(edges)
    gh = [labels[index[0][i]] + labels[index[1][i]] for i in range(len(p))]
    return summary(gens, [gh[i] + invert_word(gh[j]) for i, j in a] + [()])


def check(p, a, b):
    q = switch(p, a, b)
    assert transitive(p, q)
    _, u, hu = orbits(p, a)
    _, v, hv = orbits(p, b)
    _, r, hr = orbits(q, a)
    _, s, hs = orbits(q, b)
    total = hu + hv + hr + hs
    ans = first(p, a, b)
    if len(p) <= 20:
        assert raw_table(p, a, b) == ans
    assert ans[0] + sum(d % 2 == 0 for d in ans[1]) >= total
    if not total:
        assert ans == second(p, a, b, u, v, r)
        assert ans == second(p, b, a, v, u, s)
        assert ans == second(q, a, b, r, s, u)
        assert ans == second(q, b, a, s, r, v)
    return ans, total, any(max(x) for x in (u, v, r, s))


def doubled(rng):
    """Start with both involutions on the same sites, then split the names."""
    total = 0
    for n in (2, 4, 6, 8, 10):
        ident = tuple(range(n))
        a = [(i, i + 1) for i in range(0, n, 2)]
        for _ in range(25):
            seq = rng.sample(ident, n)
            b = list(zip(seq[::2], seq[1::2], strict=True))
            p = tuple(rng.sample(ident, n))
            pp = tuple(range(n, 2 * n)) + p
            bb = [(i + n, j + n) for i, j in b]
            if not transitive(pp, switch(pp, a, bb)):
                continue
            assert tuple(pp[pp[i]] for i in ident) == p
            assert trace(switch(pp, a, bb), n) == mul(
                p, switch(ident, b), switch(ident, a)
            )
            assert raw_table(p, a, b) == check(pp, a, bb)[0]
            total += 1
    return total


def main():
    rng = Random(575421)
    results = Counter()
    for x, z, a in examples(rng):
        circle, (b1, b2, b3, _, _, _) = construct(x, z, a, rng)
        # Delete the extra sites in the two closing batches by first return.
        p = trace(switch(circle, b1), 2 * len(x))
        assert trace(p, len(x)) == x and trace(switch(p, b2, b3), len(x)) == z
        ans, total, disconnected = check(p, list(cycles(a)), b2 + b3)
        assert not total and not disconnected
        results["balanced"] += 1
    for n in (2, 4, 6, 8, 10):
        d = [(i, i + 1) for i in range(0, n, 2)]
        for _ in range(140):
            p = tuple(rng.sample(range(n), n))
            if not transitive(p, switch(p, d)):
                continue
            cut = rng.randrange(len(d) + 1)
            ans, total, disconnected = check(p, d[:cut], d[cut:])
            if total:
                results["positive defect"] += 1
            else:
                results["several orbits" if disconnected else "single orbits"] += 1
            if disconnected and ans == (0, (), 1):
                results["several orbits, unit tests"] += 1
    results["double"] = doubled(rng)
    print(results)
    assert min(results.values()) > 0


if __name__ == "__main__":
    main()
