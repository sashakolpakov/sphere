"""Check the two-role return words, both positive lists and tree deletion."""

from random import Random

from verify_cross_cycle_label_exchanges import reduced_group, s3_homs
from verify_modular_bundle_recovery import parts
from verify_modular_edge_phases import rank
from verify_modular_extra_orbits import R, triple
from verify_residue_complements import clock, cycles, inv, mul, prefix
from verify_two_free_fibre_rotations import direct_defect


def reverse(w):
    return tuple(-x for x in reversed(w))


def reduce_word(w):
    out = []
    for i in w:
        if out and i == -out[-1]:
            out.pop()
        else:
            out.append(i)
    return tuple(out)


def subst(w, images):
    return reduce_word(
        j for i in w for j in (images[i - 1] if i > 0 else reverse(images[-i - 1]))
    )


def cyclic(w):
    w = reduce_word(w)
    while w and w[0] == -w[-1]:
        w = w[1:-1]
    return min(v[i:] + v[:i] for v in (w, reverse(w)) for i in range(len(w)))


def transports():
    # h,A,B in that order. Invert each actual step in traversal order.
    output = []
    for s in range(6):
        j = s
        w = []
        for d in reversed(triple(R)):
            if abs(d) == 1:
                j = (j + 3) % 6
            elif abs(d) == 2:
                if j == 2:
                    w.append(-1)
                if j == 3:
                    w.append(1)
                j = (4, 5, 3, 2, 0, 1)[j]
            elif j < 2:
                w.append((2 + j) * (1 if d > 0 else -1))
        assert s == j
        output.append(reduce_word(w))
    assert output == [(-2, -1), (-3, -1, -2), (-1, -3), (1, 3, 2), (2, 1, 3), (2, 3, 1)]
    # h=v w^-1 u, A=u^-1 w v^-1 u, B=u^-1 w
    hab = [(2, -3, 1), (-1, 3, -2, 1), (-1, 3)]
    uvw = [(1, 2), (1, 3), (1, 2, 3)]
    # u=y q^-1 p, v=y, w=y q^-1
    coords = [(3, -2, 1), (3,), (3, -2)]
    pqy = [(-3, 1), (-3, 2), (2,)]
    for i in range(3):
        assert subst(uvw[i], hab) == subst(pqy[i], coords) == (i + 1,)
        assert subst(hab[i], uvw) == subst(coords[i], pqy) == (i + 1,)
    words = [subst(z, coords) for z in hab]
    expected = [(1,), (2,), (3,), (3, -2), (3, -2, 1), (3, -1, -2, 1)]
    assert {cyclic(subst(w, words)) for w in [*output, (2,), (3,)]} == set(
        map(cyclic, expected)
    )
    return words


def expand(p, q, y):
    n = len(p)
    actions = [p, q, y]
    actions += [inv(y), inv(q), inv(p)]

    def eval_word(word):
        val = tuple(range(n))
        for i in word:
            val = mul(val, actions[i - 1] if i > 0 else actions[i])
        return val

    h, a, b = map(eval_word, transports())
    bare = tuple(range(n))

    def bank(perm, entries):
        return tuple(
            n * j + k for i, j in enumerate(perm) for k in entries.get(i, bare)
        )

    return [
        bank((3, 4, 5, 0, 1, 2), {}),
        bank((4, 5, 3, 2, 0, 1), {2: h, 3: inv(h)}),
        bank(range(6), {0: inv(a), 1: inv(b)}),
    ]


def system(p, q):
    n = len(p)
    y = clock(n)
    r = mul(inv(p), q, p)
    assert prefix(r, y) and prefix(q, y)
    t = mul(y, inv(q), p)
    rp = mul(r, p, inv(r))
    assert mul(t, inv(rp)) == mul(y, inv(r))
    left = parts(range(n), p, t)
    right = parts(range(n), rp, t)
    owner = {i: j for j, row in enumerate(cycles(r), 1) for i in row}
    equations = []
    for s in (p, t):
        for row in cycles(s):
            i = row[0]
            j = r[i] if s is p else i
            u, v = left[i], n + right[j]
            equations.append((u, v, tuple(owner[k] for k in row)))
    b = len(set(left.values()))
    d = len(set(right.values()))
    a = len(cycles(q))
    assert len(equations) <= a - 1 + 2 * min(b, d)
    return a, b, d, equations


