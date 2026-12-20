"""Check the shift-by-four transfer against the two native matching systems."""

from random import Random

from verify_fixed_noncrossing_mother import canonical, check_rotation, step, words


def compose(a, b):
    return [a[i] for i in b]


def inverse(a):
    p = [0] * len(a)
    for i, j in enumerate(a):
        p[j] = i
    return p


def cycles(a):
    unused = set(a)
    while unused:
        t = min(unused)
        orbit = []
        while t in unused:
            unused.remove(t)
            orbit.append(t)
            t = a[t]
        yield orbit


def count(a):
    return sum(1 for _ in cycles(a))


def orbits(a, b):
    unused = set(a)
    while unused:
        group = set()
        todo = [min(unused)]
        while todo:
            t = todo.pop()
            if t in unused:
                unused.remove(t)
                group.add(t)
                todo.extend((a[t], b[t]))
        yield group


def plane(a, b):
    defect = len(a) + 2 * len(list(orbits(a, b)))
    defect -= count(a) + count(b) + count(compose(inverse(a), b))
    assert defect >= 0 and defect % 2 == 0
    return not defect


def rank(rows):
    pivots = {}
    for row in rows:
        x = 0
        for t in row:
            x ^= 1 << (abs(t) - 1)
        while x:
            k = x.bit_length()
            if k not in pivots:
                pivots[k] = x
                break
            x ^= pivots[k]
    return len(pivots)


def pairing(n, rng, *, nc=False, opposite=False):
    seq = list(range(2 * n))
    if nc:
        order = []
        for i in range(n):
            j = rng.randrange(len(order) + 1)
            order[j:j] = [2 * i, 2 * i + 1]
        return [order.index(i ^ 1) for i in order]
    if opposite:
        odds = seq[1::2]
        rng.shuffle(odds)
        seq[1::2] = odds
    else:
        rng.shuffle(seq)
    return [seq[seq.index(i) ^ 1] for i in range(2 * n)]


def signed(d):
    n = len(d) // 2
    starts = [i for i in range(2 * n) if i < d[i]]
    if all((i - j) % 2 for i, j in enumerate(d)):
        starts = list(range(0, 2 * n, 2))
    out = [0] * (2 * n)
    for i, j in enumerate(starts, 1):
        out[j], out[d[j]] = i, -i
    return out


def compare(e, d, x):
    product = compose(e, d)
    starts = {min(g) for g in orbits(e, d)}
    return [[x[i] for i in cycle] for cycle in cycles(product) if cycle[0] in starts]


def normalized(rows):
    return sorted(canonical(w) for w in rows if w)


def check_native(f, d, g, expected):
    n = len(d) // 2
    data = []
    for offset, p in zip((n, 0, 2 * n, 3 * n), (f, d, g, f)):
        data.append([v + (offset if v > 0 else -offset) for v in signed(p)])
    c = [t for col in reversed(list(zip(*data))) for t in col]
    m = len(c)
    j = {}
    for i in range(m - 4):
        step(j, i, 2 * m - 1 - (i + 4))
    for first in (m - 4, 2 * m - 4):
        step(j, first, first + 1)
        step(j, first + 2, first + 3)
    check_rotation(c, j)
    first, second = words(c, j)
    killed = set()
    for _ in range(3 * n):
        pivots = [abs(w[0]) for w in first if len(w) == 1 and abs(w[0]) > n]
        assert pivots
        killed.add(pivots[0])
        first = [[t for t in w if abs(t) not in killed] for w in first]
    assert len(killed) == 3 * n
    second = [[t for t in w if abs(t) not in killed] for w in second]
    assert normalized(first) == normalized(expected[0])
    assert normalized(second) == normalized(expected[1] + expected[2])


def check(f, d, g):
    n = len(d) // 2
    u = list(range(1, 2 * n)) + [0]
    ud = compose(u, d)
    x = signed(d)
    faces = [[x[i] for i in cycle] for cycle in cycles(ud)]
    left, right = (compare(e, d, x) for e in (f, g))
    check_native(f, d, g, (faces, left, right))
    base = rank(faces)
    assert base == len(faces) - 1 and (n - base) % 2 == 0
    h = (n - base) // 2
    assert plane(compose(u, f), compose(u, g))
    for e, extra in ((f, left), (g, right)):
        ue = compose(u, e)
        assert count(ue) == n + 1
        growth = rank(faces + extra) - base
        assert growth == len(extra) + 1 - len(list(orbits(ue, ud)))
        assert growth <= h and (growth == h) == plane(ue, ud)
    full = rank(faces + left + right) == n
    bipartite = all((i - j) % 2 for i, j in enumerate(d))
    if full:
        assert plane(compose(u, f), ud) and plane(compose(u, g), ud)
        assert rank(faces + [list(range(1, n + 1))]) == base
        assert bipartite
    if bipartite:
        p, a, b = ([s // 2 for s in z[::2]] for z in (d, f, g))
        s = list(range(1, n)) + [0]
        positive = []
        for q in (p, compose(s, p), compose(inverse(a), p), compose(inverse(b), p)):
            positive += [[i + 1 for i in cycle] for cycle in cycles(q)]
        assert normalized(faces + left + right) == normalized(positive)
    return full, bipartite


def main():
    rng = Random(4293)
    total = full = positive = 0
    for n in (1, 2, 3, 4, 6, 8, 12, 17):
        for _ in range(12):
            f, g = pairing(n, rng, nc=True), pairing(n, rng, nc=True)
            for d in (
                pairing(n, rng),
                pairing(n, rng, opposite=True),
                pairing(n, rng, nc=True),
            ):
                ok, bipartite = check(f, d, g)
                full += ok
                positive += bipartite
                total += 1
    print(
        f"Verified {total} shifts, {full} full ranks, {positive} positive reductions."
    )


if __name__ == "__main__":
    main()
