"""Check commutator returns against the unexpanded positive presentation."""

from collections import Counter
from random import Random

from verify_all_commuting_registers import invariants
from verify_common_insertion import pair
from verify_half_turn_forest import random_tree_list
from verify_register_first_return import hom
from verify_residue_complements import cycles
from verify_two_hub_rotations import c, cyc, inv, mul, o


def representatives(v, w):
    return (
        {i: g for g, C in enumerate(cycles(v)) for i in C}
        if w is None
        else {i: min(i, w[i]) for i in range(len(w))}
    )


def tree(src, dst, edges):
    parent = list(range(1 + max(max(src.values()), max(dst.values()))))
    selected = set()
    for e in edges:
        x = parent[src[e]]
        y = parent[dst[e]]
        if x != y:
            selected.add(e)
            parent = [x if a == y else a for a in parent]
    return selected


def actual(v, b, root):
    w = mul(b, v)
    prev = mul(inv(v), b, v)
    d = len(v)
    src = representatives(v, b)
    dst = {i: src[v[i]] for i in range(d)}
    T = tree(src, dst, range(d))
    assert len(T) == d // 2 - 1
    if root is not None:
        left = representatives(v, None)
        right = {i: j + c(v) for i, j in representatives(w, None).items()}
        dual = tree(left, right, set(range(d)) - T)
        assert len(dual) == c(v) + c(w) - 1
    rows = [[i + 1] for i in T]
    for g, omit in ((v, None), (w, root)):
        for C in cycles(g):
            if omit not in C:
                rows.append([i + 1 for i in C])
    for C in cycles(mul(b, prev)):
        if root is not None and (root in C or b[root] in C):
            continue
        if min(C) < min(b[i] for i in C):
            rows.append([j for i in C for j in (1 + i, -1 - prev[i])])
    return rows


def checked(u, stats):
    d = len(u)
    q = d // 2
    a = cyc(d, tuple(range(d)))
    b = tuple((i + q) % d for i in range(d))
    v = mul(a, u)
    w = mul(b, v)
    if o(v, b) != 1:
        return
    assert o(b, u) == c(u) - q + 1
    raw = [[i for i in C] for g in (u, v, w) for C in cycles(g) if 0 not in C]
    alt = actual(v, b, 0)
    assert invariants(d - 1, raw) == invariants(d, alt)
    stats["abelian"] += 1
    if q <= 5:
        t = hom(d - 1, raw, {})
        assert t == hom(d, alt, {})
        stats["symmetric"] += 1
        if t > 1:
            stats["multiple"] += 1
    if c(u) + c(v) + c(w) == d + 2:
        stats["balanced"] += 1


def full(p, y, stats):
    m = len(p)
    if o(p, y) != 1:
        return
    b = tuple((i + m) % (2 * m) for i in range(2 * m))
    v = p + tuple(m + j for j in y)
    actual_rows = actual(v, b, None)
    # Independent computation with separate p,y arrow labels on m sites.
    both = p + y
    T = tree({i: i % m for i in range(2 * m)}, dict(enumerate(both)), range(2 * m))
    raw = [[i + 1] for i in T]
    for g, base in ((p, 1), (y, m + 1)):
        raw.extend([base + i for i in C] for C in cycles(g))
    for C in cycles(mul(inv(p), y)):
        raw.append([j for i in C for j in (1 + m + i, -1 - inv(p)[y[i]])])
    for C in cycles(mul(p, y)):
        raw.append([j for i in C for j in (1 + m + i, 1 + y[i])])
    assert len(raw) == len(actual_rows)
    assert invariants(2 * m, raw) == invariants(2 * m, actual_rows)
    if m <= 6:
        assert hom(2 * m, raw, {}) == hom(2 * m, actual_rows, {})
    stats["complete"] += 1


def main():
    stats = Counter()
    rng = Random(81429)
    for q in range(1, 10):
        for _ in range(45):
            checked(random_tree_list(q, rng), stats)

            def perm(q=q):
                return tuple(rng.sample(range(q), q))

            full(pair(perm(), perm()), pair(perm(), perm()), stats)
    assert min(stats.values()) > 0 and stats["multiple"] > 0
    print(stats)


if __name__ == "__main__":
    main()
