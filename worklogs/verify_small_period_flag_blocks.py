"""Determine all small-period block quotients in the flag mother."""

from itertools import permutations


def mul(x, y):
    return tuple(x[z] for z in y)


def inv(x):
    return tuple(map(x.index, range(len(x))))


def order(x):
    a = x
    n = 1
    while a != tuple(range(len(x))):
        a = mul(a, x)
        n += 1
    return n


def closure(n, gens):
    gens = list(gens)
    todo = [tuple(range(n))]
    seen = set(todo)
    for a in todo:
        for b in gens:
            q = mul(a, b)
            if q not in seen:
                seen.add(q)
                todo.append(q)
    return seen


def modular(d):
    b = (1, 2, 0, 3, 4)
    n = (0, 0, 6, 12, 24, 60)[d]
    for t in permutations(range(5)):
        if order(t) != 2:
            continue
        p = mul(inv(b), t)
        if order(p) != d:
            continue
        g = closure(5, [b, t])
        assert len(g) == n
        return g, b, t, p
    raise AssertionError(d)


def stabilizers(g, b, t, p):
    k = closure(5, [p])
    visited = {frozenset(k)}
    todo = [k]
    for h in todo:
        if len(h) == len(g):
            continue
        yield h
        for x in sorted(g - h):
            hh = closure(5, [*h, x])
            if frozenset(hh) not in visited:
                visited.add(frozenset(hh))
                todo.append(hh)


def induced(g, b, t, p, k):
    reps = []
    where = {}
    for x in sorted(g):
        if x not in where:
            for y in k:
                where[mul(x, y)] = len(reps)
            reps.append(x)
    return [tuple(where[mul(q, s)] for s in reps) for q in [b, t, p]]


def invertors(p):
    n = len(p)
    q = inv(p)

    def search(h):
        if len(h) == n:
            yield tuple(map(h.get, range(n)))
            return
        i = next(j for j in range(n) if j not in h)
        for j in set(range(n)) - set(h):
            a = h.copy()
            u, v = i, j
            while True:
                if a.get(u, v) != v or a.get(v, u) != u:
                    break
                a[u], a[v] = v, u
                u, v = p[u], q[v]
                if u == i or v == j:
                    if u == i and v == j:
                        yield from search(a)
                    break

    return search({})


def modular_index(d):
    # Letters 1,2 act by b,p, respectively. Keep their inverses as well.
    trans = {}
    size = 1

    def link(i, s, j):
        assert trans.get((i, s), j) == j and trans.get((j, -s), i) == i
        trans[i, s] = j
        trans[j, -s] = i

    link(0, 2, 0)
    while True:
        old = len(trans)
        for i in range(size):
            for rel in [[1] * 3, [2] * d, [2, 1, 2, 1]]:
                j = k = i
                w = rel.copy()
                while w and (j, w[0]) in trans:
                    j = trans[j, w.pop(0)]
                while w and (k, -w[-1]) in trans:
                    k = trans[k, -w.pop()]
                if not w:
                    assert j == k
                elif len(w) == 1:
                    link(j, w[0], k)
        if old != len(trans):
            continue
        if len(trans) == 4 * size:
            return size
        i, s = next(
            (i, s) for i in range(size) for s in [1, -1, 2, -2] if (i, s) not in trans
        )
        link(i, s, size)
        size += 1
        assert size <= 12


def binary_rank_after_returns(a, b, t, p):
    n = len(a)
    pivots = {}

    def add(i, w):
        start = i
        s = 0
        for x in reversed(w):
            s ^= 1 << (3 * i + x)
            i = (a, b, t)[x][i]
        assert i == start
        while s:
            j = s.bit_length()
            if j in pivots:
                s ^= pivots[j]
            else:
                pivots[j] = s
                break

    for i in range(n):
        for w in [[0] * 3, [1] * 3, [0, 1] * 2, [2] * 2, [0, 2] * 2]:
            add(i, w)
        j = p[i]
        w = [1, 1, 2]
        while j != i:
            w += [1, 1, 2]
            j = p[j]
        add(i, w)
    return 2 * n + 1 - len(pivots)


def maps(source, target):
    n = len(source[0])

    def equiv(i):
        f = {0: i}
        todo = [0]
        for j in todo:
            for x, y in zip(source, target, strict=True):
                if x[j] in f and f[x[j]] != y[f[j]]:
                    return False
                if x[j] not in f:
                    todo.append(x[j])
                f[x[j]] = y[f[j]]
        assert len(f) == n
        return True

    return sum(equiv(i) for i in range(len(target[0])))


def check_twelve(a, h, c):
    assert len(closure(12, [a, h])) == 12
    assert len(closure(12, [a, c])) == 6
    assert all(len({r[i] for r in closure(12, [a, c])}) == 6 for i in range(12))
    p = mul(h, c)
    labels = {}
    for i in range(12):
        if i not in labels:
            v = len(labels) // 6 + 1
            for j in [i, a[i], a[a[i]]]:
                labels[j] = v
                labels[c[j]] = -v
    words = []
    seen = set()
    for i in range(12):
        if i in seen:
            continue
        row = []
        while i not in seen:
            seen.add(i)
            row.append(labels[i])
            i = p[i]
        words.append(row)
    assert sorted(map(len, words)) == [1, 1, 5, 5]
    assert [1] in words and [-1] in words
    for s in [2, -2]:
        v = [1, s, s, 1, -s]
        vi = [-x for x in reversed(v)]
        if all(
            any(w == z[k:] + z[:k] for z in [v, vi] for k in range(5))
            for w in words
            if len(w) == 5
        ):
            return
    raise AssertionError(words)


def solve(d):
    base = modular(d)
    assert len(base[0]) == modular_index(d) * d
    for k in stabilizers(*base):
        b, t, p = induced(*base, k)
        if order(p) != d:
            continue
        for h in invertors(p):
            a = mul(h, inv(b))
            if order(a) not in [1, 3]:
                continue
            assert order(mul(a, t)) <= 2
            yield (a, h, mul(a, t)), binary_rank_after_returns(a, b, t, p)


def main():
    rows = []
    for d in range(2, 6):
        counts = {}
        for table, r in solve(d):
            key = len(table[0]), r
            counts[key] = counts.get(key, 0) + 1
            if not r:
                check_twelve(*table)
                rows.append(table)
        print("Order", d, "has (index, binary rank) multiplicities", counts)
    a, h, c = rows[0]
    mirror = (inv(a), h, c)
    assert len(rows) == 2 and maps(rows[0], rows[1]) == 0
    assert (
        maps(rows[0], rows[0]) == maps(mirror, rows[1]) == maps(rows[1], rows[1]) == 2
    )
    for row in rows:
        assert sum(maps(row, q) for q, r in solve(5) if len(q[0]) == 6) == 1
    print("The two named charts are mirrors. Each has two automorphisms.")


if __name__ == "__main__":
    main()
