"""Recover the coset action and check the single-matching test."""

from random import Random

from verify_all_commuting_registers import invariants
from verify_binary_hubs import action, data, names, recover
from verify_cross_cycle_label_exchanges import reduced_group
from verify_free_positive_returns import data as free_data
from verify_one_conjugator_words import positive
from verify_register_first_return import hom
from verify_residue_complements import cycles, length, mul


def paths(p, flip, d, Q):
    n = len(p)
    a, b = names(n, flip)
    t = {j: b[p[i]] for i, j in enumerate(d)}
    S = []
    owner = {}
    for j, i in enumerate(a):
        while True:
            owner[i] = j
            if i not in t:
                S.append(i)
                break
            i = t[i]
    h = n
    for i in b:
        if i not in owner:
            while i not in owner:
                owner[i] = h
                i = t[i]
            h += 1
    r = tuple(S.index(Q[i]) for i in S)
    return S, r, h - n, owner, t


def projection(p, r, d, owner, q):
    n = len(p)
    signs = {}
    w = 0
    f = list(range(n))
    for i in range(n):
        if i in signs:
            continue
        w += 1
        j = i
        while j not in signs:
            signs[j] = w
            signs[p[j]] = -w
            f[j] = p[r[j]]
            j = f[j]

    def cid(i):
        x = owner[i]
        return signs[x] if x < n else x - n + w + 1

    rows = [[cid(2 * i), cid(2 * i + 1), -cid(d[i])] for i in range(n) if i < p[i]] + [
        [cid(j) for j in d]
    ]
    assert mul(f, r) == mul(p, f)
    assert length(f) == n // 2 - w
    assert length(mul(p, r)) == 2 * length(f)
    return tuple(f), w + q, rows


def check(p, flip, d, Q, actual=None, want_pass=False):
    S, r, q, owner, t = paths(p, flip, d, Q)
    f, k, rows = projection(p, r, d, owner, q)
    n = len(p)
    shortest = length(f)
    if actual is not None:
        f = tuple(names(n, flip)[0].index(actual[i]) for i in S)
    assert mul(f, r) == mul(p, f)
    assert length(f) >= shortest
    a, _ = names(n, flip)
    t.update({j: a[f[i]] for i, j in enumerate(S)})
    t = tuple(t[i] for i in range(2 * n))
    assert actual is None or actual == t
    cid = {i: j for j, c in enumerate(cycles(t), 1) for i in c}
    raw = [[cid[2 * i], cid[2 * i + 1], -cid[d[i]]] for i in range(n)] + [
        [cid[i] for i in d]
    ]
    g = len(cycles(t))
    if length(f) > shortest:
        if g == n + 1:
            rank, torsion = invariants(g, raw)
            assert rank or any(i % 2 == 0 for i in torsion)
            return "longer"
        return None
    assert (g == n + 1) == (k == n // 2 + 1)
    assert invariants(g, raw) == invariants(k, rows)
    if n <= 6:
        assert hom(g, raw, {}) == hom(k, rows, {})
    if g != n + 1:
        assert not want_pass
        return None
    h, s = data(p, flip, t)
    j = action(h, s)
    assert recover(s, j) == (p, tuple(flip), t)
    dim, words = positive(j, j, s)
    assert invariants(dim, words) == invariants(k, rows)
    if want_pass:
        assert not reduced_group(k, rows)[0]
        assert free_data(s, j)[0]
    return "shortest"


def main():
    rng = Random(7039)
    seen = set()
    for n in (2, 4, 6, 8, 10):
        for _ in range(300):
            x = rng.sample(range(n), n)
            p = tuple(x[x.index(i) ^ 1] for i in range(n))
            flip = [0] * n
            for i in x:
                flip[i] = flip[p[i]] = rng.randrange(2)
            a, b = names(n, flip)
            t = [b[i] for i in p]
            for i, j in cycles(p):
                k = rng.randrange(len(t) + 1)
                t[k:k] = [a[i], a[j]]
            k = rng.randrange(len(t))
            t = tuple(t[k:] + t[:k])
            d = [t.index(b[i]) for i in p]
            Q = {t.index(a[i]): t.index(a[p[i]]) for i in range(n)}
            seen.add(check(p, flip, d, Q, t))
            check(p, flip, d, Q)
    assert {"shortest", "longer"} <= seen
    for p, flip, d, e in [
        ((3, 2, 1, 0), (1, 0, 0, 1), [1, 2, 3, 6], [7, 0, 4, 5]),
        (
            (6, 4, 5, 7, 1, 2, 0, 3),
            (1, 1, 0, 1, 1, 0, 1, 1),
            [5, 8, 9, 10, 11, 12, 13, 14],
            [15, 4, 2, 3, 0, 1, 6, 7],
        ),
        (
            (5, 6, 7, 8, 9, 0, 1, 2, 3, 4),
            (0, 1, 0, 1, 0) * 2,
            [11, 12, 15, 16, 19, 2, 3, 4, 7, 8],
            [5, 6, 9, 10, 13, 14, 0, 1, 17, 18],
        ),
    ]:
        Q = {i: e[j ^ 1] for j, i in enumerate(e)}
        check(p, flip, d, Q, want_pass=True)
    print("Verified matching reduction, shortest completions and coset recovery.")


if __name__ == "__main__":
    main()
