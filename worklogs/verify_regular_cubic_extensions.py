"""Regular C3 * C3 extensions, with integral checks on the actual words."""

from collections import Counter, defaultdict
from random import Random

from verify_one_extra_return import base, connected
from verify_three_doublets import (
    cycles,
    first,
    from_cycles,
    inv,
    labels,
    many,
    transversal,
    universal,
)


def determinant(rows):
    # Exact fraction-free elimination
    n = len(rows)
    a = [[0] * n for _ in rows]
    for z, x in zip(a, rows):
        for j in x:
            z[j] += 1
    last, sign = 1, 1
    for i in range(n - 1):
        pivot = next((t for t in range(i, n) if a[t][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            sign = -sign
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                u = a[i][i] * a[j][k] - a[j][i] * a[i][k]
                assert u % last == 0
                a[j][k] = u // last
        last = a[i][i]
    return sign * a[-1][-1]


def check(size, unchanged, rng):
    p, t = universal(size)
    n = len(t)
    q = many((t, p, inv(t)))
    j, k, r, _ = base(p, t)
    reps = transversal(t, q)
    ty = {}
    dest = {}
    for i in reps:
        pair = t[t[i]] == i
        a = t[i] if pair else i
        ty[a] = 2 if pair else 3
        dest[a] = t[i]
    order = list(ty)
    rng.shuffle(order)
    successor = dict(zip(order, order[1:] + order[:1]))
    b = {dest[a]: successor[a] for a in ty}
    triple = [i for i in order if ty[i] == 3]
    assert len(triple) == size and 1 <= unchanged <= size
    modified = set(triple[unchanged:])
    ins = {}
    pure = []

    def put(x, y):
        assert x not in ins
        ins[x] = y

    for a, length in ty.items():
        if length == 2:
            for slot in (0, 1, 2):
                put(n * slot + a, ("A", a))
            put(3 * n + a, ("B", a))
        else:
            put(4 * n + a, ("A", a))
            put(5 * n + a, ("B", a))
            for slot in (2, 3):
                put(slot * n + a, ("C" if a in modified else "A", a))
            if a in modified:
                pure.append((("A", a), ("A", a), ("C", a)))
    for l, a in b.items():
        put(4 * n + l, ("B", a))
        put(5 * n + l, ("B", a))
    nk = list(range(len(j)))
    prec = defaultdict(list)
    occur = defaultdict(list)
    R = list(r)
    for i, label in sorted(ins.items()):
        prec[label].append(i)
        occur[label].append(len(R))
        nk[i] = R[i] = len(R)
        R.append(r[i])
    for word in pure:
        w = list(range(len(R), len(R) + 3))
        for i, label in enumerate(word):
            prec[label].append(w[i - 1])
            occur[label].append(w[i])
        R.extend(w[1:] + w[:1])
    J = from_cycles(list(cycles(j)) + list(occur.values()))
    K = from_cycles([[nk[i] for i in row] for row in cycles(k)] + list(prec.values()))
    R = tuple(R)
    m = 27 * size - unchanged
    assert all(Counter(map(len, cycles(v))) == {3: m} for v in (J, K, R))
    assert many((K, R)) == many((R, J))
    connected(J, R)
    connected(J, K)
    assert first(R, len(j)) == r and J[: len(j)] == j
    for i in range(len(j)):
        assert K[nk[i]] == nk[k[i]]
    letter = labels(J)
    lookup = {letter[x[0]]: label for label, x in occur.items()}
    assert all(
        lookup[letter[R[i]]] == label and R[R[i]] == r[i] for i, label in ins.items()
    )

    for i in range(n):
        a = t[i]
        h = ((4 * n + i, 2 * n + a), (5 * n + i, 3 * n + a))
        assert all(r[u] == v for u, v in h)
        assert letter[h[0][1]] == a and letter[h[1][1]] == p[a]
        pair = [(ins.get(u), ins.get(v)) for u, v in h]
        assert all(x.count(None) == 1 for x in pair)
        if i in reps:
            assert {c for pp in pair for c in pp if c} == {
                ("A", a if t[a] == i else i),
                ("B", a if t[a] == i else i),
            }
        else:
            assert pair[0] == pair[1]
    # Follow the actual positions in each cycle.
    mult = 1
    for a in order:
        i = t[a] if ty[a] == 2 else a
        l = dest[a]
        assert ins[4 * n + l] == ins[5 * n + l] == ("B", successor[a])
        if ty[a] == 2:
            assert ins[a] == ins[n + a] == ("A", a)
        else:
            assert ins[4 * n + i] == ("A", a)
            assert (
                ins[2 * n + i] == ins[3 * n + i] == ("C" if a in modified else "A", a)
            )
            if a not in modified:
                mult *= -2
    assert mult == (-2) ** unchanged
    # Recover the transition matrix via the two projections and matching.
    kstar = labels(K)
    match = {h[0]: letter[R[h[0]]] for h in cycles(K)}
    assert len(set(match.values())) == m
    assert all(match[kstar[i]] == letter[R[i]] for i in range(3 * m))
    gram = Counter((letter[i], letter[j]) for h in cycles(R) for i in h for j in h)
    step = Counter((letter[i], match[kstar[i]]) for i in range(3 * m))
    diagonal = Counter({(v, v): 3 for v in match.values()})
    assert gram == diagonal + step + Counter(
        {(j, i): num for (i, j), num in step.items()}
    )
    if m <= 166:
        table = {u[0]: i for i, u in enumerate(cycles(J))}
        rows = [[table[letter[x]] for x in row] for row in cycles(R)]
        assert abs(determinant(rows)) == abs(1 - mult)
    print("Cubic extension", m, "letters", unchanged, "unchanged addresses")


if __name__ == "__main__":
    rng = Random(12001)
    for d in (1, 2, 3, 4, 5, 6, 31, 107):
        for h in sorted({1, d, max(1, d // 2)}):
            check(d, h, rng)
