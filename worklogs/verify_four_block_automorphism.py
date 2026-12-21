"""Verify the inverse on noncommuting free letters in both orders."""

from itertools import permutations

from verify_paired_orbits import free, reverse
from verify_residue_complements import clock, cycles, inv, mul, prefix
from verify_three_forests import det


def solve_word_tree(tree_words, start):
    # A term is a pair (variable, constant word), with None for a constant.
    terms = [list(r) for r in tree_words]
    result = dict(start)
    while terms:
        more = []
        for row in terms:
            unknown = [
                j
                for j, (name, _) in enumerate(row)
                if name is not None and name not in result
            ]
            if len(unknown) > 1:
                more.append(row)
                continue
            assert len(unknown) == 1
            j = unknown[0]
            var = row[j][0]
            assert not row[j][1]
            result[var] = reverse(
                free(
                    *(
                        result[k] if k is not None else w
                        for k, w in row[j + 1 :] + row[:j]
                    )
                )
            )
        assert len(more) < len(terms)
        terms = more
    return result


def parameterize(h, k):
    hi = inv(h)
    vertices = list(cycles(h)) + [tuple(hi[j] for j in reversed(c)) for c in cycles(k)]
    root = len(cycles(h))
    order = [root]
    used = set()
    for v in order:
        for j in vertices[v]:
            (w,) = [i for i, r in enumerate(vertices) if j in r and i != v]
            if w not in order:
                order.append(w)
                used.add(j)
    assert len(order) == len(vertices)
    free_slots = [j for j in range(len(h)) if j not in used]
    initial = {j: (i + 1,) for i, j in enumerate(free_slots)}
    return solve_word_tree(
        [[(j, ()) for j in vertices[v]] for v in order[1:]], initial
    ), free_slots


def integrate(n, eqs):
    # eqs relates left and right values by left multiplication.
    edges = [[] for _ in range(n)]
    for i, j, w in eqs:
        edges[i].append((j, w))
        edges[j].append((i, reverse(w)))
    out = {}
    for i in range(n):
        if i not in out:
            out[i] = ()
            queue = [i]
            for j in queue:
                for k, w in edges[j]:
                    x = free(w, out[j])
                    if k not in out:
                        out[k] = x
                        queue.append(k)
                    assert out[k] == x
    return out


def verify(a, p, d):
    n = len(a)
    t = clock(n)
    ai = inv(a)
    h = mul(ai, d, a)
    e = mul(ai, inv(p), d, a)
    k = mul(ai, e, a)
    f = mul(h, inv(e))
    l = mul(inv(d), t)
    assert mul(l, k, f) == mul(a, t, ai)
    assert sum(len(cycles(s)) for s in [l, k, f]) == 2 * n + 1
    di, hi, fi = map(inv, (d, h, f))
    sites = range(n)
    base, slots = parameterize(h, k)

    def verify_z(z):
        assert all(not free(*(z[j] for j in row)) for row in cycles(h))
        assert all(
            not free(*(z[hi[j]] for j in reversed(row)))
            for row in cycles(k)
            if 0 not in row
        )

    def forward(z):
        verify_z(z)
        u = integrate(n, [(h[i], i, z[i]) for i in sites])
        x = {0: ()}
        i = 0
        while k[h[i]]:
            j = h[i]
            x[k[j]] = free(x[i], u[a[j]], reverse(u[a[k[j]]]))
            i = k[j]
        return {i: free(x[i], reverse(x[h[i]])) for i in sites}

    def backward(z):
        verify_z(z)
        zz = [z[hi[ai[i]]] for i in sites]
        x = integrate(n, [(i, di[i], zz[i]) for i in sites])
        y = integrate(n, [(i, e[i], zz[i]) for i in sites if e[i]])
        p0 = [free(reverse(x[i]), y[i]) for i in sites]
        words = [[(j, ()) for j in row] for row in cycles(l)]
        words.extend([[(j + n, ()) for j in row] for row in cycles(f)])
        for row in cycles(k):
            if 0 not in row:
                terms = []
                for j in reversed(row):
                    terms.extend(
                        [
                            (k[j], ()),
                            (None, p0[hi[j]]),
                            (j + n, ()),
                            (None, reverse(p0[j])),
                        ]
                    )
                words.append(terms)
        coef = solve_word_tree(words, {})
        b = integrate(
            n, [(d[i], i, ()) for i in sites] + [(l[i], i, coef[i]) for i in sites]
        )
        v = integrate(
            n, [(e[i], i, ()) for i in sites] + [(i, fi[i], coef[i + n]) for i in sites]
        )
        u = [free(reverse(b[i]), p0[i], v[i]) for i in sites]
        return {i: free(u[i], reverse(u[h[i]])) for i in sites}

    im = forward(base)
    assert backward(im) == base
    assert forward(backward(base)) == base
    matrix = [
        [im[i].count(j) - im[i].count(-j) for j in range(1, len(slots) + 1)]
        for i in slots
    ]
    assert abs(det(matrix)) == 1
    return len(slots)


def main():
    ranks = set()
    for n in range(1, 7):
        t = clock(n)
        prefs = [u for u in permutations(range(n)) if prefix(u, t)]
        for tail in permutations(range(1, n)):
            a = (0,) + tail
            for d in prefs:
                c = mul(d, a)
                p = mul(c, c, t, inv(mul(a, a)))
                if prefix(p, d):
                    ranks.add(verify(a, p, d))
    for a in [
        (0, 1, 6, 2, 4, 5, 3),
        (0, 2, 4, 5, 6, 3, 7, 1),
        (0, 3, 5, 7, 6, 2, 8, 4, 1),
    ]:
        t = clock(len(a))
        c = mul(t, a)
        p = mul(c, c, c, inv(mul(a, a, a)))
        assert prefix(p, t)
        ranks.add(verify(a, p, t))
    assert {0, 2, 4, 6} <= ranks
    print(
        "Verified both universal free-word compositions and unimodular abelianizations."
    )


if __name__ == "__main__":
    main()
