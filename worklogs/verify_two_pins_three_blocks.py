"""Signed substitutions for two pins and the integral cycle-space test."""

from collections import Counter
from random import Random

from verify_five_directed_returns import parts
from verify_three_layer_character_defects import dimensions, partner, rank
from verify_uniform_eight_cycle import (
    cycles,
    cyclic,
    eliminate,
    inv,
    inverse,
    mul,
    perm,
    transitive,
)


def relators(words):
    """A cyclic word and its inverse give the same equation."""
    return {tuple(min(cyclic(w), cyclic(inverse(w)))) for w in words if cyclic(w)}


def determinant(a):
    """Exact Bareiss elimination."""
    sign, den = 1, 1
    while a:
        j = next((j for j, row in enumerate(a) if row[0]), None)
        if j is None:
            return 0
        if j:
            a[0], a[j] = a[j], a[0]
            sign *= -1
        pivot = a[0][0]
        numerators = [
            [x * pivot - row[0] * y for x, y in zip(row[1:], a[0][1:])] for row in a[1:]
        ]
        assert all(x % den == 0 for row in numerators for x in row)
        a = [[x // den for x in row] for row in numerators]
        den = pivot
    return sign * den


def action(p, E, F):
    d = len(p)
    one = perm(d)
    H = mul(p, F)
    a = tuple(range(d, 2 * d)) + one + tuple(2 * d + i for i in H)
    A = tuple(d + i for i in p) + p + tuple(range(2 * d, 3 * d))
    b = one + tuple(range(2 * d, 3 * d)) + tuple(range(d, 2 * d))
    B = mul(p, E) + tuple(2 * d + i for i in p) + tuple(d + i for i in p)
    assert mul(a, A) == mul(A, a) and mul(b, B) == mul(B, b)
    assert plane(mul(b, B, a, inv(b)), mul(b, A))
    return a, A, b, B


def native(p, E, F, r, D, Y, z, *, selected=None, all_loops=False):
    """Substitute the inverse formulas directly in both commuting pairs."""
    a, A, b, B = action(p, E, F)
    ia, ib = inv(a), inv(b)
    d = len(p)
    u = [Y[i] + inverse(D[i]) for i in p]
    w = [t + inverse(v) for t, v in zip(z, D)]
    g = u + [inverse(t) for t in u] + w
    if selected is None:
        mu = [inverse(t) for t in z]
    else:
        mu = [D[p[i]] + D[i] + inverse(Y[i]) for i in range(d)]
    h = [Y[i] for i in p] + mu + z
    rows = []
    for i in range(3 * d):
        rows.append(h[i] + g[A[i]] + inverse(g[i] + h[ia[i]]))
        rows.append(g[i] + h[B[i]] + inverse(h[i] + g[ib[i]]))
    # Letters 1,2,3,4 are a,A,b,B. Inverse steps look up the source.
    data = a, A, b, B
    back = ia, inv(A), ib, inv(B)
    arrows = [
        (inverse(g[a[A[i]]]), h[A[i]], inverse(h[i]), g[ib[i]]) for i in range(3 * d)
    ]

    def loop(i, word):
        j = i
        row = []
        for s in word:
            k = abs(s) - 1
            if s > 0:
                row.extend(arrows[j][k])
                j = data[k][j]
            else:
                j = back[k][j]
                row.extend(inverse(arrows[j][k]))
        assert j == i
        rows.append(row)
        return len(word)

    if all_loops:
        for j in (0, 2):
            for orbit in parts(*data[j : j + 2]):
                root = orbit[0]
                for k in (j, j + 1):
                    length = next(len(q) for q in parts(data[k]) if root in q)
                    loop(root, [k + 1] * length)
                if len(orbit) == 2 and data[j][root] == data[j + 1][root]:
                    loop(root, [j + 1, -(j + 2)])
        return relators(rows)
    cost = 0
    pins = {r} if selected is None else {o[0] for o in parts(mul(E, p), mul(p, F))}
    for o in parts(a, A):
        if o[0] < 2 * d:
            cost += loop(o[0], [1, 1])
        elif selected is None and 2 * d + r in o:
            cost += loop(2 * d + r, [2])
        else:
            cost += loop(o[0], [-2, -1] * len(o))
    for o in parts(b, B):
        if o[0] >= d:
            i = o[0] - d
            if selected is None or (i in selected and p[i] != i):
                cost += loop(o[0], [3, 3])
            elif i in selected:
                cost += loop(o[0], [4, -3])
            else:
                cost += loop(o[0], [4, 4])
        elif anchors := set(o) & {p[x] for x in pins}:
            cost += loop(anchors.pop(), [3])
        else:
            cost += loop(o[0], [3, 4] * len(o))
    assert cost <= 8 * d
    return relators(rows), cost


def intermediate(p, C, H, r):
    d = len(p)
    D, Y, z = [[[j * d + i + 1] for i in range(d)] for j in range(3)]
    rows = [Y[r], z[r]]
    ih = inv(H)
    for i in range(d):
        rows.append(inverse(z[i]) + Y[i] + inverse(D[p[i]] + D[i]))
        for v, step in ((Y, C), (z, ih)):
            rows.append(v[step[i]] + D[i] + inverse(v[i]) + inverse(D[i]))
    for step in (C, ih):
        for orbit in parts(step):
            if r not in orbit:
                rows.append([x for i in orbit for x in inverse(D[i])])
    expected = 4 * cycles(p) + 4 * d + 2
    for step in (C, ih):
        expected -= 2 * next(len(o) for o in parts(step) if r in o)
    return D, Y, z, relators(rows), expected


def reduced(p, C, H, r):
    T = mul(C, H)
    E = mul(C, p)
    d = len(p)
    n = 0

    def letters(step):
        nonlocal n
        result = [None] * d
        for orbit in parts(step):
            if r not in orbit:
                n += 1
            for i in orbit:
                result[i] = [] if r in orbit else [n]
        return result

    v, y, t = map(letters, (T, C, H))
    assert n == d - 1
    D = [v[C[i]] + inverse(v[i]) for i in range(d)]
    D[r] = inverse(D[p[r]])
    Y = [v[i] + y[i] + inverse(v[i]) for i in range(d)]
    z = [v[i] + t[i] + inverse(v[i]) for i in range(d)]
    rows = []
    for i in range(d):
        if i == r:
            continue
        x = inverse(t[i]) + y[i]
        if i != p[r]:
            x += inverse(inverse(v[i]) + v[E[i]] + inverse(v[p[i]]) + v[E[p[i]]])
        rows.append(x)
    return D, Y, z, rows, v


def coefficients(word, n):
    c = Counter(word)
    return [c[i] - c[-i] for i in range(1, n + 1)]


def plane(c, h):
    return transitive(c, h) and cycles(c) + cycles(h) + cycles(mul(c, h)) == len(c) + 2


def check(p, E, F, r, *, path_test=False):
    d = len(p)
    C, H = mul(E, p), mul(p, F)
    assert p[r] != r and mul(p, p) == perm(d)
    assert plane(E, F) and plane(C, H)
    D, Y, z, rows, expected = intermediate(p, C, H, r)
    assert native(p, E, F, r, D, Y, z) == (rows, expected)
    D, Y, z, rows, v = reduced(p, C, H, r)
    assert native(p, E, F, r, D, Y, z) == (relators(rows), expected)
    assert expected <= 8 * d
    det = abs(determinant([coefficients(row, d - 1) for row in rows]))
    n = cycles(mul(C, H)) - 1
    gram = [[0] * n for _ in range(n)]
    nonzero = []
    for orbit in parts(p):
        s = coefficients([x for i in orbit for x in inverse(v[i]) + v[C[i]]], n)
        if not any(s):
            continue
        if path_test:
            assert len(orbit) == 2
            assert any(v[C[i]] == v[p[i]] for i in orbit)
        if r in orbit:
            continue
        nonzero.append((len(orbit), s))
        for i in range(n):
            for j in range(n):
                gram[i][j] += (2 // len(orbit)) * s[i] * s[j]
    assert det == determinant(gram)
    assert (det == 1) == (
        len(nonzero) == n
        and all(k == 2 for k, s in nonzero)
        and abs(determinant([s for k, s in nonzero])) == 1
    )
    if path_test:
        assert det == 1
        eliminate(rows, d - 1)
    return det


def genus(c, h):
    g = len(c) + 2 * len(parts(c, h)) - cycles(c) - cycles(h) - cycles(mul(c, h))
    assert g >= 0 and g % 2 == 0
    return g // 2


def arbitrary(p, E, F):
    d = len(p)
    C, H = mul(E, p), mul(p, F)
    m = d - cycles(p)
    orbits = parts(p)
    D = [[] for _ in p]
    j = 0
    for o in orbits:
        if len(o) == 2:
            j += 1
            D[o[0]], D[o[1]] = [-j], [j]
    assert m == j
    words = [[-x for i in o for x in D[i]] for step in (C, inv(H)) for o in parts(step)]
    blank = [[] for _ in p]
    assert native(p, E, F, None, D, blank, blank, all_loops=True) == relators(words)
    # Direct four-table rows after gauging 1,E,T. The C arrows read the inverse of D_i.
    table = []
    for q in (perm(d), E, mul(E, F)):
        for o in parts(mul(inv(q), C)):
            table.append([-x for i in o for x in D[i]])
    assert relators(table) == relators(words)
    u, direct, _ = dimensions(*action(p, E, F), p)
    assert u == direct == m - rank(words)
    q, h, k = (len(parts(*g)) for g in ((C, p), (H, p), (C, H)))
    defects = genus(C, p), genus(H, p), genus(C, H)
    assert u >= sum(defects) == m + q + h + k - 1 - cycles(C) - cycles(H)
    return defects, k


def chosen(p, E, F, selected):
    """Use a pure B, pure b or B b^-1 choice on each swapped orbit."""
    d = len(p)
    C, H, T = mul(E, p), mul(p, F), mul(E, F)
    assert not genus(C, H) and all(p[i] in selected for i in selected)
    pins = {o[0] for o in parts(C, H)}
    # Eliminate z by (3) with the orbit-specific right hand side.
    D = [[i + 1] for i in range(d)]
    Y = [[i + d + 1] for i in range(d)]
    z = []
    for i in range(d):
        w = [] if i not in selected else (D[i] if p[i] == i else D[p[i]] + D[i])
        z.append(Y[i] + inverse(w))
    rows = [Y[i] for i in pins]
    for step, labels in ((C, Y), (inv(H), z)):
        for i in range(d):
            rows.append(labels[step[i]] + D[i] + inverse(labels[i]) + inverse(D[i]))
        for o in parts(step):
            if labels is z or pins.isdisjoint(o):
                rows.append([x for i in o for x in inverse(D[i])])
    actual, cost = native(p, E, F, None, D, Y, z, selected=selected)
    assert actual == relators(rows)
    assert cost <= 8 * d
    # Compare integer determinants before and after integrating.
    n = cycles(T) - len(pins)
    v = [[] for _ in range(d)]
    k = 0
    for o in parts(T):
        if pins.isdisjoint(o):
            k += 1
            for i in o:
                v[i] = [k]
    assert k == n and len(rows) == 2 * d + cycles(C) + cycles(H)
    # The transport identities telescope when cycle products are one.
    # Drop one transport from each cycle to obtain a square system.
    reduced = [Y[i] for i in pins]
    for step, labels in ((C, Y), (inv(H), z)):
        for o in parts(step):
            for i in o[1:]:
                reduced.append(
                    labels[step[i]] + D[i] + inverse(labels[i]) + inverse(D[i])
                )
            if labels is z or pins.isdisjoint(o):
                reduced.append([x for i in o for x in inverse(D[i])])
    assert len(reduced) == 2 * d
    gram = [[0] * n for _ in range(n)]
    for o in parts(p):
        if o[0] in selected:
            s = coefficients([x for i in o for x in inverse(v[i]) + v[C[i]]], n)
            for i in range(n):
                for j in range(n):
                    gram[i][j] += s[i] * s[j]
    assert abs(determinant([coefficients(w, 2 * d) for w in reduced])) == determinant(
        gram
    )


def general_checks():
    rng = Random(36771)
    tests = 0
    seen = set()
    for d in range(1, 15):
        for _ in range(10):
            E = tuple(rng.sample(range(d), d))
            F = partner(E, rng)
            order = rng.sample(range(d), d)
            p = perm(
                d,
                *(
                    tuple(order[i : i + 2])
                    for i in range(0, d - 1, 2)
                    if rng.randrange(4)
                ),
            )
            defects, k = arbitrary(p, E, F)
            seen.add((*(g > 0 for g in defects), k > 1))
            if not defects[2]:
                selected = {i for o in parts(p) if rng.randrange(2) for i in o}
                chosen(p, E, F, selected)
                tests += 1
    assert all({v[i] for v in seen} == {False, True} for i in range(4))
    return tests


def stars():
    for k in range(2, 20):
        d = 2 * k
        C = perm(d, tuple(range(d)))
        T = perm(d, (0, *range(1, d, 2)))
        H = mul(inv(C), T)
        p = perm(d, *((i, i + 1) for i in range(0, d, 2)))
        E, F = mul(C, p), mul(p, H)
        assert cycles(E) == k + 1 and cycles(F) == 1
        for r in {0, k, d - 1}:
            check(p, E, F, r, path_test=True)
            check(p, inv(F), inv(E), r, path_test=True)


def random_checks():
    rng = Random(201412)
    tested = 0
    results = set()
    for d in range(3, 16):
        for _ in range(15):
            E = tuple(rng.sample(range(d), d))
            F = partner(E, rng)
            p = perm(d)
            # Exchange disjoint pairs while retaining both plane equalities.
            available = list(range(d))
            rng.shuffle(available)
            while len(available) >= 2:
                a = available.pop()
                for b in available:
                    q = mul(p, perm(d, (a, b)))
                    if plane(mul(E, q), mul(q, F)):
                        p = q
                        available.remove(b)
                        break
            if p != perm(d):
                r = next(i for i, j in enumerate(p) if i != j)
                det = check(p, E, F, r)
                results.add(min(det, 2))
                tested += 1
    assert results == {0, 1, 2}
    return tested


if __name__ == "__main__":
    stars()
    print("Both star families passed at three marks for each size 2 through 19.")
    print(
        f"{random_checks()} random chart pairs passed the free-word and determinant checks."
    )

    print(f"140 all-loop cases and {general_checks()} slope selections passed.")
