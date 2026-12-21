"""Check the two-image binary test on involutions."""


def compose(*perms):
    ans = perms[-1]
    for p in reversed(perms[:-1]):
        ans = tuple(p[j] for j in ans)
    return ans


def inverse(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def orbits(*perms):
    todo = set(range(len(perms[0])))
    out = []
    while todo:
        group = [todo.pop()]
        for i in group:
            for p in perms:
                if p[i] in todo:
                    todo.remove(p[i])
                    group.append(p[i])
        out.append(group)
    return out


def involutions(n):
    a = list(range(n))

    def emit(first):
        while first < n and a[first] != first:
            first += 1
        if first == n:
            yield tuple(a)
            return
        yield from emit(first + 1)
        for j in range(first + 1, n):
            if a[j] == j:
                a[first], a[j] = j, first
                yield from emit(first + 1)
                a[first], a[j] = first, j

    yield from emit(0)


def full(n, rows, p):
    basis = {}
    for terms in rows:
        row = [0] * n
        for sign, j in terms:
            row[j] = (row[j] + sign) % p
        for i in range(n):
            if not row[i]:
                continue
            if i not in basis:
                inv = pow(row[i], -1, p)
                basis[i] = [x * inv % p for x in row]
                break
            row = [(x - row[i] * y) % p for x, y in zip(row, basis[i], strict=True)]
    return len(basis) == n


def formulas(a, d, q, r):
    x = compose(inverse(d), a, d)
    y = compose(d, a)
    orig, reduced = [], []
    for i in range(len(d)):
        orig.extend((((1, i), (1, d[i]), (-1, x[i])), ((1, x[i]), (-1, y[i]))))
        if a[i] == i:
            reduced.append(((1, i),))
        reduced.extend(
            (
                ((1, i), (-1, q[i])),
                ((1, i), (1, a[i])),
                ((1, i), (1, r[i]), (1, r[r[i]])),
            )
        )
    return orig, reduced


def symmetric_three(z, rows):
    return all(all(apply_word(z, row, i) == i for i in range(3)) for row in rows)


def apply_word(z, row, i):
    for sign, j in reversed(row):
        val = z[j]
        i = val[i] if sign > 0 else val.index(i)
    return i


def check(a, d, counts):
    from itertools import permutations, product

    n = len(a)
    q = compose(inverse(d), a, d, a, inverse(d))
    r = compose(d, q)
    r3 = compose(r, r, r)
    assert compose(a, r, a) == inverse(r)
    assert compose(a, inverse(q), a, q) == r3
    orig, red = formulas(a, d, q, r)
    if n <= 5:
        for z in product(tuple(permutations(range(3))), repeat=n):
            assert symmetric_three(z, orig) == symmetric_three(z, red)
    counts[0] += 1
    if len(orbits(a)) + len(orbits(q)) != n + 1:
        return
    counts[1] += 1
    binary, ternary = [full(n, orig, p) for p in (2, 3)]
    assert [binary, ternary] == [full(n, red, p) for p in (2, 3)]
    comps = orbits(a, q)
    f = sum(i == j for i, j in enumerate(a))
    even = orbits(q, compose(a, q, a))
    g = len(even) - len(comps)
    path = []
    circ = []
    joins = []
    component = {i: j for j, c in enumerate(comps) for i in c}
    for part in orbits(a, r):
        if any(a[i] == i or a[r[i]] == i for i in part):
            path.append(part)
        else:
            circ.append(part)
        local = [u for u in orbits(a, r3) if u[0] in part]
        if len(local) >= 2:
            joins.append([component[u[0]] for u in local])
    k = len(circ)
    assert len(path) == f
    t = sum(len(c) % 3 == 0 for c in path)
    s = sum(len(c) % 6 == 0 for c in circ)
    o = len(comps)
    assert len(orbits(r3)) == f + 2 * k + 2 * t + 4 * s
    assert t + 2 * s == sum(len(row) - 1 for row in joins)
    assert o - 1 <= t + 2 * s <= o + g - 1 - k
    if not ternary:
        return
    counts[2] += 1
    assert s == k == g and o == 1 + t + 2 * s
    assert all(len(set(row)) == len(row) for row in joins)
    pinned = {component[i] for i in range(n) if a[i] == i}
    left = set(range(o)) - pinned
    rows = [set(row) for row in joins if len(row) == 3]
    while True:
        pivots = [next(iter(row & left)) for row in rows if len(row & left) == 1]
        if not pivots:
            break
        left.difference_update(pivots)
    assert binary == (not left)
    if binary:
        counts[3] += 1
        counts[4] += bool(s)
        assert len(pinned) == o - g and f


def main():
    counts = [0] * 5
    for n in range(1, 11):
        d = tuple((i + 1) % n for i in range(n))
        for a in involutions(n):
            check(a, d, counts)
    print("All, numerical, ternary, both ranks, both with circuits", counts)
    a = (1, 0, 10, 15, 11, 5, 13, 12, 14, 16, 2, 4, 7, 6, 8, 3, 9, 17)
    d = tuple((i + 1) % len(a) for i in range(len(a)))
    sample = [0] * 5
    check(a, d, sample)
    assert sample == [1] * 5
    print("The 18-site example passes with a circuit.")


if __name__ == "__main__":
    main()
