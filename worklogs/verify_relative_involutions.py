"""Verify the relative involutions, their forced pairs and the native group tests."""

from itertools import product


def compose(*perms):
    result = list(range(len(perms[0])))
    for p in reversed(perms):
        result = [p[i] for i in result]
    return result


def inverse(p):
    assert sorted(p) == list(range(len(p)))
    result = [None] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return result


def cycles(p):
    seen = set()
    for i in range(len(p)):
        if i in seen:
            continue
        c = []
        j = i
        while j not in seen:
            seen.add(j)
            c.append(j)
            j = p[j]
        assert j == i
        yield c


def components(*perms):
    seen = set()
    for i in range(len(perms[0])):
        if i in seen:
            continue
        orbit = [i]
        seen.add(i)
        for j in orbit:
            for p in perms:
                if p[j] not in seen:
                    orbit.append(p[j])
                    seen.add(p[j])
        yield orbit


def binary_rank(k, z):
    basis = {}
    for i, j in enumerate(k):
        row = (1 << i) ^ (1 << j) ^ (1 << z[i])
        while row:
            bit = row.bit_length()
            if bit not in basis:
                basis[bit] = row
                break
            row ^= basis[bit]
    return len(basis)


def reduce_word(word):
    stack = []
    for a in word:
        if stack and a == -stack[-1]:
            stack.pop()
        else:
            stack.append(a)
    while len(stack) >= 2 and stack[0] == -stack[-1]:
        stack = stack[1:-1]
    return stack


def check_group(k, z):
    """Only use free and cyclic reduction, unary pins and signed equalities."""
    rows = [[i + 1, j + 1, -z[i] - 1] for i, j in enumerate(k)]
    remaining = set(range(1, len(k) + 1))
    while remaining:
        rows = [reduce_word(w) for w in rows]
        row = next(
            (
                w
                for w in rows
                if len(w) == 1 or (len(w) == 2 and abs(w[0]) != abs(w[1]))
            ),
            None,
        )
        assert row is not None, (remaining, rows)
        x = row[0]
        replacement = -row[1] if len(row) == 2 else 0
        remaining.remove(abs(x))
        change = {x: replacement, -x: -replacement}
        rows = [[v for u in w if (v := change.get(u, u))] for w in rows if w is not row]
    assert not any(rows)


def recover(a, z, inner, outer, installed):
    """Use only the H masks and the initially supplied pairs."""
    n = len(z)
    zi = inverse(z)
    h = inner | outer
    values = dict(installed)

    def add(i, j):
        assert values.setdefault(i, j) == j
        assert values.setdefault(j, i) == i

    while True:
        before = len(values)
        for i in range(n):
            if i in values:
                add(a[i], a[values[i]])
            if i in inner:
                if z[i] in values:
                    add(i, zi[values[z[i]]])
                if i in values:
                    add(z[i], z[values[i]])
            elif i not in h and z[i] in values:
                ci = zi[values[z[i]]]
                add(z[a[i]], z[a[values[ci]]])
        if len(values) == before:
            break
    u = [int(i not in values) for i in range(n)]
    assert all(u[i] == (u[z[i]] ^ u[z[a[i]]]) for i in range(n))
    assert not any(u)
    return [values[i] for i in range(n)]


def check(a, z, pi, expected_counts):
    n = len(z)
    assert inverse(a) == a and inverse(pi) == pi
    q = compose(z, a)
    k = compose(q, pi)
    y = compose(q, q, inverse(z), inverse(q))
    c = compose(inverse(z), pi, z)
    assert inverse(y) == y and compose(a, c, a, c) == pi
    assert len(list(components(y, z))) == 1
    counts = [len(list(cycles(p))) for p in (y, z, compose(y, z))]
    assert sum(counts) == n + 2
    inner, outer = set(), set()
    h_paths = a_paths = circuits = 0
    for orbit in components(a, c):
        if pi[orbit[0]] == orbit[0]:
            assert all(pi[i] == i for i in orbit)
            continue
        assert all(pi[i] != i for i in orbit)
        if len(orbit) == 8:
            circuits += 1
        else:
            assert len(orbit) == 4
            ends = {i for i in orbit if c[i] == i}
            if ends:
                h_paths += 1
                assert len(ends) == 2
                outer.update(ends)
                inner.update(set(orbit) - ends)
            else:
                a_paths += 1
                assert sum(a[i] == i for i in orbit) == 2
    assert (h_paths, a_paths, circuits) == expected_counts
    assert all(pi[i] == c[i] for i in inner)
    assert outer == {a[i] for i in inner}
    for d in (q, k):
        assert compose(d, d) == compose(y, d, z)
        assert binary_rank(d, z) == n
        check_group(d, z)
    supplied = {i: j for i, j in enumerate(pi) if i not in inner | outer}
    assert recover(a, z, inner, outer, supplied) == pi
    return q, k, y, c, counts


def mixed(bits):
    m = len(bits)
    a, z, pi = [], [], []
    for j, active in enumerate(bits):
        base = 10 * j
        a.extend(base + x for x in [1, 0, 3, 2, 4, 6, 5, 7, 8, 9])
        z.extend(base + x for x in [8, 5, 6, 9, 3, 0, 2, 1, 7, 4])
        z[base] = 10 * ((j + 1) % m) + 8
        switch = [3, 2, 1, 0, 7, 6, 5, 4, 8, 9] if active else range(10)
        pi.extend(base + x for x in switch)
    q, k, y, c, counts = check(a, z, pi, (sum(bits), sum(bits), 0))
    assert counts == [7 * m, 2 * m + 1, m + 1]
    for j, active in enumerate(bits):
        block = slice(10 * j, 10 * j + 10)
        expected_y = [10 * j + x for x in [4, 1, 7, 3, 0, 9, 6, 2, 8, 5]]
        expected_y[2] = 10 * ((j + 1) % m) + 7
        expected_y[7] = 10 * ((j - 1) % m) + 2
        assert y[block] == expected_y
        expected = [0, 2, 1, 3, 5, 4, 7, 6, 9, 8] if active else list(range(10))
        assert [x - 10 * j for x in c[block]] == expected
    return tuple(q), tuple(y), tuple(z), tuple(k)


def main():
    for m in range(1, 7):
        outputs = [mixed(bits) for bits in product((0, 1), repeat=m)]
        assert len({row[:3] for row in outputs}) == 1
        assert len({row[3] for row in outputs}) == 2**m
    q, k, y, c, _ = check(
        [1, 0, 3, 2, 5, 4, 7, 6],
        [2, 4, 0, 7, 3, 5, 1, 6],
        [4, 5, 6, 7, 0, 1, 2, 3],
        (0, 0, 1),
    )
    assert q == [4, 2, 7, 0, 5, 3, 6, 1]
    assert k == [5, 3, 6, 1, 4, 2, 7, 0]
    assert y == [3, 4, 6, 0, 1, 7, 2, 5]
    assert c == [7, 2, 1, 4, 3, 6, 5, 0]
    print(
        "Verified all independent switches through six copies and the eight-site circuit."
    )


if __name__ == "__main__":
    main()
