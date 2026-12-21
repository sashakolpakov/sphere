"""Kernel recovery from a common set of transformations on partial Schreier tables."""

from collections import Counter
from functools import cache

from verify_hexagon_strips import diagram, flags


def canonical(values):
    ids = {}
    return tuple(ids.setdefault(i, len(ids)) for i in values)


def distinguish(table, marked):
    old = canonical(marked)
    while True:
        new = canonical((old[i], *(old[g[i]] for g in table)) for i in range(len(old)))
        if new == old:
            return old
        old = new


def partitions(n, prefix=()):
    if len(prefix) == n:
        yield prefix
    else:
        for i in range(max(prefix, default=-1) + 2):
            yield from partitions(n, prefix + (i,))


@cache
def stirling(n, k):
    if k == 0 or k > n:
        return int(n == k)
    return k * stirling(n - 1, k) + stirling(n - 1, k - 1)


def check_types(block, copies, automorphisms):
    size = len(block[0])
    tables = [tuple(j * size + t for j in range(copies) for t in g) for g in block]
    m = size * copies
    stats = Counter()
    for pi in partitions(m):
        if not all(len(set(pi[j : j + size])) == size for j in range(0, m, size)):
            continue
        if not all(canonical(pi[t] for t in g) == pi for g in tables):
            continue
        stats[len(set(pi)) // size] += 1
    expect = {
        k: stirling(copies, k) * automorphisms ** (copies - k)
        for k in range(1, copies + 1)
    }
    assert stats == expect
    print("orbits", expect)


def check_mark():
    # Three lifts per site. The transformations are many-to-one.
    for n in (2, 5, 13):
        pi = tuple(i % n for i in range(3 * n))
        shift = tuple((i + 1) % n for i in pi)
        swap = tuple((1 - i if i <= 1 else i) + n for i in pi)
        for y in range(n):
            assert distinguish([shift, swap], [i == y for i in pi]) == pi
        assert len(set(shift)) < len(pi)
        assert len(set(swap)) < len(pi)


def recover(total, partial, m, marks):
    parent = list(range(m))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def identify(x, y):
        parent[root(x)] = root(y)

    for i, j in marks:
        identify(i, j)
    supplied = [*(dict(enumerate(g)) for g in total), *partial]
    while True:
        before = canonical(root(i) for i in range(m))
        for arrows in supplied:
            for reverse in (False, True):
                reached = {}
                for x, y in arrows.items():
                    if reverse:
                        x, y = y, x
                    identify(y, reached.setdefault(root(x), y))
        after = canonical(root(i) for i in range(m))
        if after == before:
            break
    target = []
    for arrows in supplied:
        induced = {after[x]: after[y] for x, y in arrows.items()}
        assert len(induced) == len(set(after)) == len(set(induced.values()))
        assert all(after[y] == induced[after[x]] for x, y in arrows.items())
        target.append(tuple(induced[i] for i in range(len(induced))))
    return after, target


def check_mother(length):
    u, v = flags(*diagram(length))
    names = list(u)
    index = {x: i for i, x in enumerate(names)}
    n = len(names)
    a = tuple(i - i % 3 + (i + 1) % 3 for i in range(n))
    u, v = (tuple(index[g[x]] for x in names) for g in (u, v))
    assert all(v[a[v[a[i]]]] == i for i in range(n))
    # Two copies on the A4 factors. Retain only a spanning tree of
    # packet adjacencies in the second copy of the v table.
    known = dict(enumerate(v))
    seen = {0}
    todo = [0]
    for p in todo:
        for x in range(12 * p, 12 * p + 12):
            y = v[x]
            if y // 12 in seen:
                continue
            seen.add(y // 12)
            todo.append(y // 12)
            known[x + n], known[y + n] = y + n, x + n
    assert len(seen) * 12 == n
    full = [g + tuple(t + n for t in g) for g in (a, u)]
    kernel, target = recover(full, [known], 2 * n, [(0, n)])
    assert kernel == tuple(range(n)) * 2 and target == [a, u, v]
    # Complete every missing v using a representative on the first copy.
    ext = tuple(known.get(i, v[i % n]) for i in range(2 * n))
    assert distinguish([*full, ext], [j % n == 0 for j in range(2 * n)]) == kernel
    print("flags", n, "omitted arrows", 2 * n - len(known))


if __name__ == "__main__":
    check_mark()
    check_types([(1, 0)], 4, 2)
    check_types([(1, 2, 0)], 3, 3)
    check_types([(1, 2, 0), (1, 0, 2)], 3, 1)
    for t in (0, 1):
        check_mother(t)
