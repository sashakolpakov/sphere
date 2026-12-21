"""Exact checks of simultaneous cubic equations and cycle products."""

from collections import Counter
from itertools import permutations, product
from random import Random


def mul(*factors):
    p = factors[-1]
    for factor in reversed(factors[:-1]):
        p = tuple(factor[i] for i in p)
    return p


def inv(p):
    return tuple(p.index(i) for i in range(len(p)))


def cycles(p):
    left = set(range(len(p)))
    while left:
        i = min(left)
        row = []
        while i in left:
            left.remove(i)
            row.append(i)
            i = p[i]
        yield tuple(row)


def perm(n, *rows):
    p = list(range(n))
    for row in rows:
        for i, j in zip(row, row[1:] + row[:1], strict=True):
            p[i] = j
    assert sorted(p) == list(range(n))
    return tuple(p)


def prefix(f, order):
    return sum(1 for p in (f, mul(order, inv(f))) for _ in cycles(p)) == len(f) + 1


def cubic(y, z, k, j):
    order = mul(j, inv(z), inv(y))
    assert len(list(cycles(order))) == 1
    assert mul(k, k) == mul(y, k, z)
    assert prefix(inv(y), order)
    assert prefix(mul(j, inv(y)), order)
    return k, mul(inv(y), k), mul(k, inv(j)), order


def inverse_cubic(p, q, s):
    return p_and_q(p, q) + (p, mul(inv(s), p))


def p_and_q(p, q):
    return mul(p, inv(q)), mul(inv(p), q, p)


def build(p, q, s, order, rng):
    # Positive/negative ends are written +i/-i with i starting at one.
    first = [1, -1, 2, -2]
    second = first.copy()
    branches = {}
    next_pair = 3

    def insert(pivot, red):
        nonlocal next_pair
        assert pivot != 1 and pivot > 0
        name = next_pair
        next_pair += 1
        a = first.index(pivot)
        b = second.index(pivot)
        child = [name, -name, pivot]
        first[a : a + 1] = child
        second[b : b + 1] = child[::-1] if red else child
        branches.setdefault(pivot, []).append((name, red))
        return name

    def replay(bits):
        def expand(i):
            # The first child insertion is the outermost.
            if i < 0:
                return [i]
            word = [i]
            for name, red in reversed(branches.get(i, [])):
                if bits and red:
                    word = word + [-name] + expand(name)
                else:
                    word = expand(name) + [-name] + word
            return word

        return [1, -1] + expand(2) + [-2]

    traversal = next(cycles(order))
    center = []
    for i in traversal:
        center.extend(
            (
                ("a", s[i]),
                ("d", i),
                ("b", mul(q, inv(p))[i]),
                ("c", mul(p, q, inv(p))[i]),
            )
        )
    cuts = {}
    for row in cycles(s):
        t = rng.randrange(len(row))
        cuts[row[t]] = row[t + 1 :] + row[: t + 1]
    old = {}
    satellite = {}
    for slot, i in center:
        if slot == "d" and i in cuts:
            for j in cuts[i]:
                pivot = insert(insert(2, True), False)
                for role in "abcd":
                    satellite[role, j] = insert(pivot, role in "ac")
        old[slot, i] = insert(2, slot in "ac")
    positive = {}
    marks = {}
    switch = {}
    for role, i in center:
        name = insert(old[role, i], role in "ac")
        pos = satellite[role, i]
        positive[role, i] = name
        marks[name] = role.upper()
        marks[pos] = role
        switch[name] = pos
        switch[pos] = name

    assert first == replay(False)
    assert second == replay(True)
    assert first[1::2] == [-i for i in first[::2]]
    assert all((i % 2 == 0) == (x > 0) for i, x in enumerate(second))
    n = 14 * len(p) + 2
    assert len(first) == 2 * n
    pi = tuple(switch.get(i, i) - 1 for i in range(1, n + 1))
    return first, second, pi, marks, positive, satellite, cuts


