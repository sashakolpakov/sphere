"""Uniform order-four expansion, including marked inverse and exact word collapse."""

from collections import Counter
from itertools import pairwise
from random import Random

from verify_residue_complements import cycles
from verify_two_hub_rotations import cyc, inv, mul, o, plane


def cycle_dict(P):
    return {i: j for j, z in enumerate(cycles(P), 1) for i in z}


def canonical(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


def expand(U, F):
    n = len(U)
    X = []
    extended = [2 * x + i for x in F for i in range(2)]
    marks = [str(i % 2) for i in range(2 * n)]
    old = cycle_dict(U)
    terms = {i: old[i // 2] for i in range(2 * n)}
    for z in cycles(U):
        s = [2 * x + i for x in z for i in range(2)]
        if len(s) == 4:
            X.append(s)
            continue
        assert len(s) == 8
        base = len(extended)
        a, b, c, d = range(base, base + 4)
        X.extend(
            [s[:3] + [a], s[3:6] + [b], s[6:] + [c, d], [a + 4, c + 4, d + 4, b + 4]]
        )
        marks.extend("abcdABCD")
        extended.extend([i + 4 for i in range(a, a + 4)])
        extended.extend(range(a, a + 4))
        for i in range(a, a + 4):
            terms[i] = old[z[0]]
            terms[i + 4] = -old[z[0]]
    return cyc(len(marks), *X), tuple(extended), marks, terms


def recover(U, F, mark):
    W = mul(F, U, inv(F))
    keep = [x for x, m in enumerate(mark) if m == "0"]
    read = {x: j for j, x in enumerate(keep)}
    lists = []

    def rest(i):
        z = []
        while mark[i] in "01":
            if mark[i] == "0":
                z.append(read[i])
            i = U[i]
        return z

    for z in cycles(U):
        if all(mark[i] in "01" for i in z):
            lists.append([read[i] for i in z if mark[i] == "0"])
    for a in range(len(mark)):
        if mark[a] == "a":
            c = W[a]
            d = W[c]
            b = W[d]
            assert [mark[i] for i in (b, c, d)] == list("bcd") and W[b] == a
            lists.append(rest(U[a]) + rest(U[b]) + rest(U[d]))
    return cyc(len(keep), *lists), tuple(read[F[i]] for i in keep), keep


def check(U, F, rng, stats):
    W = mul(F, U, inv(F))
    if o(U, W) != 1 or not plane(U, W):
        return
    X, G, marks, values = expand(U, F)
    Y = mul(G, X, inv(G))
    assert set(map(len, cycles(X))) == {4}
    assert max(map(len, cycles(G))) <= 3
    assert o(X, Y) == 1 and plane(X, Y)
    assert len(X) <= 4 * len(U)
    bit = {x: i for i, group in enumerate(("0bcBC", "1adAD")) for x in group}
    assert all(bit[marks[x]] != bit[marks[X[x]]] == bit[marks[G[X[x]]]] for x in X)
    for z in cycles(X):
        assert len({values[i] for i in z}) == 1
    letters = cycle_dict(U)
    rows = Counter(canonical(tuple(letters[i] for i in z)) for z in cycles(F))
    got = Counter()
    for z in cycles(G):
        word = tuple(values[i] for i in z)
        if any(i < 0 for i in word):
            assert len(word) == 2 and sum(word) == 0
        else:
            got[canonical(word)] += 1
    assert rows + rows == got
    a = tuple(rng.sample(range(len(G)), len(G)))
    x, g, keep = recover(
        mul(a, X, inv(a)), mul(a, G, inv(a)), [marks[i] for i in inv(a)]
    )
    link = tuple(keep.index(a[2 * i]) for i in range(len(U)))
    assert mul(x, link) == mul(link, U) and mul(g, link) == mul(link, F)
    stats["roundtrip"] += 1
    stats["mixed"] += len(set(map(len, cycles(U)))) == 2
    stats["three"] += any(len(z) == 3 for z in cycles(F))


def main():
    rng = Random(480621)
    stats = Counter()
    for n in range(2, 25, 2):
        for _ in range(160):
            Z = []
            i = 0
            while i < n:
                l = 2 if n - i == 2 else rng.choice([2, 4])
                Z.append(list(range(i, i + l)))
                i += l
            U = cyc(n, *Z)
            ends = [rng.sample(z, 2) for z in Z]
            swaps = [(x[1], y[0]) for x, y in pairwise(ends)]
            if len(Z) > 2 and rng.randrange(2):
                swaps = swaps[2:] + [(ends[0][1], ends[1][0], ends[2][0])]
            F = cyc(n, *swaps)
            check(U, F, rng, stats)
    print("Uniform four-cycles", stats)
    assert stats["three"] and stats["mixed"]


if __name__ == "__main__":
    main()
