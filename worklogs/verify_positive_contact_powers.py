"""Check the positive product transfers, compressed windows and abelian test."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_all_commuting_registers import invariants
from verify_register_first_return import hom
from verify_signed_run_compression import Record
from verify_three_forests import det, gram
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def local(e):
    slots = {1: [], 2: [], -1: [], -2: []}
    turns = []
    k = 0

    def steps(a):
        return (1 if a >= 0 else -1,) * abs(a)

    for w in [(2,), steps(e) + (2,), (-1, 2) + steps(e + 1) + (2,)]:
        start = k
        for j in w:
            slots[j].append(k)
            slots[-j].append(k + 1)
            k += 2
        turns.extend((i, i + 1 if i < k - 1 else start) for i in range(start + 1, k, 2))
    index = {
        1: [e] + [j for i in range(e) for j in (e + 1 + i, i)] + [2 * e + 1],
        2: [0, 2, 1, 3],
    }
    if e < 0:
        q = -e
        index[1] = [q] + [j for i in range(q - 1) for j in (i, q + 1 + i)] + [q - 1]
    R = cyc(
        k, *[[slots[i][j] for j in index[abs(i)][:: 1 if i > 0 else -1]] for i in slots]
    )
    M = cyc(k, *turns)
    assert o(M, R) == 1 and sorted(map(len, orbs(mul(M, R)))) == [2] * (2 * abs(e)) + (
        [3] * 4 if e >= 0 else [4] * 2
    )


def windows(m, e):
    # A paired slot per position of a run, leaving N and the last u outside.
    rec = Record(m)
    pos = [[rec.token(i) for j in range(2 * e)] for i in range(m)]
    rec.rot = [[rec.token(i), *pos[i], rec.token(i)] for i in range(m)]
    for start in range(m):
        for side in (0, 1):
            rec.runs.append(
                [[pos[(start + j) % m][2 * j + side] for j in range(e)], []]
            )
    words = [[j[0] for j in v] for v, _ in rec.runs]
    for l in range(0, m, e):
        block = list(range(l, min(m, l + e)))
        f = pos[l]
        for j, i in enumerate(block[1:], 1):
            f = rec.substitute(list(zip(f[:-2], pos[i][2 * j :], strict=True)), 0)
        g = pos[block[-1]][: 2 * (len(block) - 1)]
        for j in range(len(block) - 2, 0, -1):
            g = rec.substitute(list(zip(pos[block[j]][: 2 * j], g[2:], strict=True)), 0)
    assert len(rec.defs) < 2 * m
    assert sum(len(v) for v, _ in rec.runs) <= 4 * m + 2 * e
    out = [[i] for i in range(m)]
    for z in rec.defs:
        a, b, c0 = (t[0] for t, _ in z)
        assert c0 == len(out)
        out.append(out[a] + out[b])
    assert [[x for j in v for x in out[j[0]]] for v, _ in rec.runs] == words


def fold(p, k, r):
    n = len(p)
    T = mul(p, inv(k))
    label = [0] * n
    for l, cycle in enumerate(orbs(mul(k, r))):
        for j in cycle:
            label[j] = l
    while True:
        old = label
        for z in orbs(k):
            for i, j in product(z, repeat=2):
                if label[i] == label[j] and label[T[i]] != label[T[j]]:
                    a, b = label[T[i]], label[T[j]]
                elif label[T[i]] == label[T[j]] and label[i] != label[j]:
                    a, b = label[i], label[j]
                else:
                    continue
                label = [a if v == b else v for v in label]
        if label == old:
            return len(set(label)) == 1


def matched(B):
    B = [row[:] for row in B]
    while B:
        i = next((u for u, row in enumerate(B) if sum(row) == 1), None)
        if i is None:
            return False
        j = B.pop(i).index(1)
        for row in B:
            row.pop(j)
    return True


def incidence(p, k, rows, stats, plane):
    n = len(p)
    mat = [[row.count(j) - row.count(-j) for j in range(1, n + 1)] for row in rows]
    B = [[len(set(U) & set(V)) for V in orbs(p)] for U in orbs(k)]
    d = det(mat)
    b = det(gram(list(zip(*B, strict=True))))
    assert d >= 0 and (not d) == (not b)
    if b:
        s = c(p) - c(k)
        assert d * 2**s >= b * 3**s
        if s == 0:
            assert d == b
    stats["determinants"] += 1
    if not plane:
        return
    if d == 1:
        assert c(k) == c(p) and abs(det(B)) == 1
        if any(mul(x, x) == tuple(range(n)) for x in (p, k)):
            assert n + 1 == c(k) + c(p) and matched(B)
    if n <= 5:
        sol = hom(n, rows, {})
        if c(k) == c(p) and matched(B):
            assert sol == 1
            stats["matched"] += 1
        if fold(p, k, mul(p, k, inv(p))):
            pos = {i: j for j, L in enumerate(orbs(k), 1) for i in L}
            quotient = [[pos[i] for i in L] for L in orbs(p)]
            assert hom(c(k), quotient, {}) == sol
            stats["fold"] += 1


def check(p, k, lens, stats):
    n = len(p)
    prior = inv(p)

    def trace(i, e):
        out = []
        for _ in range(-e):
            i = prior[i]
            out.append(-i - 1)
        for _ in range(e):
            out.append(i + 1)
            i = p[i]
        return i, out

    def b(i):
        return i + n + 1

    L, R, raw = [], mul(p, k, prior), []
    words = [[], [], []]
    for i in range(n):
        words[0].append([b(i)])
        x, v = trace(i, lens[i])
        L.append(k[x])
        words[1].append(v + [b(x)])
        j = k[prior[i]]
        y, u = trace(j, lens[j] + 1)
        words[2].append([-prior[i] - 1, b(prior[i])] + u + [b(y)])
        assert y == trace(R[i], lens[R[i]])[0]
    L = tuple(L)
    for g, lists in zip((k, L, mul(L, R)), words, strict=True):
        raw.extend([[z for i in C for z in lists[i]] for C in orbs(g)])
    rows = [
        trace(j, lens[j])[1] + [trace(j, lens[j])[0] + 1, -L[j] - 1] for j in range(n)
    ]
    plane = o(L, R) == 1 and c(L) + c(R) + c(mul(L, R)) == n + 2
    if all(lens[i] == len(C) for C in orbs(p) for i in C):
        incidence(p, k, rows, stats, plane)
    if max(lens) <= 0 and min(lens) >= -2:
        B = tuple(k[prior[i]] if lens[i] == -2 else k[i] for i in range(n))
        pins = {i for i in range(n) if lens[i] == -1}
        solve = all(set(C) & pins for C in orbs(B))
        assert (invariants(n, rows) == (0, [])) == solve
        if solve:
            g = {L[i]: R[i] for i in pins}
            order = list(g)
            for i in order:
                j = L[i if lens[i] == 0 else g[i]]
                a = R[i if lens[i] == -2 else g[i]]
                if j not in g:
                    g[j] = a
                    order.append(j)
                assert g[j] == a
            assert tuple(g[i] for i in range(n)) == p
            stats["short"] += 1
    if not plane:
        return
    free, diag = invariants(2 * n, raw)
    assert (free - n + 1, diag) == invariants(n, rows)
    stats["normalization"] += 1
    if n <= 3:
        assert hom(2 * n, raw, {}) == 6 ** (n - 1) * hom(n, rows, {})
        stats["groups"] += 1
    if set(lens) == {1}:
        x = prior
        y = mul(x, x, inv(k), inv(x))
        assert mul(x, L, p) == inv(y) and mul(x, R, p) == k
        assert rows == [[i + 1, p[i] + 1, -k[p[i]] - 1] for i in range(n)]


def main():
    stats = Counter()
    p, k = cyc(5, (0, 2), (1, 3, 4)), cyc(5, (0, 1), (2, 3, 4))
    check(p, k, [2, 3, 2, 3, 3], stats)
    assert stats["fold"] == 1 and not stats["matched"]
    for e in range(1, 28):
        local(e)
        local(-e)
        local(0)
        for m in range(1, 15):
            windows(m, e)
    for n in range(1, 5):
        for p, k in product(permutations(range(n)), repeat=2):
            for style in range(6):
                lens = [1] * n
                for C in orbs(p):
                    for i in C:
                        lens[i] = (
                            1,
                            len(C),
                            len(C) + 1,
                            -len(C),
                            (min(C) + n) % 5 - 2,
                            (min(C) + n) % 3 - 2,
                        )[style]
                check(p, k, lens, stats)
    rng = Random(1745)
    for n in range(5, 12):
        for _ in range(30):
            p, k = (tuple(rng.sample(range(n), n)) for _ in range(2))
            lens = [0] * n
            for C in orbs(p):
                for i in C:
                    lens[i] = len(C)
            check(p, k, lens, stats)
    print(stats)


if __name__ == "__main__":
    main()
