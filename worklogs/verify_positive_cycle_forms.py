"""Pair sums in the full cycle, nested restricted forms and forest joins."""

from collections import Counter
from itertools import product
from random import Random

from verify_full_positive_cycle import edge_list, extend, table, tree
from verify_residue_complements import cycles
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def rank_basis(rows):
    pivots = {}
    indices = []
    for i, row in enumerate(rows):
        while row and row.bit_length() in pivots:
            row ^= pivots[row.bit_length()]
        if row:
            pivots[row.bit_length()] = row
            indices.append(i)
    return indices


def rank(rows):
    return len(rank_basis(rows))


def crosses(e, f):
    i, j = sorted(e)
    x, y = f
    return (i < x < j) ^ (i < y < j)


def matrix(edges, others):
    return [
        sum(1 << i for i, f in enumerate(others) if e != f and crosses(e, f))
        for e in edges
    ]


def flatten(parts):
    return [x for z in parts for x in z]


def grouped(R, pairs):
    return [
        sum(1 << i for i, (a, b) in enumerate(pairs) if ((row >> a) ^ (row >> b)) & 1)
        for row in [R[x] ^ R[y] for x, y in pairs]
    ]


def check_transition(C, strands, I, J, drop, rng):
    """Check the relative forest rank and all random-order splits."""
    known = set(I)
    current = mul(C, cyc(len(C), *(strands[i] for i in I)))
    parts = {x: j for j, z in enumerate(cycles(current)) for x in z}
    remaining = [i for i in J if i not in known]
    rng.shuffle(remaining)
    forest, rest = [], []
    for i in remaining:
        e = strands[i]
        a, b = (parts[k] for k in e)
        if a == b:
            rest.append(e)
        else:
            forest.append(e)
            parts = {x: (a if y == b else y) for x, y in parts.items()}
    assert len(forest) == drop
    for batch, delta in ((forest, -1), (rest, 1)):
        rng.shuffle(batch)
        for e in batch:
            nxt = mul(current, cyc(len(C), e))
            assert c(nxt) == c(current) + delta
            current = nxt


def page_map(C, strands, pairs, fixed, g, rng, stats):
    indices = flatten(pairs)
    M_edges = [strands[i] for i in indices]
    E_edges = flatten(fixed)
    slots = sorted(flatten(M_edges))
    label = {x: i for i, x in enumerate(slots)}
    m = len(pairs)
    a = rank(matrix(M_edges, M_edges)) // 2
    check_transition(C, strands, indices, list(range(len(strands))), g - a, rng)
    if not m:
        return

    def matching(edges):
        return cyc(4 * m, *((label[i], label[j]) for i, j in edges))

    Cr = cyc(4 * m, tuple(range(4 * m)))
    M = matching(M_edges)
    E = matching(E_edges)
    S = mul(Cr, E)
    P = mul(E, M)
    assert P == mul(M, E) and all(len(z) == 2 for z in cycles(P))
    assert c(S) == 2 * m + 1 and c(mul(S, P)) == 2 * m + 1 - 2 * a
    comps = orbs(S, P)
    assert len(comps) == 1 + m - a
    assert c(S) + c(mul(S, P)) == 2 * m + 2 * len(comps)
    # Reconstruct E using only the pairing of map edges and one bit for each.
    darts = list(cycles(P))
    ids = {x: i for i, z in enumerate(darts) for x in z}
    q = tuple(ids[E[z[0]]] for z in darts)
    vertices = [list(dict.fromkeys(ids[x] for x in z)) for z in comps]
    rotation = cyc(2 * m, *vertices)
    assert o(rotation, q) == 1
    assert len(cycles(q)) == m and m + 1 - len(vertices) == a
    recovered = []
    for i, j in cycles(q):
        x, y = darts[i]
        u, v = darts[j]
        if E[x] == v:
            u, v = v, u
        recovered.extend(((x, u), (y, v)))
    ex = cyc(4 * m, *recovered)
    assert ex == E and mul(S, ex) == Cr and mul(ex, P) == M
    stats["page_maps"] += 1
    stats["split_map"] += int(len(comps) > 1)
    stats["positive_page_rank"] += int(a > 0)


