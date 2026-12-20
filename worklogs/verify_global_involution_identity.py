"""Test the global equality and both free-group conditions on shifted matchings."""

from itertools import pairwise
from random import Random

from verify_prefix_path_swaps import follow, inverse, mul, tree_marks
from verify_two_block_free_identity import inserted


def onto(words, n):
    # Fold the bouquet of input words by merging equal outgoing edges.
    parent = [0]
    edges = []

    def root(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for w in words:
        x = 0
        for j, s in enumerate(w):
            y = 0
            if j + 1 < len(w):
                y = len(parent)
                parent.append(y)
            edges.extend([(x, s, y), (y, -s, x)])
            x = y
    while True:
        seen = {}
        changed = False
        for x, s, y in edges:
            k = (root(x), s)
            z = root(seen.setdefault(k, y))
            if z != root(y):
                parent[z] = root(y)
                changed = True
        if not changed:
            return all(
                (root(0), i) in seen and root(seen[root(0), i]) == root(0)
                for i in range(1, n + 1)
            )


def normal(rows, n):
    # Sufficient test used on the triangular examples.
    dead = set()
    while True:
        old = len(dead)
        for w in rows:
            u = mul([i for i in w if abs(i) not in dead])
            while len(u) >= 2 and u[0] == -u[-1]:
                u = u[1:-1]
            if len(u) == 1:
                dead.add(abs(u[0]))
        if len(dead) == old:
            return len(dead) == n


def global_test(ends, words):
    n = len(ends)
    p = list(range(2 * n))
    for l, r in ends:
        p[l], p[r] = p[r], p[l]
    assert sorted(p) == list(range(2 * n)) and all(p[i] != i for i in p)
    seen = [0]
    for x in seen:
        for y in (p[x], (p[(x + 1) % (2 * n)] - 1) % (2 * n)):
            if y not in seen:
                seen.append(y)
    assert len(seen) == 2 * n
    assert mul(*words) == mul(*(words[i] for i in p))
    assert onto(words, n)
    assert normal([mul(words[l], inverse(words[r])) for l, r in ends], n)


def transfer(circle, active, x):
    m = len(active)
    marked = tree_marks(circle)
    g = [[]]
    z = []
    v = []
    count = m
    for j, t in enumerate(circle):
        w = active[t] if t > 0 else []
        if j:
            g[-1] = mul(g[-1], inverse(x[j - 1]), x[j])
        if j in marked:
            count += 1
            g[-1] = mul(g[-1], w)
            z.extend([count, t, -count])
            v.extend([[count], w, inverse(w)])
            g.extend([[], [], [-count]])
        else:
            z.append(t)
            v.append(w)
            g.append([])
    a = count
    assert a <= 2 * m - 1 and not tree_marks(z)
    base = -abs(circle[0])
    gauge = {base: []}
    for j in range(-a, a + 1):
        if j and j != base:
            count += 1
            gauge[j] = [count]
    s = []
    ends = []
    for j, t in enumerate(z):
        if j:
            u = mul(inverse(gauge[abs(z[j - 1])]), g[j], gauge[-abs(t)])
            ends.append((len(s), len(s) + 1))
            s.extend([u, []])
        s.append(mul(inverse(gauge[-abs(t)]), v[j], gauge[abs(t)]))
    for i in range(1, a + 1):
        ends.append(tuple(sorted([3 * z.index(i), 3 * z.index(-i)])))
    assert count == len(ends) == 3 * a - 1
    global_test(ends, s)
    if (
        max(map(len, active.values())) <= 3
        and max(len(mul(inverse(u), v)) for u, v in pairwise(x)) <= 6
    ):
        assert max(map(len, s)) <= 12 and sum(map(len, s)) <= 30 * m
    return ends, s


def main():
    rng = Random(177355)
    for n in range(1, 9):
        order = rng.sample(range(1, n + 1), n)
        a = inserted(order, rng.choices([-1, 1], k=n))
        positions = rng.sample(range(2 * n), n)
        left = iter(order)
        right = iter(range(1, n + 1))
        circle = [next(left) if i in positions else -next(right) for i in range(2 * n)]
        x = [[] if i > 0 else [-i] for i in circle]
        x = [mul(inverse(x[0]), y) for y in x]
        ends, _ = transfer(circle, a, x)
        rng.shuffle(ends)
        h = [[i + 1] for i in range(len(ends))]
        powers = rng.choices([-3, -2, -1, 0, 1, 2, 3], k=len(ends))
        v = follow(ends, powers, h)
        w = v[:]
        for (l, r), t, q in zip(ends, powers, h):
            prefix = mul(*w[:l])
            assert mul(prefix, w[r], inverse(w[l]), inverse(prefix)) == q
            assert mul(*w[: r + 1], inverse(mul(*w[: l + 1]))) == (
                inverse(q) if t < 0 else q
            ) * abs(t)
            w[l], w[r] = w[r], w[l]
            assert mul(*w) == mul(*v)
        global_test(ends, v)
    print(
        "Global equality, shifted transitivity, ordinary and normal generation, and powers verified."
    )


if __name__ == "__main__":
    main()
