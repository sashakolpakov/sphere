"""Round trips for alternating cyclic words on the two modular orders."""

from functools import cache
from itertools import permutations, product
from math import comb

# Names start at 1, so the signs of ports are ordinary integer signs.


def cycle(order):
    return dict(zip(order, order[1:] + order[:1]))


def cycles(p):
    assert set(p) == set(p.values())
    seen = set()
    out = []
    for i in sorted(p):
        if i in seen:
            continue
        row = []
        while i not in seen:
            seen.add(i)
            row.append(i)
            i = p[i]
        out.append(row)
    return out


def inverse(p):
    return {j: i for i, j in p.items()}


def component_rows(P, Q):
    back = inverse(P)
    G = {i: back[Q[i]] for i in P}
    return [[a for x in c for a in (-x, Q[x])] for c in cycles(G)]


def neighbours(rows):
    P, Q = {}, {}
    for row in rows:
        for k, x in enumerate(row):
            if x < 0:
                assert -x not in P
                P[-x], Q[-x] = row[k - 1], row[(k + 1) % len(row)]
                assert P[-x] > 0 and Q[-x] > 0
    assert set(P) == set(P.values()) == set(Q.values())
    return P, Q


def normalize(rows):
    # Only rotate the rows. Do not invert, reorder letters or freely reduce.
    out = []
    for row in rows:
        i = row.index(min(row))
        out.append(tuple(row[i:] + row[:i]))
    return sorted(out)


def restrict(p, keep):
    result = {}
    for i in keep:
        j = p[i]
        while j not in keep:
            j = p[j]
        result[i] = j
    return result


def splice(rows, w):
    (neg,) = (r for r in rows if -w in r)
    (pos,) = (r for r in rows if w in r)
    if neg is pos:
        raise ValueError("unmarked column is a loop after contraction")
    a, b = neg.index(-w), pos.index(w)
    u = neg[a + 1 :] + neg[:a]
    v = pos[b + 1 :] + pos[:b]
    # h_w = U, so h_w V = 1 becomes U V = 1.
    return [r for r in rows if r is not neg and r is not pos] + [u + v]


def compress(P, Q, deletion_order):
    rows = component_rows(P, Q)
    assert all(len(r) == 4 for r in rows)
    keep = set(P)
    for w in deletion_order:
        rows = splice(rows, w)
        keep.remove(w)
        p, q = restrict(P, keep), restrict(Q, keep)
        assert neighbours(rows) == (p, q)
        assert normalize(rows) == normalize(component_rows(p, q))
        assert all(len(r) >= 4 for r in rows)
    return normalize(rows)


@cache
def ternary(n):
    if not n:
        return ((),)
    return tuple(
        (a, b, c)
        for i in range(n)
        for j in range(n - i)
        for a, b, c in product(ternary(i), ternary(j), ternary(n - 1 - i - j))
    )


def expand(alpha, beta, trees):
    current = max(alpha)
    rows = []
    for row, tree in zip(component_rows(alpha, beta), trees, strict=True):
        leaves = iter(row[1:])

        def vertex(top, node, ends):
            nonlocal current
            ports = [top]
            for j, child in enumerate(node, 1):
                sign = 1 if (top < 0) == (j % 2 == 1) else -1
                if not child:
                    value = next(ends)
                    assert sign * value > 0
                else:
                    current += 1
                    value = sign * current
                    vertex(-value, child, ends)
                ports.append(value)
            assert len(ports) == 4
            rows.append(ports)

        vertex(row[0], tree, leaves)
        assert next(leaves, None) is None
    P, Q = neighbours(rows)
    assert len(cycles(P)) == len(cycles(Q)) == 1
    back = inverse(P)
    X = {i: back[Q[i]] for i in P}
    assert all(X[x] != x and X[X[x]] == x for x in X)
    assert normalize(component_rows(P, Q)) == normalize(rows)
    return P, Q


def signature(P, Q, marked):
    # Canonical naming of unmarked gaps, starting from marked gap 1.
    labels = {i: i for i in marked}
    for i in cycles(P)[0]:
        if i not in marked:
            labels[i] = 1 + len(labels)
    return tuple(sorted((labels[i], labels[P[i]], labels[Q[i]]) for i in P))


def example_orders(sizes):
    # Realize the specified relative cycles in two full orders.
    G = {}
    for k in sizes:
        first = len(G) + 1
        G.update(cycle(list(range(first, first + k))))
    for perm in permutations(range(2, len(G) + 1)):
        alpha = cycle((1,) + perm)
        beta = {i: alpha[G[i]] for i in G}
        if len(cycles(beta)) == 1:
            return alpha, beta
    raise ValueError("incompatible cycle parity")


def check_trees(sizes):
    alpha, beta = example_orders(sizes)
    rows = component_rows(alpha, beta)
    choices = []
    expected = 1
    for row in rows:
        v = len(row) // 2 - 1
        choices.append(ternary(v))
        expected *= comb(3 * v, v) // (2 * v + 1)
    seen = set()
    for trees in product(*choices):
        P, Q = expand(alpha, beta, trees)
        assert len(P) == 2 * (len(alpha) - len(rows))
        seen.add(signature(P, Q, alpha))
        order = sorted(set(P) - set(alpha))
        for seq in (order, order[::-1]):
            assert compress(P, Q, seq) == normalize(rows)
    assert len(seen) == expected
    return expected


def binary_defect(P, Q, pairs):
    rows = component_rows(P, Q)
    rows += [[-x, y] for x, y in pairs]
    pivots = {}
    for row in rows:
        v = 0
        for x in row:
            if abs(x) != 1:
                v ^= 1 << abs(x)
        while v:
            j = v.bit_length()
            if j not in pivots:
                pivots[j] = v
                break
            v ^= pivots[j]
    return len(P) - 1 - len(pivots)


def noncrossing(p, pairs):
    (row,) = cycles(p)
    pairs = [tuple(sorted((row.index(i), row.index(j)))) for i, j in pairs]
    return all(not a < c < b < d for a, b in pairs for c, d in pairs)


def blocks(g):
    P = cycle(list(range(1, 4 * g + 1)))
    Q = cycle([i + k for i in range(1, 4 * g + 1, 4) for k in (0, 3, 2, 1)])
    return P, Q


def check_marked():
    for g in (1, 2, 4, 12):
        P, Q = blocks(g)
        red = [(i, i + 1) for i in range(1, 4 * g + 1, 4)]
        blue = [(i + 1, i + 2) for i in range(1, 4 * g + 1, 4)]
        for p in (P, Q):
            assert noncrossing(p, red) and noncrossing(p, blue)
        assert binary_defect(P, Q, red + blue) == 0
        rows = compress(P, Q, range(4, 4 * g + 1, 4))
        assert len(rows) == g and all(len(r) == 6 for r in rows)

    # Same two orders and noncrossing marks, with an auxiliary forest but
    # parallel unmarked columns. The second contraction must detect a loop.
    P, Q = blocks(2)
    red, blue = [(1, 2), (3, 4)], [(2, 3), (4, 5)]
    for p in (P, Q):
        assert noncrossing(p, red) and noncrossing(p, blue)
    assert binary_defect(P, Q, red + blue) > 0
    try:
        compress(P, Q, [6, 7, 8])
    except ValueError as e:
        assert "loop" in str(e)
    else:
        raise AssertionError("undetected dependent columns")


if __name__ == "__main__":
    check_marked()
    totals = [
        check_trees(s)
        for s in ((2, 2), (3,), (4, 2), (5,), (6, 2), (7,), (3, 3), (4, 4))
    ]
    print("Signed splices and exact rooted multiplicities verified:", totals)
