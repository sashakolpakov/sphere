"""A fixed substitution forcing Alt already on the modular subgroup."""


def mul(x, y):
    return tuple(x[j] for j in y)


def inv(x):
    return tuple(map(x.index, range(len(x))))


def cycles(p):
    used = set()
    for i in range(len(p)):
        if i in used:
            continue
        row = []
        while i not in used:
            used.add(i)
            row.append(i)
            i = p[i]
        yield row


A = tuple(
    12 * i + j
    for i in range(5)
    for j in (
        (6, 9, 3, 10, 0, 7, 4, 11, 1, 8, 2, 5)
        if i in (0, 2, 3)
        else (9, 3, 6, 7, 10, 0, 11, 1, 4, 5, 8, 2)
    )
)
B = tuple(12 * i + j for i in range(5) for j in (3, 6, 9, 0, 7, 10, 1, 4, 11, 2, 5, 8))
C = (
    15,
    5,
    30,
    24,
    19,
    1,
    13,
    8,
    7,
    11,
    28,
    9,
    39,
    6,
    33,
    0,
    31,
    46,
    25,
    4,
    35,
    38,
    29,
    32,
    3,
    18,
    57,
    48,
    10,
    22,
    2,
    16,
    23,
    14,
    53,
    20,
    51,
    54,
    21,
    12,
    55,
    58,
    49,
    52,
    59,
    50,
    17,
    56,
    27,
    42,
    45,
    36,
    43,
    34,
    37,
    40,
    47,
    26,
    41,
    44,
)
I = 37


def triples(a, i):
    return (i, a[i], a[a[i]])


def insert(a, b, c, i):
    n = len(a)
    aa = a + tuple(n + j for j in A)
    bb = b + tuple(n + j for j in B)
    cc = list(c) + [n + j for j in C]
    u, v = i, n + I
    for _ in range(3):
        j, k = cc[u], cc[v]
        cc[u], cc[v] = v, u
        cc[j], cc[k] = k, j
        u, v = a[u], inv(aa)[v]
    return aa, bb, tuple(cc)


def check_piece():
    from collections import Counter

    assert all(len(u) == 3 for u in cycles(A))
    assert all(len(u) == 3 for u in cycles(mul(inv(A), B)))
    assert all(len(u) == 2 for v in [B, C] for u in cycles(v))
    assert mul(C, mul(A, C)) == inv(A)
    assert all(i // 12 != C[i] // 12 or C[i] not in triples(A, i) for i in range(60))
    for i in range(0, 60, 12):
        done = {i}
        for _ in range(12):
            done.update({row[j] for j in done for row in [A, B]})
        assert done == set(range(i, i + 12))

    holes = set(triples(A, I) + triples(A, C[I]))
    lab = {}
    ends = []
    for row in cycles(A):
        j = row[0]
        if j in holes or j in lab:
            continue
        k = len(ends) + 1
        ends.append((j // 12, C[j] // 12))
        for v in row:
            lab[v] = k
            lab[C[v]] = -k
    assert [ends[k - 1] for k in [1, 3, 4, 7]] == [(0, 1), (0, 2), (1, 3), (2, 4)]
    words = []
    channels = {}
    for row in cycles(mul(B, C)):
        hits = holes.intersection(row)
        if hits:
            assert len(hits) == 1
            channels[next(iter(hits))] = len(row)
        else:
            words.append([lab[j] for j in row])
    assert len(words) == 10
    assert [channels[i] for i in triples(A, I)] == [2, 4, 2]
    assert all(channels[j] == channels[C[j]] for j in holes)
    dead = {1, 3, 4, 7}
    for k in (8, 9, 6, 5):
        assert any([abs(i) for i in w if abs(i) not in dead] == [k] for w in words)
        dead.add(k)
    assert any(
        abs(sum(1 if i == 2 else -1 for i in w if abs(i) == 2)) == 1 for w in words
    )

    q = mul(inv(A), B)
    r = mul(inv(A), C)
    done = set()
    sizes = []
    for i in triples(A, I):
        group = {i}
        for _ in range(60):
            group.update({q[j] for j in group} | {r[j] for j in group - holes})
        assert not group & done
        assert group & holes == {i, r[i]}
        done.update(group)
        sizes.append(len(group))
    assert sum(sizes) == 60
    print("Lengths on the exposed triples", channels, "modular components", sizes)
    return Counter(len(row) for row in cycles(mul(B, C)) if set(row).isdisjoint(holes))


def power(g, k):
    u = tuple(range(len(g)))
    while k:
        if k % 2:
            u = mul(g, u)
        g = mul(g, g)
        k //= 2
    return u


def check_marker():
    from collections import Counter

    assert check_piece() == Counter({5: 2, 9: 2, 4: 2, 2: 4})
    a, b, c = A, B, C
    for i in (1, 1, 1, 1, 0):
        a, b, c = insert(a, b, c, i)
    q = mul(inv(a), b)
    r = mul(inv(a), c)
    p = mul(b, c)
    holes = set(triples(A, I) + triples(A, C[I]))
    assert all(c[j] == C[j] for j in holes)
    inner = [row for row in cycles(p) if not holes.intersection(row)]
    assert len(inner) == 60
    assert any(1 in v and len(v) == 47 for v in inner)
    assert sum(len(v) == 47 for v in inner) == 2
    assert all(len(v) <= 9 or len(v) == 47 for v in inner)
    assert all(
        all(c[j] == C[j] and b[j] == B[j] for j in v)
        for v in cycles(p)
        if holes.intersection(v)
    )
    big = {j for v in inner if len(v) == 47 for j in v}
    R = tuple(k if j in big else j for j, k in enumerate(p))
    S = mul(q, mul(R, inv(q)))
    T = mul(inv(q), mul(R, q))
    g = mul(power(inv(S), 2), mul(T, power(R, 3)))
    assert sorted(len(v) for v in cycles(g) if len(v) > 1) == [3, 4, 52, 121]
    assert [v for v in cycles(power(g, 52 * 121)) if len(v) > 1] == [[9, 10, 11]]
    assert triples(q, 9) == (9, 10, 11)
    assert power(p, 24)[10] == 11 and 10 in big
    assert r[9] == 285 and p[285] == 11
    print("On 360 sites the isolated cycle is (9 10 11).")


if __name__ == "__main__":
    check_marker()
