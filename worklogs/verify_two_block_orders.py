"""Check two independent block orders and decode from anonymous paired marks."""

from random import Random


def successor(row):
    return dict(zip(row, row[1:] + row[:1], strict=True))


def invert(p):
    return {j: i for i, j in p.items()}


def cycles(p):
    left = set(p)
    while left:
        i = next(iter(left))
        row = []
        while i in left:
            row.append(i)
            left.remove(i)
            i = p[i]
        yield row


def nc(row, pairs):
    stack = []
    for u in row:
        if stack and stack[-1] == u:
            stack.pop()
        else:
            stack.append(pairs[u])
    return not stack


def connect(t, a, b):
    assert a not in t and b not in t
    t[a], t[b] = b, a


def interleave(order):
    # The second list has canonical names 1,...,m. +/- i denote a_i, b_i.
    m = len(order)
    h = m // 2
    assert 2 * h == m
    aa = order[::-1]
    line = aa[:h]
    other = iter(aa[h:])
    adj = []
    for j in range(1, m + 1):
        if j in aa[:h]:
            adj.append(len(line))
            line.append(next(other))
        line.append(-j)
    count = 0
    for mask in range(1 << h):
        t = line.copy()
        for j, i in enumerate(adj):
            if mask >> j & 1:
                t[i], t[i + 1] = t[i + 1], t[i]
        assert t[0] > 0
        assert [i for i in t if i > 0] == aa
        assert [-i for i in t if i < 0] == list(range(1, m + 1))
        # Independent elimination of the binary crossing matrix.
        pivots = []
        for i in range(1, m + 1):
            a, b = sorted([t.index(i), t.index(-i)])
            w = 0
            for j in t[a + 1 : b]:
                w ^= 1 << abs(j)
            for bit in pivots:
                w = min(w, w ^ bit)
            if w:
                pivots.append(w)
        nxt = {i: -j for i, j in successor(t).items()}
        assert len(list(cycles(nxt))) == 1 + m - len(pivots)
        if len(pivots) == m:
            count += 1
            pos = {}
            j = -t[0]
            while j not in pos:
                pos[j] = len(pos)
                j = nxt[j]
            assert len(pos) == 2 * m
    assert count % 2 == 1
    return pos


def diagram(m, order, mode):
    # A passing chain, a passing family with backtracking, and unrestricted
    # relative orders in a family with nontrivial projected group.
    d = {
        i: (1 if i == 1 else 2) if mode == 0 else (5 if mode == 1 else 4)
        for i in range(1, m + 1)
    }
    arcs = {}
    for i in d:

        def link(a, b):
            connect(arcs, a, b)

        left, right = ("L", i), ("R", i)
        if mode == 0:
            link(left, ("I", i, 1))
            if i < m:
                link(right, ("I", i + 1, 2))
                link(("E", i, 1), ("E", i + 1, 2))
            else:
                link(right, ("E", i, 1))
        elif mode == 1:
            link(left, ("E", i, 1))
            link(("I", i, 5), right)
            for j in [1, 3]:
                link(("I", i, j), ("I", i, j + 1))
                link(("E", i, j + 1), ("E", i, j + 2))
        else:
            j = successor(order)[i]
            link(("E", i, 1), ("E", j, 4))
            link(("E", i, 2), ("E", j, 3))
            link(left, ("I", i, 3))
            link(("I", i, 1), ("I", i, 2))
            link(("I", i, 4), right)
    return d, arcs


def circle(d, order):
    t = [("E", i, j) for i in order for j in range(d[i], 0, -1)]
    for i, n in d.items():
        t.append(("L", i))
        t.extend(("I", i, j) for j in range(1, n + 1))
        t.append(("R", i))
    return t


def paths(d, arcs):
    table, rows = {}, {}
    for j in d:
        t = arcs["L", j]
        k = 0
        while t != ("R", j):
            role, i, u = t
            assert role in "EI" and (i, u) not in table
            k += 1
            table[i, u] = (j, k, 1 if role == "E" else -1)
            t = arcs["I" if role == "E" else "E", i, u]
        assert k > 0
        rows[j] = k
    assert len(table) == sum(d.values())
    return table, rows


def build(d, order, table, e):
    pos = interleave(order)
    n = 2 * len(d)
    a = {pos[i]: i for i in d}
    b = {pos[-i]: i for i in d}
    lam = {pos[i]: pos[-i] for i in pos}
    raw = [(c, i) for i in range(n) for c in "pw"]
    raw.extend((c, i) for i in range(n - 1, -1, -1) for c in "uq")
    line = []
    for c, i in raw:
        if c == "p" and i in a:
            j = a[i]
            line.extend(("B", j, k) for k in range(1, e[j] + 1))
            line.append((c, i))
            line.extend(("J", j, k) for k in range(e[j], 0, -1))
        elif c == "q" and i in b:
            j = b[i]
            line.extend(("I", j, k) for k in range(1, d[j] + 1))
            line.append((c, i))
            line.extend(("E", j, k) for k in range(d[j], 0, -1))
        else:
            line.append((c, i))
    roles = {}
    p = {}
    letters = {}

    def add(c, name):
        p.update(successor(c))
        roles.update(zip(c, "pwuq", strict=True))
        letters[c[0]] = name
        letters[c[2]] = -name

    for i in range(n):
        add([("p", i), ("w", lam[i]), ("u", i), ("q", lam[i])], 1 + i)
    for z, ((i, j), (h, k, sign)) in enumerate(table.items(), n + 1):
        first, last = "IE" if sign > 0 else "EI"
        add([(first, i, j), ("B", h, k), (last, i, j), ("J", h, k)], z)
    for bank in ("pu", "wq"):
        section = [i for i in line if roles[i] in bank]
        assert nc(section, {i: p[p[i]] for i in section})
    return line, p, roles, letters, pos


