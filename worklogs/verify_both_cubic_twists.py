"""Check the C3 positive group construction on two cubic generators."""

from collections import Counter, defaultdict
from itertools import pairwise

from verify_bounded_commutator import connected
from verify_cross_cycle_label_exchanges import smith
from verify_one_extra_return import base, orbits, rank3
from verify_positive_to_three import Components, first, labels, many, universal
from verify_residue_complements import cycles, from_cycles, inv
from verify_three_doublets import transversal


def marks(size, p, t):
    q = many((t, p, inv(t)))
    reps = transversal(t, q)
    assert len(reps) == 4 * size
    phase = {}
    for i in range(size):
        phase[3 * i] = 0
        phase[3 * i + 1] = 2
    for i in range(2 * size):
        phase[3 * size + i] = 1
    col = [phase[a] for a in labels(p)]
    types = {}
    ternary = set()
    for i in reps:
        j = t[i]
        k = t[j]
        if k == i:
            assert col[j] != col[i]
            a = j if (col[i] - col[j]) % 3 == 1 else i
            types[a] = 0 if a == j else 1
        else:
            assert t[k] == i and all((col[x] - col[t[x]]) % 3 == 1 for x in (i, j, k))
            types[j] = 2
            ternary.add(i)
    assert len(types) == 4 * size and len(ternary) == size
    return reps, col, (types, ternary, min(ternary))


def inscribe(n, types, ternary, special):
    # No twist, representatives of doublets, or pairing of i to j is supplied.
    D = sorted(types)
    b = dict(pairwise(D + D[:1]))
    ins = {}
    pure = []

    def put(x, letter, slots):
        for slot in slots:
            site = slot * n + x
            assert site not in ins
            ins[site] = letter

    for a, kind in sorted(types.items()):
        if kind == 0:
            put(a, 3 * a, (0, 1, 2))
            put(a, 3 * a + 1, (3,))
            put(a, 3 * b[a] + 1, (4, 5))
        elif kind == 1:
            put(a, 3 * a, (0, 1, 4))
            put(a, 3 * a + 1, (5,))
            put(a, 3 * b[a] + 1, (2, 3))
        else:
            put(a, 3 * a + 1, (3,))
            put(a, 3 * b[a] + 1, (4, 5))
    for i in sorted(ternary):
        put(i, 3 * i, (4,))
        if i == special:
            put(i, 3 * i, (2, 3))
        else:
            put(i, 3 * i + 2, (2, 3))
            pure.append((3 * i, 3 * i, 3 * i + 2))
    total = Counter(ins.values()) + Counter(x for row in pure for x in row)
    assert set(total.values()) == {3}
    return ins, pure, b


def extend(j, k, r, ins, pure):
    post = list(range(len(j)))
    before = defaultdict(list)
    after = defaultdict(list)
    R = list(r)
    for site, a in sorted(ins.items()):
        before[a].append(site)
        after[a].append(len(R))
        post[site] = R[site] = len(R)
        R.append(r[site])
    new_rows = []
    for row in pure:
        sites = list(range(len(R), len(R) + 3))
        R.extend(sites[1:] + sites[:1])
        new_rows.append(sites)
        for x, a in enumerate(row):
            before[a].append(sites[x - 1])
            after[a].append(sites[x])
    J = from_cycles([*cycles(j), *after.values()])
    K = from_cycles(
        [[post[x] for x in row] for row in cycles(k)] + list(before.values())
    )
    R = tuple(R)
    assert first(R, len(j)) == r and J[: len(j)] == j
    assert all(K[post[i]] == post[k[i]] for i in range(len(k)))
    assert many((K, R)) == many((R, J))
    for perm in J, K, R:
        assert set(map(len, cycles(perm))) == {3}
    connected(J, K)
    connected(J, R)
    lab = labels(J)
    assert lab[: len(j)] == labels(j)
    name = {lab[row[0]]: a for a, row in after.items()}
    assert len(name) == len(after)
    for x in range(len(j)):
        if x in ins:
            assert R[R[x]] == r[x] and name[lab[R[x]]] == ins[x]
        else:
            assert R[x] == r[x]
    for sites, row in zip(new_rows, pure, strict=True):
        assert tuple(name[lab[x]] for x in sites) == row
        assert all(R[x] == y for x, y in pairwise(sites + sites[:1]))
    return J, K, R


