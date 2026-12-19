"""Exact local group eliminations and a check of the composed cyclic actions."""


def mul(*perms):
    out = perms[-1]
    for p in reversed(perms[:-1]):
        out = tuple(p[i] for i in out)
    return out


def inv(p):
    a = [None] * len(p)
    for i, j in enumerate(p):
        a[j] = i
    return tuple(a)


def power(p, n):
    if not n:
        return tuple(range(len(p)))
    return mul(*([p if n > 0 else inv(p)] * abs(n)))


def cycles(p):
    seen = set()
    for i in range(len(p)):
        if i in seen:
            continue
        c = []
        while i not in seen:
            seen.add(i)
            c.append(i)
            i = p[i]
        yield c


def check_action(k, y, z):
    assert mul(k, k) == mul(y, k, z)
    seen, stack = {0}, [0]
    while stack:
        i = stack.pop()
        for j in (y[i], z[i]):
            if j not in seen:
                seen.add(j)
                stack.append(j)
    assert len(seen) == len(k)
    counts = tuple(len(list(cycles(p))) for p in (y, z, mul(inv(y), z)))
    assert sum(counts) == len(k) + 2
    return counts


def exchange(k, y, z, pairs):
    s = list(range(len(k)))
    for i, j in pairs:
        assert s[i] == i and s[j] == j
        s[i], s[j] = j, i
    return k, mul(y, k, s, inv(k)), mul(s, z)


def module(reset=False):
    d = ((1, 2, 4, 7, 3, 6, 0, 5), (1, 5, 7, 0, 2, 6, 4, 3))[reset]
    y0 = (1, 3, 4, 0, 2, 6, 7, 5)
    z0 = (2, 1, 0, 3, 5, 4, 6, 7)
    k = (0, 2, 1, 4, 5, 6, 3)
    z = (3, 4, 5, 0, 1, 6, 2)
    y = mul(k, k, inv(z), inv(k))

    def lift(p, turns):
        return tuple(
            8 * p[i] + turns.get(i, range(8))[j] for i in range(7) for j in range(8)
        )

    a = (-1, 2, -1, -2, 1, 1, 1)
    return (
        lift(k, {i: power(d, t) for i, t in enumerate(a)}),
        lift(y, {3: y0}),
        lift(z, {5: z0}),
    )


ACTIVE, RESET = module(), module(True)
LEFT = exchange(*RESET, [(10, 31)])
ZERO = ((1, 0), (0, 1), (1, 0))
P, N, H = 101, 102, 103


def reverse(word):
    return [-x for x in reversed(word)]


def reduce_word(word, cyclic=False):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    while cyclic and out and out[0] == -out[-1]:
        out = out[1:-1]
    return out


def eliminate(action, external):
    """Keep external names formal. Local generator x_i has signed word code i+1."""
    k, _, z = action
    rows = [
        [i + 1, k[i] + 1] + reverse(external.get(z[i], [z[i] + 1]))
        for i in range(len(k))
    ]
    image = [[i + 1] for i in range(len(k))]
    while True:
        candidates = [
            (len(r), i, j)
            for i, r in enumerate(rows)
            for j, x in enumerate(r)
            if abs(x) <= len(k) and r.count(x) + r.count(-x) == 1
        ]
        if not candidates:
            return rows, image
        _, i, j = min(candidates)
        r = rows.pop(i)
        x = r[j]
        word = r[j + 1 :] + r[:j]
        if x > 0:
            word = reverse(word)

        def sub(a, cyclic, word=word, x=x):
            return reduce_word(
                (
                    v
                    for t in a
                    for v in (
                        word if t == abs(x) else reverse(word) if t == -abs(x) else [t]
                    )
                ),
                cyclic,
            )

        rows = [sub(a, True) for a in rows]
        image = [sub(a, False) for a in image]


