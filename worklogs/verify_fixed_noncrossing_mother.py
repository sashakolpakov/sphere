"""One matching across blocks, one noncrossing matching and two types of returns."""

from itertools import chain
from random import Random

from verify_global_involution_identity import transfer
from verify_one_walk_free_group import inverse, mul
from verify_prefix_path_swaps import follow, tree_marks
from verify_two_block_free_identity import inserted


def step(m, a, b):
    assert a not in m and b not in m
    m[a] = b
    m[b] = a


def relations(I, J, letter):
    rows = []
    left = set(I)
    ends = left.difference(J)
    while left:
        t = min(ends.intersection(left) or left)
        x = t
        w = []
        while True:
            y = I[x]
            w.append(letter[x])
            left.remove(x)
            left.remove(y)
            if y not in J:
                break
            x = J[y]
            if x == t:
                rows.append(w)
                break
    return rows


def cycles(p):
    unseen = set(p)
    c = 0
    while unseen:
        i = next(iter(unseen))
        while i in unseen:
            unseen.remove(i)
            i = p[i]
        c += 1
    return c


def words(c, J):
    d = len(c)
    a = {}
    b = {}
    m = {}
    letter = {}
    for i, k in enumerate(c):
        j = c.index(-k)
        step(a, i, 2 * d - 1 - j)
        if i < j:
            step(b, 2 * i, 2 * j)
            step(b, 2 * i + 1, 2 * j + 1)
        if i:
            step(m, 2 * i - 1, 2 * i)
        letter[i] = k
        letter[2 * d - 1 - i] = k
    rows = relations(a, J, letter)
    paths = relations(b, m, {i: c[i // 2] for i in b})
    return rows, paths


def check_rotation(c, J):
    d = len(c)
    # Slots L,T,R,B plus two one-slot ends.
    a = {}
    r = {}

    def top(i):
        return 4 * i + 1 if i < d else 4 * (2 * d - 1 - i) + 3

    for i in range(d):
        for h in range(4):
            r[4 * i + h] = 4 * i + (h + 1) % 4
        if i:
            step(a, 4 * i - 2, 4 * i)
    for i, j in J.items():
        if i < j:
            step(a, top(i), top(j))
    step(a, 0, 4 * d)
    step(a, 4 * d - 2, 4 * d + 1)
    r[4 * d] = 4 * d
    r[4 * d + 1] = 4 * d + 1
    assert cycles(r) + cycles(a) + cycles({i: r[a[i]] for i in r}) == len(r) + 2
    i = 4 * d
    order = []
    while a[i] < 4 * d:
        j = a[i]
        order.append(j // 4)
        i = r[r[j]]
    assert order == list(range(d))
    assert a[i] == 4 * d + 1


def simplify(rows):
    out = []
    for w in rows:
        v = mul(w)
        while len(v) > 1 and v[0] == -v[-1]:
            v = v[1:-1]
        if v:
            out.append(v)
    return sorted(out, key=len)


def eliminate(rows, n):
    rows = simplify(rows)
    for _ in range(n):
        for row in rows:
            single = [a for a in row if row.count(a) + row.count(-a) == 1]
            if single:
                break
        else:
            return False
        k = single[0]
        j = row.index(k)
        v = inverse(row[j + 1 :] + row[:j])
        sub = {k: v, -k: inverse(v)}
        rows = simplify(
            [list(chain.from_iterable(sub.get(t, [t]) for t in w)) for w in rows]
        )
    return not rows


def canonical(w):
    return min(tuple(u[i:] + u[:i]) for u in [w, inverse(w)] for i in range(len(w)))


def case(ends, v):
    d = len(v)
    c = [None] * d
    for j, (l, r) in enumerate(ends, 1):
        c[l] = j
        c[r] = -j
    assert not tree_marks(c)
    assert max(map(len, v)) <= 12
    tau = [c.index(-t) for t in c]
    stack = []
    original = {}
    small = {}
    names = {}
    for i in range(d):
        for j in range(len(v[i])):
            h = 12 * i + j
            step(original, h, 24 * d - 1 - (12 * tau[i] + j))
            names[h] = c[i]
            names[original[h]] = c[tau[i]]
    for h in sorted(names):
        if h < 12 * d:
            i, j = divmod(h, 12)
            letter = v[i][j]
        else:
            i, j = divmod(original[h], 12)
            letter = -v[i][j]
        if stack and stack[-1][0] == -letter:
            step(small, stack.pop()[1], h)
        else:
            stack.append((letter, h))
    assert not stack
    pre = relations(original, small, names)
    assert eliminate(pre, d // 2)
    big = {}
    for i, j in small.items():
        if i < j:
            step(big, 2 * i, 2 * j + 1)
            step(big, 2 * i + 1, 2 * j)
    for i in range(24 * d):
        if i not in small:
            step(big, 2 * i, 2 * i + 1)
    expanded = [
        (1 if t > 0 else -1) * (24 * (abs(t) - 1) + j + 1) for t in c for j in range(24)
    ]
    check_rotation(expanded, big)
    rows, prefix = words(expanded, big)
    assert len(prefix) == 23 * d // 2

    def collapse(w):
        return [(1 if k > 0 else -1) * ((abs(k) - 1) // 24 + 1) for k in w]

    assert not simplify([collapse(w) for w in prefix])
    old = sorted(canonical(w) for w in simplify(pre))
    new = sorted(canonical(w) for w in simplify([collapse(w) for w in rows]))
    assert new == sorted(old * 2)


def main():
    rng = Random(103)
    for n in (1, 2, 3, 5):
        for _ in range(3):
            c = []
            for i in range(1, n + 1):
                c.insert(rng.randrange(len(c) + 1), i)
                c.append(-i)
            if tree_marks(c):
                continue
            ends = [(c.index(i), c.index(-i)) for i in range(1, n + 1)]
            h = [[i] for i in range(1, n + 1)]
            v = follow(ends, [0] * n, h)
            if max(map(len, v)) <= 12:
                case(ends, v)
    for n in (1, 2, 3):
        order = list(range(n, 0, -1))
        c = order + list(range(-1, -n - 1, -1))
        x = [[] if i > 0 else [-i] for i in c]
        e, v = transfer(c, inserted(order, [-1] * n), x)
        case(e, v)
    print(
        "Verified path and contour, alternating relators, doubling and the 24-slot split."
    )


if __name__ == "__main__":
    main()