def check(A, h, F, rng, stats):
    """Use names in the actual numerical D order."""
    n = len(A)
    C = cyc(2 * n, tuple(range(2 * n)))
    D = cyc(n, tuple(range(n)))
    B0 = mul(A, inv(D))
    back = inv(A)
    strands = [(2 * i, 2 * back[i] + 1) for i in range(n)]
    pairs = [tuple(e) for e in cycles(h)]
    rng.shuffle(pairs)
    pairs.sort(key=lambda e: F[e[0]] == e[0])
    t = sum(F[a] != a for a, b in pairs)
    fixed = [((2 * a, 2 * b), (2 * back[a] + 1, 2 * back[b] + 1)) for a, b in pairs]
    E = flatten(fixed)
    for page in (E[: 2 * t], E[2 * t :]):
        assert not any(matrix(page, page))
    R = matrix(strands, strands)
    assert rank(R) == n + 1 - c(A) - c(B0)
    T = matrix(E[: 2 * t], E[2 * t :])
    X = grouped(R, pairs)
    assert X == grouped(matrix(E, E), [(i, i + 1) for i in range(0, n, 2)])
    names = {i: j for j, pair in enumerate(pairs) for i in pair}
    words = []
    for z in cycles(A) + cycles(B0):
        row = 0
        for i in z:
            row ^= 1 << names[i]
        words.append(row)
    good = rank(words) == n // 2
    assert good == (rank(X) == rank(R))
    stats["forms"] += 1
    if not good:
        return
    stats["binary"] += 1
    g = rank(R) // 2
    stats["positive_g"] += g > 0
    assert g <= rank(T)
    page_map(C, strands, pairs[:t], fixed[:t], g, rng, stats)
    page_map(C, strands, pairs[t:], fixed[t:], g, rng, stats)
    old = pairs
    choices = pairs[:t] if rng.randrange(2) else pairs[t:]
    for _ in range(n):
        J = flatten(old)
        rows = matrix([strands[i] for i in J], [strands[i] for i in J])
        assert rank(rows) == 2 * g
        paired = [rows[J.index(i)] ^ rows[J.index(j)] for i, j in choices]
        basis = rank_basis(paired)
        assert len(basis) == g
        selected = [choices[i] for i in basis]
        I = flatten(selected)
        sub = [strands[i] for i in I]
        a = rank(matrix(sub, sub)) // 2
        assert 0 <= a <= g
        check_transition(C, strands, I, J, g - a, rng)
        stats["transitions"] += 1
        stats["forest_joins"] += g - a
        stats["proper_nested"] += 0 < a < g
        if g == a:
            break
        old = choices = selected
        g = a
    else:
        raise AssertionError("unexpected sequence of strict drops")


def normalized(A, h, F, D):
    order = tuple(cycles(D)[0])
    return tuple(mul(inv(order), X, order) for X in (A, h, F))


def main():
    rng = Random(37107)
    stats = Counter()
    passes = []
    for n in (4, 6, 8, 10):
        h = tuple(i ^ 1 for i in range(n))
        for _ in range(2000):
            A = tuple(rng.sample(range(n), n))
            B = tuple(rng.sample(range(n), n))
            p, K, L = table(h, A, B)
            if c(K) + c(L) != n + 2 or o(h, p, K) != 1:
                continue
            pairs = list(edge_list(h, A, rng))
            use = tree(K, pairs, rng)
            hx, Ax, Bx, F, P = extend(h, A, B, K, L, pairs, use)
            D = mul(F, inv(Bx), Ax, P)
            block = normalized(Ax, hx, F, D)
            prev = stats["binary"]
            check(*block, rng, stats)
            if stats["binary"] != prev:
                passes.append(block)
    A = (4, 5, 2, 6, 3, 7, 0, 1)
    B = (4, 7, 5, 6, 0, 2, 3, 1)
    F = (1, 0, 3, 2, 4, 5, 6, 7)
    h = tuple(i ^ 1 for i in range(8))
    D = mul(F, inv(B), F, A)
    seed = normalized(A, h, F, D)
    check(*seed, rng, stats)
    for k, flip in product(range(1, 11), (False, True)):
        out = [[], [], []]
        for _ in range(k):
            x, y, f = rng.choice(passes) if rng.randrange(2) else seed
            if flip:
                f = mul(y, f)
            n = len(out[0])
            for target, perm in zip(out, (x, y, f)):
                target.extend(n + i for i in perm)
        check(*(tuple(z) for z in out), rng, stats)
    print("Positive cycle forms", stats)
    assert 0 < stats["positive_g"] <= stats["binary"] < stats["forms"]
    assert stats["forest_joins"] and stats["proper_nested"]
    assert stats["split_map"] and stats["positive_page_rank"]


if __name__ == "__main__":
    main()
