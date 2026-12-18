"""Check the odd-path transfer by free substitution using the actual switched rows."""

from random import Random

from verify_schreier_fibre_forests import (
    ct,
    cycles,
    inv,
    model,
    orbits,
    reduce_word,
    reverse,
)


def normalize(word):
    word = reduce_word(word)
    while word and word[0] == -word[-1]:
        word = word[1:-1]
    if not word:
        return ()
    return min(w[i:] + w[:i] for w in (word, reverse(word)) for i in range(len(w)))


def lifted(p, t, h):
    n = len(p)
    a = [2 * j + 1 for j in inv(t)]
    a = [v for j in range(n) for v in (a[j], 2 * j)]
    x = [2 * p[i // 2] + i % 2 for i in range(2 * n)]
    y = [x[j] for j in inv(a)]

    def pair(u):
        return [2 * n + i for i in u] + list(inv(u)) + [4 * n]

    B, A, X, Y = map(pair, [range(2 * n), a, x, y])
    i = 2 * h + 1
    A[A[i]] = A[i]
    A[i], A[4 * n] = 4 * n, i
    assert ct(A, B) == 1
    return A, B, X, Y


def direct(p, t, h):
    n = len(p)
    q = [t[j] for j in p]
    w = n + 1
    lab = [(j + 1,) for j in range(n)]
    qb = [lab[j] + ((w,) if q[j] == h else ()) for j in range(n)]
    rows = []
    for perm, v in ((p, lab), (q, qb)):
        for c in cycles(perm):
            rows.append(normalize(sum((v[j] for j in c), ())))
    nxt = []
    rel = []
    pi, qi = inv(p), inv(q)
    for j in range(n):
        i = pi[j]
        k = q[i]
        l = qi[p[k]]
        rel.append(reverse(lab[i]) + qb[i] + lab[k] + reverse(qb[l]))
        nxt.append(l)
    for c in cycles(nxt):
        rows.append(normalize(sum((rel[j] for j in c), ())))
    return set(rows) - {()}, ct(nxt)


def check(p, t, h):
    A, B, X, Y = lifted(p, t, h)
    n = len(p)
    q = tuple(t[j] for j in p)
    d = inv(p)[h]
    ti = inv(t)
    # Identify all actual alternating circuit sets without reading their orders.
    red = {
        frozenset(i for j in C for i in [2 * j + e, 2 * n + 2 * j + e])
        for C in cycles(p)
        for e in (0, 1)
    }
    blue = set()
    for D in cycles(q):
        blue.add(frozenset(i for j in D for i in (2 * j, 2 * n + 2 * ti[j] + 1)))
        if q[d] not in D:
            blue.add(
                frozenset(i for j in D for i in (2 * ti[j] + 1, 2 * n + 2 * ti[j]))
            )
    assert red == {frozenset(C) for C in orbits(B, X) if len(C) % 2 == 0}
    assert blue == {frozenset(C) for C in orbits(A, Y) if len(C) % 2 == 0}
    assert all(
        len(C & D)
        == len({i // 2 for i in C if i < 2 * n} & {i // 2 for i in D if i < 2 * n})
        for C in red
        for D in blue
    )
    # Orientation in model() is the smaller site to the larger.
    w = n + 1

    def phi(i):
        return (w,) if i == h else ()

    values = [()]
    for j in range(n):
        values.extend([phi(j) + (j + 1,) + ((-w,) if j == d else ()), (j + 1,)])
    for j in range(n):
        values.extend([phi(j) + (j + 1,), values[1 + 2 * t[j]]])

    def image(word):
        return normalize(
            sum((values[u] if u > 0 else reverse(values[-u]) for u in word), ())
        )

    r, rows = model(A, B, X, Y)
    original, c = direct(p, t, h)
    assert ct(r) == 3 * n + c - 1
    assert {image(row) for row in rows} - {()} == original
    assert reduce_word(values[1 + 2 * n + 2 * h], reverse(values[2 + 2 * h])) == (w,)
    # Validate the elimination in the reverse direction before substitution.
    z = lambda j: 2 + 2 * j
    e = lambda j: 1 + 2 * j
    b = lambda j: 1 + 2 * n + 2 * j
    a = lambda j: 2 + 2 * n + 2 * j
    expected = []
    for j in range(n):
        if j != h:
            expected.append((z(j), -b(j)))
        if j != d:
            expected.append((-e(j), b(j)))
        expected.append((e(t[j]), -a(j)))
    expected.append((z(h), -b(h), -e(d), b(d)))
    assert {normalize(v) for v in expected} <= {normalize(row) for row in rows}


if __name__ == "__main__":
    rng = Random(7012)
    tests = 0
    for n in (2, 3, 6, 9, 17, 40):
        for _ in range(32):
            order = rng.sample(range(n), n)
            t = [0] * n
            for i, j in enumerate(order):
                t[j] = order[(i + 1) % n]
            p = rng.sample(range(n), n)
            moved = [i for i in range(n) if i != p[i]]
            if moved:
                check(p, t, rng.choice(moved))
                tests += 1
    print(f"Both sets of cyclic words agree on {tests} transfers.")