def recover(first, pi, marks):
    # No true names, cycle origins, station boundaries or mates are supplied.
    contacts = [x for x in first if x in marks]
    start = next(i for i, x in enumerate(contacts) if marks[x].isupper())
    contacts = contacts[start:] + contacts[:start]
    center = []
    names = {}
    runs = []
    run = []
    for x in contacts + [contacts[0]]:
        if marks[x].isupper():
            if run:
                assert "".join(marks[t] for t in run) == "abcd" * (len(run) // 4)
                row = []
                for i in range(0, len(run), 4):
                    j = len(names) // 4
                    row.append(j)
                    for pos in run[i : i + 4]:
                        names[pos] = j
                runs.append(tuple(row))
                run = []
            center.append(x)
        else:
            run.append(x)
    center.pop()
    start = next(i for i, x in enumerate(center) if marks[x] == "A")
    center = center[start:] + center[:start]
    n = len(names) // 4
    assert "".join(marks[t] for t in center) == "ADBC" * n
    for t in center:
        assert marks[pi[t - 1] + 1] == marks[t].lower()
    s = perm(n, *runs)
    f = [None] * n
    g = [None] * n
    order = []
    for i in range(0, len(center), 4):
        a, d, b, c = [names[pi[t - 1] + 1] for t in center[i : i + 4]]
        order.append(d)
        assert s[d] == a
        f[d], g[d] = b, c
    p = mul(g, inv(tuple(f)))
    q = mul(f, p)
    return inverse_cubic(p, q, s), perm(n, tuple(order))


def canonical(data, order):
    row = next(cycles(order))
    return min(
        tuple(mul(inv(r), f, r) for f in data)
        for i in range(len(row))
        for r in (row[i:] + row[:i],)
    )


def cycle_words(order, pi, positive_only=False):
    successor = dict(zip(order, order[1:] + order[:1], strict=True))
    todo = set(order)
    odd = inv(pi)
    while todo:
        i = min(todo)
        w = []
        while i in todo:
            todo.remove(i)
            if i > 0:
                w.append(i)
                i = successor[-1 - pi[i - 1]]
            else:
                partner = 1 + odd[-1 - i]
                w.append(-partner)
                i = successor[partner]
        # Convert odd rows to their equivalent positive words.
        assert all(i * w[0] > 0 for i in w)
        if w[0] < 0:
            if positive_only:
                continue
            w = [-i for i in reversed(w)]
        yield tuple(w)


def rank(n, rows):
    pivots = {}
    for row in rows:
        v = 0
        for i in row:
            assert 1 <= abs(i) <= n
            v ^= 1 << (abs(i) - 1)
        while v and v.bit_length() in pivots:
            v ^= pivots[v.bit_length()]
        if v:
            pivots[v.bit_length()] = v
    return len(pivots)


def cyclic(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def words_after(rows, values):
    out = []
    for row in rows:
        w = []
        for i in row:
            if i in values:
                z = values[i]
                if w and w[-1] == -z:
                    w.pop()
                else:
                    w.append(z)
        while w and w[0] == -w[-1]:
            w = w[1:-1]
        if w:
            out.append(tuple(w))
    return out


def check_words(p, q, s, data, raw):
    first, second, pi, _, positive, satellite, cuts = raw
    m = len(p)
    rows = list(cycle_words(first, pi))
    other = list(cycle_words(second, pi))
    values = {}
    for i, name in enumerate(positive.values()):
        values[name] = i + 1
        values[pi[name - 1] + 1] = -i - 1
    # The odd rows of the first order eliminate all non-contacts and
    # pair each satellite with its corresponding centre letter.
    for i in range(1, len(pi) + 1):
        word = (i, pi[i - 1] + 1) if pi[i - 1] != i - 1 else (i,)
        assert word in rows or word[::-1] in rows
    # Peel the second order using actual signed words, without rank.
    todo = words_after(other, values)
    while todo:
        short = next(row for row in todo if len(row) == 2)
        a, b = short
        assert a * b < 0
        for i, value in values.items():
            if abs(value) == abs(a):
                values[i] = abs(b) * (1 if value > 0 else -1)
        todo = words_after(other, values)
    assert len(set(values.values())) == 4 * m
    v = {}
    for i in range(m):
        assert values[positive["a", i]] == values[positive["c", i]]
        assert values[positive["b", i]] == values[positive["d", i]]
        for slot in "abcd":
            t = 2 * i + (1 if slot in "ac" else 2)
            v[positive[slot, i]] = -t
            v[satellite[slot, i]] = t
    assert not words_after(other, v)
    expected = []
    for i in range(m):
        if i in cuts:
            expected.extend([(-2 * i - 2,), (2 * s[i] + 1,)])
        else:
            expected.append((-2 * i - 2, 2 * s[i] + 1))
        expected.append(
            (
                -2 * i - 1,
                2 * i + 2,
                -2 * p[i] - 1,
                2 * p[i] + 2,
                -2 * q[i] - 2,
                2 * q[i] + 1,
            )
        )
    actual = [
        tuple(v[i] for i in row if i in v)
        for row in cycle_words(first, pi, positive_only=True)
    ]
    assert Counter(cyclic(w) for w in actual if w) == Counter(map(cyclic, expected))
    _, z, k, j = data
    final = [(i + 1, k[i] + 1, -z[i] - 1) for i in range(m)]
    final += [tuple(i + 1 for i in row) for row in cycles(mul(inv(j), k))]
    d = m - rank(m, final)
    assert d == len(pi) - rank(len(pi), rows + other)
    return rows + other, v, d


def test_group(data, raw, rows, v):
    # Compare all S3-valued assignments and lift each solution to the
    # original unreduced words. Include noncommuting assignments.
    y, z, k, j = data
    p, q, s, _ = cubic(y, z, k, j)
    m = len(k)
    identity = (0, 1, 2)
    noncommuting = False
    count = 0
    for u in product(tuple(permutations(range(3))), repeat=m):
        w = [u[inv(k)[i]] for i in range(m)]
        eq = all(mul(u[i], u[k[i]]) == u[z[i]] for i in range(m))
        assert eq == all(mul(w[i], w[p[i]]) == w[q[i]] for i in range(m))
        if not eq:
            continue
        fill = all(mul(*(u[i] for i in r)) == identity for r in cycles(mul(inv(j), k)))
        assert fill == all(mul(*(w[i] for i in r)) == identity for r in cycles(s))
        if not fill:
            continue
        count += 1
        noncommuting |= any(mul(a, b) != mul(b, a) for a in u for b in u)
        g = {}
        for row in raw[-1].values():
            g[2 * row[0] + 1] = identity
            for i in row:
                g[2 * i + 2] = mul(g[2 * i + 1], w[i])
                g[2 * s[i] + 1] = g[2 * i + 2]
            assert g[2 * row[0] + 1] == identity
        g.update({-i: inv(x) for i, x in g.items()})
        g[0] = identity
        for row in rows:
            assert mul(*(g[v.get(i, 0)] for i in row)) == identity
    return count, noncommuting


def check(data, rng, group=False):
    p, q, s, order = cubic(*data)
    assert inverse_cubic(p, q, s) == data
    assert mul(inv(s), inv(q), p, q, inv(p)) == order
    raw = build(p, q, s, order, rng)
    recovered, restored_order = recover(raw[0], raw[2], raw[3])
    assert canonical(recovered, restored_order) == canonical(data, order)
    rows, v, d = check_words(p, q, s, data, raw)
    if group:
        return d, test_group(data, raw, rows, v)
    return d


def extend(y, z, rng):
    # Move the selected tree factors forward and also conjugate the
    # intervening factors, checking the full product on both sides.
    n = len(y)
    a = inv(y)
    b = mul(y, inv(z), a)
    labels = [None] * n
    for no, row in enumerate(cycles(a)):
        for x in row:
            labels[x] = no
    factors = []
    selected = []
    for row in cycles(mul(inv(a), b)):
        shift = rng.randrange(len(row))
        row = row[shift:] + row[:shift]
        for j in reversed(row[1:]):
            i = row[0]
            factors.append(perm(n, (i, j)))
            x, t = labels[i], labels[j]
            selected.append(x != t)
            if x != t:
                labels = [t if col == x else col for col in labels]
    assert len(set(labels)) == 1 and mul(a, *factors) == b
    cut = 0
    for i, used in enumerate(selected):
        if not used:
            continue
        for pos in range(i, cut, -1):
            t, u = factors[pos - 1 : pos + 1]
            factors[pos - 1 : pos + 1] = [u, mul(u, t, u)]
        cut += 1
    assert mul(a, *factors) == b
    ell = mul(a, *factors[:cut])
    assert len(list(cycles(ell))) == 1
    assert prefix(a, ell) and prefix(b, ell)
    j = mul(ell, y, z)
    assert prefix(mul(j, inv(y)), ell)
    return j, ell


def check_extension(rng):
    for m in (4, 5, 6, 9, 16, 24):
        clock = perm(m, tuple(range(m)))
        # Independent consecutive-block partitions with disjoint cuts
        # generate a transitive pair even if neither prefix is full.
        for _ in range(6):
            cuts = [rng.randrange(3) for _ in range(m)]
            pair = []
            for colour in (0, 1):
                p = list(clock)
                edges = [i for i in range(m) if cuts[i] == colour]
                for t, i in enumerate(edges):
                    p[i] = clock[edges[t - 1]]
                pair.append(tuple(p))
            assert all(prefix(h, clock) for h in pair)
            extend(*pair, rng)
        # A transitive pure passing family. The swap has no common
        # endpoint with its one-step translate.
        swap = perm(m, (0, 2))
        k = mul(clock, swap)
        y = mul(clock, swap, inv(clock))
        z = mul(swap, clock, swap)
        assert prefix(y, z) and len(list(cycles(z))) == 1
        # If Zi=Ki, kill i. The remaining two equations reduce to
        # singletons since 0 and 2 were both killed.
        killed = {i for i in range(m) if z[i] == k[i]}
        assert {0, 2} <= killed
        assert all(i in killed or {z[i], k[i]} <= killed for i in range(m))
        j, ell = extend(y, z, rng)
        data = y, z, k, j
        assert check(data, rng) == 0
        names = next(cycles(ell))
        numerical = tuple(mul(inv(names), h, names) for h in data)
        assert cubic(*numerical)[-1] == clock
        assert check(numerical, rng) == 0


def main():
    rng = Random(71418)
    check_extension(rng)
    witness = (
        perm(5, (1, 2), (3, 4)),
        perm(5, (0, 3, 4, 1)),
        perm(5, (0, 2, 3, 4)),
        perm(5, (3, 4)),
    )
    assert check(witness, rng, True) == (0, (1, False))
    y, z, k, _ = witness
    assert rank(5, [(i + 1, k[i] + 1, z[i] + 1) for i in range(5)]) == 4
    exponents = (2, 1, -2, 0, -1)
    assert all(exponents[i] + exponents[k[i]] == exponents[z[i]] for i in range(5))
    reflected = perm(6, (0, 1), (2, 3), (4, 5))
    free = (
        reflected,
        reflected,
        perm(6, (0, 2, 4), (1, 5, 3)),
        perm(6, tuple(range(6))),
    )
    _, (_, noncommuting) = check(free, rng, True)
    assert noncommuting
    for m in (1, 2, 3, 5, 6, 7, 10, 15, 23, 32):
        identity = tuple(range(m))
        order = perm(m, identity)
        for _ in range(4):
            # Two complementary prefix specializations.
            sub = tuple(sorted(rng.sample(range(m), rng.randint(1, m))))
            k = inv(perm(m, sub))
            assert check((identity, k, k, mul(order, k)), rng) == 0
            assert check((k, identity, k, mul(order, k)), rng) == 0
            # An arbitrary orientation of disjoint triple packets of
            # adjacent pairs gives an order-three root inverted by y.
            y = perm(m, *((i, i + 1) for i in range(0, m - 1, 2)))
            edges = [rng.choice((i, i + 1)) for i in range(0, m - 1, 2)]
            rng.shuffle(edges)
            packets = []
            for i in range(0, len(edges) - 2, 3):
                triple = tuple(edges[i : i + 3])
                packets.extend((triple, tuple(y[j] for j in reversed(triple))))
            check((y, y, perm(m, *packets), order), rng)
    print(
        "Ternary growth, four-list words, recovery, cubic lift and nonabelian checks passed."
    )


if __name__ == "__main__":
    main()