def unused(b, d, eq, rng):
    order = list(eq)
    rng.shuffle(order)
    tail = []
    rep = {}

    def root(i):
        while i in rep:
            i = rep[i]
        return i

    for i, j, w in order:
        i, j = root(i), root(j)
        if i == j:
            tail.append(w)
        else:
            rep[i] = j
    assert len(rep) == b + d - 1
    return tail


def sample(n, rng):
    # Build two ordered noncrossing partitions of a common type.
    rows = [[]]
    for i in range(n):
        if rows[-1] and rng.randrange(2):
            rows.append([])
        rows[-1].append(i)

    def embed():
        line = []
        for row in rng.sample(rows, len(rows)):
            k = rng.randrange(len(row))
            j = rng.randrange(len(line) + 1)
            line[j:j] = row[k:] + row[:k]
        return inv(line)

    a, b = embed(), embed()
    s = {i: j for row in rows for i, j in zip(row, row[1:] + row[:1])}
    return mul(a, inv(b)), mul(a, tuple(s[i] for i in range(n)), inv(a))


def shorten(p, q):
    """Remove letters that occur once per list, before choosing their matching."""
    n = len(p)
    t = mul(clock(n), inv(q), p)
    r = mul(inv(p), q, p)
    free = [i for i in range(n) if i == r[i]]
    remaining = [row for row in cycles(r) if len(row) > 1]
    letters = {i: j for j, row in enumerate(remaining, 1) for i in row}
    words = []
    edges = {}
    step = {}

    def walk(at, g):
        route = []
        while at in letters:
            route.append(letters[at])
            at = g[at]
        return at, tuple(route)

    for g in (p, t):
        for row in cycles(g):
            if all(i in letters for i in row):
                words.append(tuple(letters[i] for i in row))
    for i in free:
        u, left = walk(p[i], p)
        v, right = walk(t[i], t)
        step[u] = v
        edges[u] = reverse(left) + right
    delta = tuple(free.index(step[i]) for i in free)
    for row in cycles(delta):
        words.append(tuple(k for j in row for k in edges[free[j]]))
    return delta, len(remaining), words


def check_free(p, q):
    from itertools import permutations
    from math import comb, prod

    delta, m, tail = shorten(p, q)
    sites = [i for i in range(len(p)) if q[p[i]] == p[i]]
    if not 1 <= len(sites) <= 5:
        return
    expected = prod(comb(2 * len(r), len(r)) // (1 + len(r)) for r in cycles(delta))
    total = 0
    for sigma in permutations(sites):
        f = list(p)
        for i, j in zip(sites, sigma, strict=True):
            f[i] = p[j]
        f = tuple(f)
        assert (delta, m, tail) == shorten(f, q)
        g, _, _, eq = system(f, q)
        rows = [w for _, _, w in eq]
        t = mul(clock(len(p)), inv(q), f)

        def first(g):
            order = []
            for i in sites:
                j = g[i]
                while j not in sites:
                    j = g[j]
                order.append(sites.index(j))
            return tuple(order)

        a, b = first(f), first(t)
        assert delta == mul(b, inv(a))
        if not prefix(inv(a), delta):
            assert rank(rows) < g
            continue
        total += 1
        assert m - rank(tail) == g - rank(rows)
        x, y = reduced_group(m, tail), reduced_group(g, rows)
        if max(len(x[0]), len(y[0])) <= 4:
            assert s3_homs(*x) == s3_homs(*y)
    assert total == expected


def main():
    rng = Random(720997)
    transports()
    kinds = set()
    for n in range(1, 19):
        for j in range(35):
            p, q = sample(n, rng)
            a, b, d, eq = system(p, q)
            if n <= 11 and j < 10:
                check_free(p, q)
            words = [w for _, _, w in eq]
            null = a - rank(words)
            if n <= 6 and j < 6:
                assert null == direct_defect(expand(p, q, clock(n)))
            if not null:
                assert b == d and len(words) == a + 2 * b - 1
            for _ in range(2):
                tail = unused(b, d, eq, rng)
                if b != d or len(tail) != a:
                    continue
                kinds.add((b > 1, null > 0))
                assert a - rank(tail) == null
                if n <= 8:
                    x, y = reduced_group(a, tail), reduced_group(a, words)
                    if max(len(x[0]), len(y[0])) <= 4:
                        assert s3_homs(*x) == s3_homs(*y)
    assert len(kinds) == 4
    print(
        "Verified six role returns, inverse substitutions, binary defects and tree deletions."
    )


if __name__ == "__main__":
    main()