def local_checks():
    assert ACTIVE[1:] == RESET[1:]
    for triple in (ACTIVE, RESET):
        k, y, z = triple
        assert check_action(*triple) == (19, 22, 17)
        v = inv(y)
        ends = [(k[i], v[i]) for i in (10, 31, 12)]
        assert ends == [(19, 42), (36, 30), (23, 44)]
        w = mul(v, z)
        i, seen = 19, []
        for _ in range(56):
            if i in (19, 42, 36, 30, 23, 44):
                seen.append(i)
            i = w[i]
            if i == 19:
                break
        assert seen == [19, 36, 44, 23, 30, 42]
    assert check_action(*LEFT) == (18, 21, 19)
    assert any(23 in c and 44 in c for c in cycles(mul(inv(LEFT[1]), LEFT[2])))
    rows, main = eliminate(ACTIVE, {10: [P], 31: [N], 12: [H]})
    assert not rows
    assert [main[i] for i in (10, 31, 12, 0, 1)] == [
        [H, P, -N, P],
        [N, -P, -H],
        [H, P, -N],
        [H, P, -N],
        [],
    ]
    rows, side = eliminate(ACTIVE, {10: [P], 31: [], 12: []})
    assert not rows and side[10] == [P, P]
    rows, reset = eliminate(RESET, {10: [P], 31: [], 12: []})
    assert rows == [[-P]] and reset[10] == [-24]
    rows, left = eliminate(LEFT, {12: [H]})
    assert rows == [[H]] and left[12] == [-28]
    return main, side, reset, left


def evaluate(words, substitutions):
    return [sum((1 if x > 0 else -1) * substitutions[abs(x)] for x in w) for w in words]


def chain(r, m, tables):
    main, side, reset, left = tables
    modules, values, pairs = [], [], []

    def install(triple, voltage):
        start = len(values)
        modules.append((start, triple))
        values.extend(voltage)
        return start

    prev = install(LEFT, evaluate(left, {H: 0, 28: m})) + 12
    source = inv(LEFT[2])[12]
    for j in range(1, r + 1):
        p = min(0, j - 1 - m)
        n = -int(j < m)
        b = max(0, m - j)
        h = 1 if j == m else 2 * b
        u = install(ACTIVE, evaluate(main, {P: p, N: n, H: h}))
        pairs.append((prev, u + 10))
        prev = u + 31
        if j == m:
            v = install(RESET, evaluate(reset, {P: 0, 24: -h}))
        else:
            v = install(ACTIVE, evaluate(side, {P: b}))
        pairs.append((u + 12, v + 10))
        for i in (31, 12):
            pairs.append((v + i, install(ZERO, [0, values[v + i]])))
    pairs.append((prev, install(ZERO, [0, 0])))
    action = tuple(
        tuple(start + x for start, triple in modules for x in triple[i])
        for i in range(3)
    )
    k, y, z = exchange(*action, pairs)
    assert len(k) == 116 * r + 58
    check_action(k, y, z)
    assert all(
        values[i] + values[k[i]] == values[z[i]] + (i == source) for i in range(len(k))
    )
    return k, y, z, values, source


def cyclic_lift(base, d):
    k, y, z, values, source = base

    def lift(p, a):
        return tuple(d * p[i] + (t + a[i]) % d for i in range(len(k)) for t in range(d))

    out = (
        lift(k, values),
        lift(y, [0] * len(k)),
        lift(z, [int(i == source) for i in range(len(k))]),
    )
    check_action(*out)
    return out


def embed(k, y, z):
    n = len(k)
    t = tuple(2 * n + i for i in inv(z)) + tuple(n + i for i in y) + tuple(range(n))
    a = tuple(n + i for i in k) + inv(k) + tuple(range(2 * n, 3 * n))
    c = tuple(range(n)) + tuple(2 * n + i for i in inv(k)) + tuple(n + i for i in k)
    new_k = tuple(3 * n + i for i in a) + mul(c, t)
    new_z = tuple(range(3 * n, 6 * n)) + t
    new_y = mul(new_k, new_k, inv(new_z), inv(new_k))
    assert inv(new_y) == new_y
    check_action(new_k, new_y, new_z)
    return new_k, new_y, new_z


if __name__ == "__main__":
    tables = local_checks()
    for r in (4, 6):
        family = [cyclic_lift(chain(r, m, tables), r) for m in range(r // 2 + 1, r + 1)]
        assert all(a[1:] == family[0][1:] for a in family)
        embedded = [embed(*a) for a in family]
        assert all(a[1:] == embedded[0][1:] for a in embedded)
        n = len(family[0][0])
        for j in range(r // 2):
            for level in range(r):
                i = (56 + 116 * j) * r + level
                assert len({k[i] for k, _, _ in family}) == len(family)
                assert len({k[i + r] for k, _, _ in family}) == 1
                assert all(k[i + r] == i for k, _, _ in family)
                assert len({k[2 * n + i] for k, _, _ in embedded}) == 1
                assert len(
                    {k[3 * n + z[i]] for (k, _, _), (_, _, z) in zip(embedded, family)}
                ) == len(family)
    print(
        "Verified the four local presentations, the chains, lifts and involution embeddings."
    )
