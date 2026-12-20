"""Check both quotients of the four positive lists, including primitive slopes."""

from itertools import combinations
from random import Random

from verify_five_directed_returns import parts
from verify_independent_lattice_words import tour
from verify_positive_mother_lattice import turns
from verify_three_layer_character_defects import rank
from verify_uniform_eight_cycle import (
    cycles,
    eliminate,
    inv,
    inverse,
    mul,
    perm,
    transitive,
)


def advance(n):
    return perm(n, tuple(range(n)))


def lifted(a, b):
    return tuple(a) + tuple(len(a) + i for i in b)


def graph_check(orders, selected, witness):
    """Check complete rank, edge deletions and the four matching rotation."""
    m = len(orders[0])
    orbit_index = {}
    for r in range(4):
        for row in parts(orders[r], orders[(r + 1) % 4]):
            for i in row:
                orbit_index[r, i] = r, min(row)
    edges = []
    entries = []
    for r, q in enumerate(orders):
        for row in parts(q):
            entries.append((r, row))
            edges.append((orbit_index[(r - 1) % 4, row[0]], orbit_index[r, row[0]]))

    def components(keep):
        labels = {v: v for v in orbit_index.values()}
        for i in keep:
            a, b = (labels[j] for j in edges[i])
            labels = {k: (a if v == b else v) for k, v in labels.items()}
        return len(set(labels.values()))

    count = len(entries)
    vertices = len(set(orbit_index.values()))
    assert components(range(count)) == 1
    direct = [[1 + i for i in row] for _, row in entries]
    assert rank(direct) <= count + 1 - vertices <= m

    # Two shore rotations, and turn reversal on actual matching edges.
    rotate = [0] * (8 * m)
    flip = [0] * (8 * m)
    for r, q in enumerate(orders):
        for i in range(m):
            l = 4 * i + r
            h = 4 * (m + q[i]) + r
            rotate[l] = 4 * i + (r + 1) % 4
            rotate[h] = 4 * (m + q[i]) + (r - 1) % 4
            flip[l] = h
            flip[h] = l
    assert transitive(rotate, flip)
    assert cycles(mul(rotate, flip)) == 2 * m + 2
    if not witness:
        return
    assert rank(direct) == m
    assert components(i for i, e in enumerate(entries) if e not in selected) == 1
    for chosen in combinations(range(count), m):
        left = [direct[i] for i in chosen]
        right = [
            [j + 1 for j, row in enumerate(left) if i + 1 in row] for i in range(m)
        ]
        tree = components(set(range(count)) - set(chosen)) == 1
        assert (rank(left) == m) == (rank(right) == m) == tree
        if tree:
            eliminate(left, m)
            eliminate(right, m)


