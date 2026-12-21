"""Check the mixed labels, determinant and rank parameters for arbitrary roots."""

from math import gcd
from random import Random

from verify_ternary_cubic import cycles, inv, mul, perm


def size(p):
    return len(list(cycles(p)))


def orbits(*moves):
    todo = set(range(len(moves[0])))
    result = []
    while todo:
        u = todo.pop()
        row = [u]
        for i in row:
            for p in moves:
                if p[i] in todo:
                    todo.remove(p[i])
                    row.append(p[i])
        result.append(row)
    return result


def reduce(*words):
    answer = []
    for w in words:
        for c in w:
            if answer and answer[-1] == -c:
                answer.pop()
            else:
                answer.append(c)
    return tuple(answer)


def inverse(w):
    return tuple(-c for c in reversed(w))


def compose(b, a):
    p, v = b
    q, w = a
    return mul(p, q), tuple(reduce(w[i], v[j]) for i, j in enumerate(q))


def reverse(a):
    p, w = a
    q = inv(p)
    return q, tuple(inverse(w[i]) for i in q)


def lift(x, v, d):
    w, target = [], []
    for i in range(len(x)):
        t = i
        word = ()
        for _ in range(d[i]):
            word = reduce(word, v[t])
            t = x[t]
        target.append(t)
        w.append(word)
    return tuple(target), tuple(w)


def det(a):
    if not a:
        return 1
    n = len(a)
    old = 1
    a = [row.copy() for row in a]
    for j in range(n - 1):
        if not a[j][j]:
            v = next((i for i in range(j + 1, n) if a[i][j]), None)
            if v is None:
                return 0
            a[j], a[v] = a[v], a[j]
        pivot = a[j][j]
        for h in range(j + 1, n):
            for i in range(j + 1, n):
                z = pivot * a[h][i] - a[h][j] * a[j][i]
                assert z % old == 0
                a[h][i] = z // old
        old = pivot
    return abs(a[-1][-1])


def independent(matrix, n):
    pivots = {}
    for row in matrix:
        v = sum((a % 2) << i for i, a in enumerate(row))
        while v:
            i = v.bit_length()
            if i in pivots:
                v ^= pivots[i]
            else:
                pivots[i] = v
                break
    return len(pivots) == n


def window(h, x, d):
    j = inv(x)
    rows = []
    for i, k in enumerate(d):
        v = []
        for _ in range(k):
            v += h[i]
            i = j[i]
        rows.append(tuple(v))
    return tuple(rows)