def product(*words):
    """Free group on symbols 1,2,3,... with negative indices for inverses."""
    out = []
    for word in words:
        for x in word:
            if out and out[-1] == -x:
                out.pop()
            else:
                out.append(x)
    return tuple(out)


def inverse(word):
    return tuple(-v for v in reversed(word))


def local_check(i, p, t, ins, b, col, special):
    # Formal substitutions with Xi, A and (for triples) Xj free.
    # After the nonrepresentative comparisons X_{xP}=X_x.
    n = len(p)
    j, k = t[i], t[t[i]]
    X = {i: (1,)}
    Y = {}
    A = (2,)
    if k == i:
        a = j if j in b else i
        x = t[a]
        assert (col[x] - col[a]) % 3 == 1
        B = A
        Y[i] = X[i]
        if a == j:
            X[j] = inverse(product(A, X[i]))
            Y[j] = product(inverse(X[i]), inverse(A))
        else:
            X[j] = inverse(product(X[i], A))
            Y[j] = product(inverse(A), inverse(X[i]))
        assert Y[j] == X[j]
        extra = {3 * a: A, 3 * a + 1: B, 3 * b[a] + 1: B}
        row = [i, j]
    else:
        assert j in b
        X[j] = (3,)
        X[k] = inverse(product(X[i], X[j]))
        Y[i] = product(inverse(X[j]), inverse(A))
        B = product(Y[i], A, inverse(Y[i]))
        C = A if i == special else (-2, -2)
        Bnext = inverse(product(B, B)) if i == special else B
        Y[j] = product(inverse(X[k]), inverse(Bnext))
        Y[k] = product(inverse(C), inverse(X[i]))
        extra = {3 * i: A, 3 * i + 2: C, 3 * j + 1: B, 3 * b[j] + 1: Bnext}
        if i != special:
            assert not product(A, A, C)
        row = [i, j, k]

    def suffix(site):
        return extra[ins[site]] if site in ins else ()

    assert not product(*(product(X[x], suffix(x)) for x in row))
    assert not product(*(product(Y[x], suffix(n + x)) for x in reversed(row)))
    for x in row:
        for r, s in ((4, 2), (5, 3)):
            assert not product(Y[x], suffix(r * n + x), X[t[x]], suffix(s * n + t[x]))


def check(size):
    p, t = universal(size)
    n = len(p)
    j, k, r, _ = base(p, t)
    reps, col, data = marks(size, p, t)
    ins, pure, b = inscribe(n, *data)
    J, K, R = extend(j, k, r, ins, pure)
    m = 27 * size - 1
    assert len(J) == len(K) == 3 * m
    old = labels(j)
    joined = Components()
    back = inv(t)
    for i in range(n):
        assert r[i] == t[i] and r[n + i] == n + back[i]
        assert r[4 * n + i] == 2 * n + t[i] and r[5 * n + i] == 3 * n + t[i]
        assert old[4 * n + i] == old[5 * n + i] == n + i
        assert old[2 * n + i] == i and old[3 * n + i] == p[i]
        if i not in reps:
            left = ins.get(4 * n + i), ins.get(2 * n + t[i])
            right = ins.get(5 * n + i), ins.get(3 * n + t[i])
            assert left == right and left.count(None) == 1
            joined.add(t[i], p[t[i]])
    assert all(joined(i) == joined(p[i]) for i in range(n))
    for i in reps:
        local_check(i, p, t, ins, b, col, data[2])

    r1 = many((inv(J), R, J))
    r2 = many((J, R, inv(J)))
    assert orbits(R, r1) == orbits(r1, r2) == orbits(r2, R) == 1
    if size <= 6:
        lab = labels(J)
        words = [[lab[i] for i in row] for row in cycles(R)]
        assert rank3(words) == m - 1
        assert rank3(row for z in (R, r1, r2) for row in cycles(z)) == 3 * m - 2
        if size <= 3:
            letters = sorted(set(lab))
            assert smith([[w.count(a) for a in letters] for w in words]) == [1] * (
                m - 1
            ) + [3]
    print("both cubic", m, "triple letters and words", Counter(data[0].values()))


if __name__ == "__main__":
    # Isolate the two binary orientations since some Nielsen inputs need only one.
    ins, _, b = inscribe(4, {0: 1, 3: 0}, set(), None)
    for representative in (0, 2):
        local_check(representative, range(4), [1, 0, 3, 2], ins, b, [0, 1, 1, 0], None)
    for size in (1, 2, 3, 4, 5, 6, 17, 79, 233):
        check(size)
