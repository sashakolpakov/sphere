"""Deterministic checks for five-occurrences-and-the-fourth-power-clock.md.

Run python3 -B worklogs/verify_quartic_clock.py from the repository root.
"""

from random import Random

from verify_empty_three_cycle_variation import components, cycles, determinant, inv, mul


def perm(domain, rng):
    return dict(zip(domain, rng.sample(list(domain), len(domain)), strict=True))


def reverse(word):
    return tuple(-x for x in reversed(word))


def reduce_word(word):
    stack = []
    for x in word:
        if stack and stack[-1] == -x:
            stack.pop()
        elif x:
            stack.append(x)
    return tuple(stack)


def quartic(s, z, y, a):
    """Trace the actual ports, including a possible failure to close."""
    si, ai = inv(s), inv(a)
    aa = mul(a, a)
    k = len(a)
    v, t, rho, letters = {}, {}, {}, {}

    def link(mapping, u, w):
        assert u != w and u not in mapping and w not in mapping
        mapping[u], mapping[w] = w, u

    def pair(x, i, w, j, ports, label):
        for r, h in enumerate(ports, 1):
            u, u2 = (x, i, r), (w, j, h)
            link(t, u, u2)
            letters[u], letters[u2] = label, -label

    for i in a:
        link(v, ("E", i, 2), ("O", i, 1))
        link(v, ("O", i, 2), ("E", s[i], 1))
        link(v, ("E", i, 3), ("U", i, 1))
        link(v, ("U", i, 2), ("O", z[i], 3))
        link(v, ("U", i, 3), ("W", i, 1))
        link(v, ("W", i, 2), ("W", y[i], 3))
        pair("E", i, "U", a[i], (2, 1, 3), i + 1)
        pair("W", aa[i], "O", i, (1, 3, 2), k + i + 1)
    heads = set()
    for x, i, r in v:
        u = x, i, r
        rho[u] = x, i, r % 3 + 1
        if x == "E" or (x == "O" and r == 3) or (x == "W" and r != 2):
            heads.add(u)
    assert all(t[u] not in heads and v[u] not in heads for u in heads)
    assert mul(t, rho, t) == inv(rho)
    assert len(components(v, rho)) == len(components(s, z, y))
    assert len(cycles(mul(v, rho))) == sum(
        len(cycles(p)) for p in (s, z, y, mul(y, inv(z), si))
    )
    vt = mul(v, t)
    closed = mul(y, aa, z, a, s) == aa
    assert all(len(row) == 3 for row in cycles(vt)) == closed
    if not closed:
        return None

    def read(start):
        return letters[start], letters[vt[start]], letters[vt[vt[start]]]

    def expansion(x):
        if abs(x) <= k:
            return (x,)
        i = abs(x) - k - 1
        word = (-a[i] - 1, -i - 1)
        return word if x > 0 else reverse(word)

    rows = {}
    for i in a:
        first = read(("E", i, 3))
        assert first == (i + 1, k + ai[i] + 1, ai[i] + 1)
        assert not reduce_word(sum((expansion(x) for x in first), ()))
        second = read(("E", i, 1))
        rows[i] = sum((expansion(x) for x in second), ())
        j = z[a[i]]
        assert rows[i] == (i + 1, j + 1, a[j] + 1, -a[si[i]] - 1, -si[i] - 1)
    return rows


def return_tree(s, q):
    """Check complementary trees in the three cycle systems on a plane pair."""
    if len(components(s, q)) > 1:
        return False
    alternating = mul(q, s)
    if sum(len(cycles(x)) for x in (s, q, alternating)) != len(s) + 2:
        return False
    seen = {0}
    todo = [0]
    tree = set()
    for i in todo:
        for j, x in enumerate((s, q)):
            if x[i] not in seen:
                seen.add(x[i])
                todo.append(x[i])
                tree.add((j, i))
    assert len(tree) == len(s) - 1
    edges = []
    for j, x in enumerate((s, q)):
        for row in cycles(x):
            edges.append({(j, i) for i in row} - tree)
    for row in cycles(alternating):
        edges.append(({(0, i) for i in row} | {(1, s[i]) for i in row}) - tree)
    for _ in range(len(s) + 1):
        witness = next(r for r in edges if len(r) == 1)
        label = next(iter(witness))
        assert sum(label in r for r in edges) == 2
        for r in edges:
            r.discard(label)
    assert not any(edges)
    return True