def literal(k, l, alpha, beta, slopes, standard):
    """Eliminate the l labels and trace the primitive return directly."""
    n = len(k)
    labels = [[beta[i] + 1, alpha[i] + 1] for i in range(n)]
    words = [
        [i + 1] + labels[k[i]] + [-1 - l[i]] + inverse(labels[i]) for i in range(n)
    ]
    back = inv(k)
    for orbit in parts(l):
        start = orbit[0]
        a, b = slopes[start]
        assert b >= 0 and all(slopes[j] == (a, b) for j in orbit)
        assert tour(k, l, start, a, b) is not None
        i, word = start, []
        for _ in range(abs(a)):
            if a < 0:
                i = back[i]
                word.append(-1 - i)
            else:
                word.append(1 + i)
                i = k[i]
        for _ in range(b):
            word.extend(labels[i])
            i = l[i]
        assert i == start
        words.append(word)
    if standard:
        assert sum(map(len, words[n:])) <= 8 * (n // 2)
    return words


def check(pi, r, t, choose, mode=""):
    m = len(pi)
    sig = advance(m)
    assert all(cycles(x) + cycles(mul(sig, inv(x))) == m + 1 for x in [r, t])
    original = [mul(q, pi) for q in [t, sig, r, perm(m)]]
    selected = [
        (j, row) for j, q in enumerate(original) for row in parts(q) if choose(j, row)
    ]
    graph_check(original, selected, mode == "witness")
    pos = [[i + 1 for i in row] for _, row in selected]
    dual = [
        [j + 1 for j, support in enumerate(pos) if i + 1 in support] for i in range(m)
    ]

    star, last = m, m - 1
    n = m + 1
    size = 8 * n + 2
    s = advance(n)
    swap = perm(n, (star, last))
    p = mul(swap, pi + (star,))
    ea = mul(swap, mul(inv(r), sig) + (star,), swap)
    eb = mul(sig, inv(t)) + (star,)
    ps = [mul(inv(eb), s, p), mul(s, p), mul(s, inv(ea), p), p]
    for q, old in zip(ps[:3], original[:3], strict=True):
        assert q == old + (star,)
    order = [star] + list(range(m))
    first, second = 8 * n, 8 * n + 1

    def a(i, j):
        return 4 * i + j

    def b(i, j):
        return 4 * n + 4 * i + j

    def rotor(a, b, hubs):
        return perm(
            size,
            hubs + [a(i, j) for i in order for j in range(4)],
            *[[b(i, j) for j in reversed(range(4))] for i in order],
        )

    c, q = rotor(a, b, [first, second]), rotor(b, a, [second, first])
    assert mul(q, c) == perm(
        size, [second] + [a(i, 3) for i in order] + [b(i, 0) for i in order]
    )
    e = list(range(size))
    k = [None] * size
    for i in order:
        e[a(i, 3)] = a(ea[i], 3)
        e[b(i, 0)] = b(eb[i], 0)
        for j in range(4):
            k[b(i, j)] = a(p[i], (j + 1) % 4)
            k[a(i, j)] = b(s[i], j - 1) if j else b(i, 3)
    k[a(last, 1)] = second
    k[a(last, 2)] = first
    k[a(last, 3)] = b(star, 0)
    k[first] = b(star, 1)
    k[second] = b(star, 2)
    k, e = tuple(k), tuple(e)
    f = mul(inv(e), k)
    one = perm(size)
    beta = tuple(range(size, 2 * size)) + one
    big_b = tuple(size + j for j in inv(c)) + e
    big_k, big_l = lifted(k, one), lifted(k, f)
    alpha = mul(inv(big_b), big_k, beta)
    assert alpha == lifted(c, f)
    assert mul(big_k, alpha) == mul(lifted(q, one), big_l)
    assert transitive(lifted(q, one), big_b, beta)
    assert turns(big_k, big_l, alpha, beta) == 4 * size + 2

    w = mul(inv(p), ea, p)
    wp = mul(inv(p), s, inv(ea), p)
    assert transitive(w, wp) and cycles(w) + cycles(wp) == n + 1
    slopes = [(-1, 1)] * size + [(1, 0)] * size
    for orbit, slope in [
        ([b(star, 1), a(last, 2), first], (2, 1)),
        ([b(star, 0), a(last, 1), second, b(star, 2), a(last, 3)], (2, 3)),
    ]:
        assert [k[i] for i in orbit] == [f[i] for i in orbit] == orbit[1:] + orbit[:1]
        for i in orbit:
            slopes[i] = slope
    small = [[1 + i + (j + 1) * m for j in range(4)] for i in range(m)]
    for j, step in enumerate([f, k, f, k]):
        rowset = {frozenset(row) for color, row in selected if color == j}
        for row in parts(ps[j]):
            if row == [star]:
                continue
            orbit = []
            for i in row:
                u = b(i, j)
                orbit.extend([u, step[u]])
            assert [step[x] for x in orbit] == orbit[1:] + orbit[:1]
            count = len(row)
            coeff, turns_count = (0, 1) if frozenset(row) - {star} in rowset else (1, 0)
            if mode == "mixed":
                coeff, turns_count = [(1, 1), (-1, 1), (-1, 1), (1, 1)][j]
            if mode == "general":
                coeff, turns_count = [(-2, 3), (3, 1), (1, 2), (1, 3)][j]
            for x in orbit:
                if j % 2:
                    slope = (turns_count * count - coeff, turns_count * count + coeff)
                    slopes[x] = slope if slope[1] >= 0 else tuple(-c for c in slope)
                else:
                    slopes[x + size] = (
                        -coeff - 3 * count * turns_count,
                        2 * count * turns_count,
                    )
            old = [i for i in row if i != star]
            for i in old:
                y = 1 + i + (j + 1) * m
                small.append([y, -1 - original[j][i] - (j + 1) * m])
            name = 1 + old[0] + (j + 1) * m
            small.append(
                [name if coeff >= 0 else -name] * abs(coeff)
                + [1 + i for i in old] * turns_count
            )
    # Impose two generating directions at every lattice and compare to all rows.
    all_directions = literal(
        big_k, big_l, alpha, beta, [(-1, 1)] * size + [(1, 0)] * size, True
    )
    for orbit in parts(big_l):
        all_directions.append([j for i in orbit for j in (beta[i] + 1, alpha[i] + 1)])
    complete = [[i + 1 for i in row] for q in original for row in parts(q)]
    assert 2 * size - rank(all_directions) == m - rank(complete)

    standard = mode not in ["mixed", "general"]
    words = literal(big_k, big_l, alpha, beta, slopes, standard)
    assert 2 * size - rank(words) == 5 * m - rank(small)
    if standard:
        assert 2 * size - rank(words) == m - rank(pos) + len(pos) - rank(dual)

    if mode == "witness":
        assert all(len(row) > 1 for ps0 in original for row in parts(ps0))
        assert all(len(row) > 1 for row in dual)
        eliminate(all_directions, 2 * size)
        eliminate(words, 2 * size)
        eliminate(pos, m)
        eliminate(dual, m)
    if mode not in ["transpose", "positive", "mixed"]:
        return

    identity = perm(5)

    def evaluate(word, values):
        current = identity
        for letter in word:
            x = values[abs(letter) - 1]
            current = mul(current, x if letter > 0 else inv(x))
        return current

    h, g = [identity] * size, [identity] * size
    seed = [perm(5, (0, 1, 2)), perm(5, (2, 3)), perm(5, (1, 3, 4))]
    if mode == "positive":
        assert pi == advance(m) and selected == [(3, list(range(m)))]
        x = [seed[i % 3] for i in range(m - 1)]
        x.extend([inv(mul(*x)), identity])
        for i in order:
            for j in range(4):
                h[b(i, j)] = x[i]
        assert all(evaluate(row, x) == identity for row in pos)
    else:
        x = [identity] * n
        if mode == "transpose":
            # Noncommuting transpose solution, one common value on each color.
            z = seed + [inv(mul(*seed))]
            values = [z[j] for j, row in selected]
            assert all(evaluate(row, values) == identity for row in dual)
            assert len(selected) == sum(cycles(q) for q in original)
            assigned = [list(z) for i in order]
        else:
            # Equal list pairs with inverse D values at each site.
            assert original[0] == original[1] and original[2] == original[3]
            assigned = [[identity] * 4 for _ in order]
            for i in range(m):
                x[i] = seed[i % 3]
            for j in [0, 2]:
                for row in parts(original[j]):
                    for t0, i in enumerate(row):
                        word = mul(*(x[ii] for ii in row[t0:] + row[:t0]))
                        assigned[i][j] = inv(word) if j == 0 else word
                        assigned[i][j + 1] = inv(assigned[i][j])
            for i in range(m):
                assert mul(*assigned[i]) == identity
                for j in range(4):
                    assert assigned[original[j][i]][j] == mul(
                        inv(x[i]), assigned[i][j], x[i]
                    )
        root = assigned[last][3]
        assigned[star] = [inv(root), root, inv(root), root]
        h[second] = root
        edge = [mul(inv(x[i]), assigned[i][2], x[i]) for i in range(n)]
        cache = {(star, 2): identity}
        while len(cache) < 2 * n:
            old = len(cache)
            for i in order:
                if (i, 1) in cache:
                    cache[i, 2] = mul(inv(edge[i]), cache[i, 1])
                    cache[w[i], 1] = cache[i, 1]
                if (i, 2) in cache:
                    cache[i, 1] = mul(edge[i], cache[i, 2])
                    cache[wp[i], 2] = cache[i, 2]
            assert len(cache) > old
        for i in order:
            u = assigned[i]
            h[b(i, 2)] = mul(x[i], cache[i, 2])
            for j in [2, 1, 0]:
                h[b(i, (j - 1) % 4)] = mul(u[j], h[b(i, j)])
            assert h[b(i, 1)] == mul(x[i], cache[i, 1])
            assert mul(h[b(i, 3)], inv(h[b(i, 0)])) == u[0]
            for j in range(4):
                h[a(p[i], j)] = mul(inv(h[b(i, (j - 2) % 4)]), x[i])
        for i in range(size):
            if slopes[i + size] != (1, 0):
                g[i] = mul(h[i], inv(h[c[i]]))
        for i in order:
            for j in range(4):
                assert mul(h[b(i, (j - 1) % 4)], inv(h[b(i, j)])) == assigned[i][j]
    assert all(evaluate(word, h + g) == identity for word in words)


def choose_prefix(n, rng):
    cuts = sorted(rng.sample(range(1, n), rng.randrange(n))) + [n]
    start = 0
    order = tuple(range(n))
    blocks = []
    for stop in cuts:
        blocks.append(order[start:stop])
        start = stop
    return perm(n, *blocks)


if __name__ == "__main__":
    check(
        (1, 3, 4, 0, 2),
        (0, 3, 2, 4, 1),
        (0, 4, 3, 2, 1),
        lambda j, row: (j, min(row)) in {(0, 0), (0, 1), (1, 0), (2, 1), (3, 0)},
        "witness",
    )
    rng = Random(431786)
    for m in range(1, 9):
        pi = tuple(rng.sample(range(m), m))
        r, t = choose_prefix(m, rng), choose_prefix(m, rng)
        check(pi, r, t, lambda j, row: bool(rng.randrange(2)))
        check(pi, r, t, lambda j, row: True, "transpose")
        check(pi, r, t, lambda j, row: True, "general")
        check(pi, perm(m), advance(m), lambda j, row: True, "mixed")
        if m >= 4:
            check(advance(m), r, t, lambda j, row: j == 3, "positive")
    print("Non-singleton witness, 16 rank samples and 21 lift tests passed.")