def reduce(word):
    stack = []
    for i in word:
        if stack and stack[-1] == -i:
            stack.pop()
        else:
            stack.append(i)
    return stack


def check_groups(line, p, letters, pos, d, table, mode):
    # Compare freely reduced right sides before imposing any relations.
    z = {}
    for x, i in letters.items():
        if i > 0:
            a = line.index(p[x])
            b = line.index(p[p[p[x]]])
            assert a < b
            z[i] = reduce([letters[t] for t in line[a + 1 : b] if t in letters])
    for (i, j), (h, _, _) in table.items():
        y = abs(letters["I", i, j])
        assert z[y] == [pos[h] + 1]
    for i in d:
        a, b = pos[i] + 1, pos[-i] + 1
        assert z[b] == [-a]
        body = [letters["I", i, j] for j in range(1, d[i] + 1)]
        assert z[a] == [-b, *body]
        word = reduce([h * s for j in range(1, d[i] + 1) for h, _, s in [table[i, j]]])
        if mode == 0:
            assert word == ([-i] if i == 1 else [-i, i - 1])
        elif mode == 1:
            assert word == [i]
        else:
            assert not word


def decode(h, p, role, old, root):
    # The numerical names of all the marks have been scrambled.
    back = invert(h)
    prev = invert(p)
    ps = [root]
    u = h[root]
    while u != root:
        if u in old and role[u] == "p":
            ps.append(u)
        u = h[u]

    def run(u, f):
        row = []
        x = f[u]
        while x not in old:
            row.append(x)
            x = f[x]
        return row

    names = {}
    for a in ps:
        blue = run(a, h)
        if not blue:
            continue
        before = run(a, back)
        assert len(before) == len(blue)
        names[blue[-1]] = ("L", a)
        names[before[0]] = ("R", a)
        # Old p_a matched to w_b and q_b.
        q = prev[a]
        pre, post = run(q, back)[::-1], run(q, h)[::-1]
        for j, (i, e) in enumerate(zip(pre, post, strict=True), 1):
            names[i] = ("I", a, j)
            names[e] = ("E", a, j)
    d = {}
    match = {}
    blue_flip = {}
    for i in set(h) - old:
        j = h[i]
        while j in old:
            j = h[p[j]]
        d[i] = j
        match[i] = p[i] if role[i] in "pu" else prev[i]
        blue_flip[i] = p[p[i]] if role[i] in "wq" else i
    rotation = {i: blue_flip[j] for i, j in d.items()}
    big = next(c for c in cycles(rotation) if len(c) > 2)
    assert set(big) == set(names)
    start = next(
        j
        for j, t in enumerate(big)
        if names[t][0] == "E" and names[big[j - 1]][0] == "R"
    )
    raw = big[start:] + big[:start]
    labs = {
        t: k for k, t in enumerate([names[x][1] for x in raw if names[x][0] == "L"], 1)
    }
    clean = {x: (c, labs[t], *js) for x, (c, t, *js) in names.items()}
    links = {}
    for i in big:
        j = match[i]
        if j not in names:
            assert rotation[rotation[j]] == j
            j = match[rotation[j]]
        links[clean[i]] = clean[j]
    return [clean[x] for x in raw], links


def verify(order, mode, rng):
    m = len(order)
    d, arcs = diagram(m, order, mode)
    row = circle(d, order)
    assert nc(row, arcs)
    table, e = paths(d, arcs)
    line, p, roles, letters, pos = build(d, order, table, e)
    check_groups(line, p, letters, pos, d, table, mode)
    r = len(table) + 2 * m
    h = successor(line)
    assert len(line) == 4 * r
    assert len(list(cycles({i: p[h[i]] for i in line}))) == r + 1
    numbers = dict(zip(line, rng.sample(range(4 * r), 4 * r), strict=True))
    out = decode(
        {numbers[i]: numbers[h[i]] for i in line},
        {numbers[i]: numbers[p[i]] for i in line},
        {numbers[i]: roles[i] for i in line},
        {numbers[i] for i in line if len(i) == 2},
        numbers[line[0]],
    )
    assert out == (row, arcs)


def main():
    rng = Random(83989)
    for m in (2, 4, 6, 8, 10):
        keys = list(range(1, m + 1))
        verify(keys, 0, rng)
        verify(keys[::-1], 1, rng)
        for order in (keys, keys[::-1], rng.sample(keys, m)):
            verify(order, 2, rng)
    print(
        "Verified interleaving, both hook signs, free words, cycle counts and anonymous recovery."
    )


if __name__ == "__main__":
    main()