def free_mother(q, w):
    p = mul(w, q, inv(w))
    a = mul(q, p)
    s = mul(w, p, q, p)
    u = mul(w, q)
    wu = mul(w, u)
    assert mul(wu, inv(w), inv(w), u, u, u, inv(wu)) == s
    assert mul(w, u, q, inv(u), q, u, inv(w)) == s
    assert (mul(s, p) == mul(p, s)) == (mul(p, q, p) == mul(q, p, q))
    assert w == mul(s, inv(mul(p, q, p)))
    rows = quartic(s, mul(inv(s), inv(q)), inv(q), a)
    assert rows is not None
    k = mul(inv(s), p, s)

    def traverse(i):
        """Read the five w letters in w² q w^-1 q w q w^-1."""
        word = []
        for step in (-1, 0, 1, 0, -1, 0, 1, 1):
            if step == -1:
                word.append(i + 1)
                i = inv(w)[i]
            elif step == 1:
                i = w[i]
                word.append(-i - 1)
            else:
                i = q[i]
        return i, tuple(word)

    for j in q:
        i = s[j]
        assert traverse(j) == (i, (j + 1, -p[j] - 1, a[j] + 1, -p[a[j]] - 1, -i - 1))
        # X_i U_{Kj} U_j^-1 with U_j = X_j X_{Aj}.
        assert rows[i] == (i + 1, k[j] + 1, a[k[j]] + 1, -a[j] - 1, -j - 1)
    return return_tree(s, q)


def clock(s, q, p):
    a = mul(q, p)
    k = mul(inv(s), p, s)
    assert k == mul(q, a, a, a, a) == mul(p, a, a, a)
    rows = quartic(s, mul(inv(s), q), q, a)
    assert rows is not None
    reps = [i for i in p if i < p[i]]
    label = {i: 0 for i in p}
    for i, j in enumerate(reps, 1):
        label[j], label[p[j]] = i, -i

    def letter(x):
        return label[x - 1] if x > 0 else -label[-x - 1]

    reduced = {}
    for i in p:
        right = (label[i], label[a[i]], label[a[a[i]]], label[a[a[a[i]]]])
        word = reduce_word((label[s[i]],) + reverse(right))
        assert word == reduce_word(tuple(map(letter, rows[s[i]])))
        if k[i] == i:
            assert not word and p[s[i]] == s[i]
        if i < k[i]:
            reduced[i] = word
    assert len(reduced) == len(reps)
    return reduced, label


def determinant_test(s, q, p):
    rows, label = clock(s, q, p)
    a = mul(q, p)
    lengths = {i: len(row) for row in cycles(a) for i in row}
    assert set(lengths.values()) <= {3, 5}
    tau = {i: s[i] if lengths[i] == 3 else s[q[i]] for i in p}
    assert mul(tau, p) == mul(p, tau)
    n = len(rows)

    def coordinates(word):
        return [word.count(x) - word.count(-x) for x in range(1, n + 1)]

    delta = abs(determinant([coordinates(row) for row in rows.values()])) if n else 1
    cols = []
    for row in cycles(a):
        if p[row[0]] in row:
            assert not reduce_word(tuple(label[i] for i in row))
        elif min(row) < min(p[i] for i in row):
            cols.append(coordinates([label[i] for i in row]))
    b = len(cols)
    f = 0
    incidence = []
    for row in cycles(tau):
        if p[row[0]] == row[0]:
            continue
        if p[row[0]] in row:
            f += 1
        elif min(row) < min(p[i] for i in row):
            fixed = coordinates([label[i] for i in row])
            incidence.append([sum(x * y for x, y in zip(fixed, col)) for col in cols])
    h = len(incidence)
    gram = [[sum(x * y for x, y in zip(r, t)) for t in incidence] for r in incidence]
    volume = determinant(gram) if gram else 1
    if delta:
        assert h <= b and volume > 0
        base = 5 if all(sum(x * x for x in col) == 3 for col in cols) else 3
        assert delta * 2 ** (b - h) >= 2**f * volume * base ** (b - h)
    if h == b:
        assert delta == 2**f * volume
    return delta, b - h, f