def trial(x, y, d, chosen, rng):
    n = len(x)
    names = list(range(n))
    unit = tuple(names)
    h = tuple((i + 1,) for i in names)
    u = window(h, x, d)
    f = tuple(inverse(h[i]) for i in x)
    a = lift(x, f, [v - 1 for v in d])
    A = (x, f)
    b = (y, h)
    B = compose(reverse(b), (unit, u))
    assert compose(a, A) == compose(A, a)
    r = a[0]
    w = mul(r, x)
    p = mul(r, inv(y))
    q = mul(y, x)
    assert mul(p, q) == w
    P = compose(b, compose(B, compose(a, reverse(b))))
    Q = compose(b, A)
    assert P == (p, ((),) * n) and Q == (q, ((),) * n)
    assert compose(b, B) == (unit, u)
    # Commutator labels transport each u around the corresponding y orbit.
    assert compose(B, b) == (
        unit,
        tuple(reduce(h[i], u[y[i]], inverse(h[i])) for i in names),
    )
    for i in names:
        assert reduce(u[i], h[inv(w)[i]]) == reduce(h[i], u[inv(x)[i]])
    rows = [[row.count(i + 1) for i in names] for row in u]
    basis = []
    for c in cycles(x):
        k = d[c[0]]
        assert len(c) % k == 0 and all(d[i] == k for i in c)
        for j in range(1, k):
            basis.append([int(i in c[j::k]) - int(i in c[::k]) for i in names])
    assert len(basis) == size(w) - size(x)
    assert all(
        sum(a * b for a, b in zip(row, col, strict=True)) == 0
        for row in rows
        for col in basis
    )
    all_y = list(cycles(y))
    l = len(chosen)
    active = [all_y[i] for i in chosen]
    incidence = [[sum(col[i] for i in c) for col in basis] for c in active]
    t = [rng.randrange(-5, 6) for _ in chosen]
    square = [row + [-int(i in c) for c in active] for i, row in enumerate(rows)]
    for j, c in enumerate(active):
        square.append(
            [int(i in c) for i in names] + [-v * int(i == j) for i, v in enumerate(t)]
        )
    determinant = det(square)
    if l == len(basis):
        assert determinant == det(incidence) ** 2
    elif l < len(basis):
        assert not determinant
    elif (
        size(p) == 1
        and size(p) + size(q) + size(w) == n + 2
        and l == len(basis) + 1
        and l == len(all_y)
    ):
        # On the one-dimensional surplus, a common r has diagonal
        # coefficient sum |C|/d_C minus the sum of the prescribed powers.
        assert determinant == det(incidence[1:]) ** 2 * abs(
            sum(len(c) // d[c[0]] for c in cycles(x)) - sum(t)
        )
    if len(orbits(p, q)) > 1 or size(p) + size(q) + size(w) != n + 2:
        return
    if not independent(incidence, len(basis)):
        return
    k = size(x) + size(y) - size(w)
    o = len(orbits(r, y))
    assert o <= k <= size(p) and k - o <= size(q) - 1
    assert size(r) == sum(gcd(d[c[0]] - 1, len(c)) for c in cycles(x))
    delta = size(r) - size(x)
    assert delta >= o - 1
    assert n + 2 * o - size(r) - size(y) - size(p) == size(q) + 2 * o - 2 - k - delta
    if l == len(basis) and peel(x, w, active):
        assert determinant == 1
    registration(x, y, d, w, p, q, active, rng)
    return determinant


def peel(x, w, active):
    groups = [[set(a) for a in cycles(w) if a[0] in c] for c in cycles(x)]
    remaining = [set(c) for c in active]
    while remaining:
        used = set.union(*remaining)
        for orbit in groups:
            if all(used & c for c in orbit):
                continue
            exposed = next((c & used for c in orbit if len(c & used) == 1), None)
            if exposed:
                remaining.remove(next(row for row in remaining if row & exposed))
                break
        else:
            return False
    return True


def slot_components(w, edges):
    around = [{j} for j in w]
    for i, j in enumerate(w):
        around[i].add(j)
        around[j].add(i)
    for i, j in edges.items():
        around[i].add(j)
        around[j].add(i)
    groups = []
    remaining = set(range(len(w)))
    while remaining:
        start = min(remaining)
        remaining.remove(start)
        group = [start]
        for i in group:
            for j in around[i]:
                if j in remaining:
                    remaining.remove(j)
                    group.append(j)
        groups.append(group)
    return groups


def inactive_graph(p, q, unused):
    names_p = {i: j for j, c in enumerate(cycles(p)) for i in c}
    names_q = {i: j + size(p) for j, c in enumerate(cycles(q)) for i in c}
    count = size(p) + size(q)
    lookup = {i: i for i in range(count)}
    for i in unused:
        a, b = lookup[names_p[i]], lookup[names_q[i]]
        lookup = {j: a if u == b else u for j, u in lookup.items()}
    return len(set(lookup.values())), len({lookup[j] for j in range(size(p))})


def registration(x, y, d, w, p, q, active, rng):
    n = len(x)
    labels = [i for c in active for i in c]
    rng.shuffle(labels)
    a = len(labels)
    used = set(labels)
    others = set(range(n)) - used
    m, components = inactive_graph(p, q, others)
    arrows = {i: inv(q)[i] for i in labels}
    groups = slot_components(w, arrows)
    assert a == size(w) - len(groups) + m - 1
    # Preserve the components even before applying the inactivity criterion.
    assert all(set(map(x.__getitem__, g)) == set(g) for g in groups)
    # Abstract chart. The list labels will be used only for root images
    # and to compare the recovered permutation with the input.
    t = []
    u = []
    gaps = []
    divisors = []
    for i in labels:
        v = x[i]
        gap = 1
        while v not in used:
            v = x[v]
            gap += 1
        t.append(labels.index(v))
        u.append(labels.index(y[i]))
        gaps.append(gap)
        divisors.append(d[i])
    empty = []
    for c in cycles(x):
        if used.isdisjoint(c):
            assert d[c[0]] == 1
            empty.append(len(c))
    assert len(orbits(t, u)) + len(empty) == len(groups)
    if others and components == 1:
        full = [c for c in cycles(q) if set(c) <= used]
        assert m == len(full) + 1 and len(active) + size(x) == size(w)
        assert size(mul(u, t)) == len(full) + len(orbits(t, u))
        assert size(t) + size(u) + size(mul(u, t)) == a + 2 * len(orbits(t, u))
    # Restore the anonymous X from T and the gaps.
    restored = [None] * a
    for i, gap in enumerate(gaps):
        v = i
        for step in range(1, gap):
            restored[v] = len(restored)
            v = restored[v]
            restored.append(None)
            divisors.append(divisors[i])
            labels.append(x[labels[-1 if step > 1 else i]])
        restored[v] = t[i]
    for length in empty:
        j = len(restored)
        restored.extend(range(j + 1, j + length))
        restored.append(j)
        divisors.extend([1] * length)
    for c in cycles(x):
        if used.isdisjoint(c):
            labels.extend(c)
    assert sorted(labels) == list(range(n))
    rw = lift(restored, [()] * n, divisors)[0]
    edge = {i: inv(restored)[inv(u)[i]] for i in range(a)}
    back = {j: i for i, j in edge.items()}
    other = {j: i for i, j in arrows.items()}
    pos = {}
    gcode = slot_components(rw, edge)
    # Component order is an encoding convention. Only its root slot image is sent.
    by_origin = {min(labels[i] for i in g): g for g in gcode}
    for g in groups:
        record = by_origin[min(g)]
        start = min(record)
        pos[start] = labels[start]
        queue = [start]
        for i in queue:
            j = pos[i]
            for one, two in ((rw, w), (edge, arrows), (back, other)):
                if isinstance(one, dict) and i not in one:
                    assert j not in two
                    continue
                if one[i] not in pos:
                    pos[one[i]] = two[j]
                    queue.append(one[i])
                assert pos[one[i]] == two[j]
        assert set(queue) == set(record)
    assert all(pos[i] == labels[i] for i in range(n))
    assert all(pos[restored[i]] == x[pos[i]] for i in range(n))
    assert mul(q, inv(x)) == y


def main():
    rng = Random(72918)
    x = (6, 5, 0, 1, 3, 7, 4, 2)
    y = (0, 4, 6, 3, 1, 7, 2, 5)
    d = [4] * 8
    w = mul(x, x, x, x)
    assert not peel(x, w, [(0,), (2, 6), (5, 7)])
    assert trial(x, y, d, [0, 2, 4], rng) == 1
    for n in range(1, 18):
        q = perm(n, tuple(range(n)))
        # Prefixes split into rotations on intervals of unequal lengths.
        for end in range(1, n + 1):
            x = perm(n, tuple(range(end)), tuple(range(end, n)))
            y = mul(q, inv(x))
            d = [end] * end + [n - end] * (n - end)
            m = size(y)
            assert trial(x, y, d, list(range(1, m)), rng) == 1
            trial(x, y, d, list(range(m)), rng)
        for _ in range(30):
            x = tuple(rng.sample(range(n), n))
            y = tuple(rng.sample(range(n), n))
            d = [1] * n
            for c in cycles(x):
                div = rng.choice([i for i in range(1, len(c) + 1) if len(c) % i == 0])
                for i in c:
                    d[i] = div
            l = min(size(y), size(lift(x, [()] * n, d)[0]) - size(x))
            trial(x, y, d, rng.sample(range(size(y)), l), rng)
    print("Higher roots checked with mixed divisors and signed cycle powers.")


if __name__ == "__main__":
    main()