def packet_fixture(widths, rng):
    """Prescribe periods, build P and Q, choose a random signed commutant."""
    p, q, short = {}, {}, set()
    for m, path in widths:
        start = len(p)
        if path:
            for i in range(m):
                p[start + i] = start + (-i) % m
                q[start + i] = start + (1 - i) % m
        else:
            for i in range(m):
                u, w = start + i, start + m + i
                p[u], p[w] = w, u
                q[w], q[start + (i + 1) % m] = start + (i + 1) % m, w
        if m == 3:
            short.update(range(start, len(p)))
    tau = perm([i for i in p if i == p[i]], rng)
    for i, j in perm([i for i in p if i < p[i]], rng).items():
        if rng.randrange(2):
            j = p[j]
        tau[i], tau[p[i]] = j, p[j]
    s = {i: tau[i] if i in short else tau[q[i]] for i in p}
    return s, q, p


def main():
    # A passing six-name packet. Number L_i by i and R_i by i+3.
    p = {0: 3, 3: 0, 1: 4, 4: 1, 2: 5, 5: 2}
    q = {0: 5, 5: 0, 1: 3, 3: 1, 2: 4, 4: 2}
    s = {0: 4, 3: 1, 1: 5, 4: 2, 2: 0, 5: 3}
    assert len(components(s, q)) == 1
    assert [len(cycles(x)) for x in (s, q, mul(s, q))] == [2, 3, 3]
    assert free_mother(q, mul(s, inv(mul(p, q, p))))
    assert determinant_test(s, q, p) == (1, 0, 0)
    assert clock(s, q, p)[0] == {
        0: (-2, -1, -3, -2, -1),
        1: (-3, -2, -1, -3, -2),
        2: (1, -3, -2, -1, -3),
    }

    rng = Random(461)
    for size in range(1, 16):
        sites = range(size)
        full = {i: (i + 1) % size for i in sites}
        assert free_mother(full, inv(mul(full, full, full)))
        for _ in range(10):
            s, y, a = (perm(sites, rng) for _ in range(3))
            free_mother(y, a)
            aa = mul(a, a)
            z = mul(inv(aa), inv(y), aa, inv(s), inv(a))
            assert quartic(s, z, y, a) is not None
            quartic(s, perm(sites, rng), y, a)
            order = rng.sample(list(sites), size)
            q = {i: i for i in sites}
            for i in range(0, size - 1, 2):
                u, w = order[i : i + 2]
                q[u], q[w] = w, u
            p = mul(y, q, inv(y))
            a = mul(q, p)
            clock(mul(y, a, a), q, p)

    outcomes = set()
    for _ in range(400):
        widths = [
            (rng.choice((3, 5)), rng.randrange(3) == 0)
            for _ in range(rng.randint(1, 4))
        ]
        delta, residual, f = determinant_test(*packet_fixture(widths, rng))
        outcomes.add((delta > 0, residual > 0, f > 0))
    assert (True, True, True) in outcomes and (True, False, False) in outcomes
    assert any(not nonsingular for nonsingular, _, _ in outcomes)
    print("Quartic port, clock and determinant checks passed.")


if __name__ == "__main__":
    main()
