"""Check the prefix substitutions at arbitrary matching components."""

from random import Random

from verify_fixed_noncrossing_mother import canonical, inverse, mul, step, words


def nc(indices, rng):
    if not indices:
        return {}
    j = rng.randrange(1, len(indices), 2)
    m = nc(indices[1:j], rng) | nc(indices[j + 1 :], rng)
    step(m, indices[0], indices[j])
    return m


def cyclic(w):
    w = mul(w)
    while len(w) > 1 and w[0] == -w[-1]:
        w = w[1:-1]
    return canonical(w) if w else ()


def prefix(c):
    d = len(c)
    edge = [[] for _ in range(d + 1)]
    for j, i in enumerate(c):
        k = c.index(-i)
        for s in [0, 1]:
            edge[j + s].append((k + s, i))
    p = {}
    roots = []
    for t in range(d + 1):
        if t in p:
            continue
        roots.append(t)
        p[t] = []
        todo = [t]
        for u in todo:
            for v, i in edge[u]:
                if v not in p:
                    p[v] = mul(p[u], [i])
                    todo.append(v)
    return p, roots


def verify(c, J, rng, width=1):
    d = len(c)
    p, roots = prefix(c)
    h = [[]]
    for i in c:
        h.append(mul([abs(i)], h[-1]))
    for j, i in enumerate(c):
        k = c.index(-i)
        assert mul(inverse(h[j]), h[k]) == mul(inverse(h[j + 1]), h[k + 1])
        if len(roots) == 1:
            assert mul(p[j + 1], inverse(p[j])) == mul(p[k + 1], inverse(p[k]))
    if len(roots) == 1:
        f = {abs(i): mul(p[j + 1], inverse(p[j])) for j, i in enumerate(c)}
        for j in range(d + 1):
            assert mul(*(f[t] for t in h[j])) == p[j]
    else:
        assert width == 1
    expanded = [
        (1 if i > 0 else -1) * (width * (abs(i) - 1) + k + 1)
        for i in c
        for k in range(width)
    ]
    rows, paths = words(expanded, J)

    def label(t):
        return (abs(t) - 1) // width + 1

    def index(t):
        return c.index(label(t) if t > 0 else -label(t))

    assert len(paths) == len(roots) - 1 + (width - 1) * (d // 2)
    for w in rows:
        a = [index(t) for t in w]
        b = [index(-t) for t in w]
        original = mul(*(mul(inverse(h[i]), h[j]) for i, j in zip(a, b)))
        for picks in [[0] * len(a), [1] * len(a), rng.choices([0, 1], k=len(a))]:
            via = mul(
                *(
                    mul(h[b[j - 1] + picks[j - 1]], inverse(h[a[j] + picks[j]]))
                    for j in range(len(a))
                )
            )
            assert cyclic(via) == cyclic(original)


def main():
    rng = Random(860102)
    for n in (1, 2, 4, 9, 13):
        c = list(range(1, n + 1)) + list(range(-n, 0))
        for _ in range(4):
            verify(c, nc(list(range(4 * n)), rng), rng)
            rng.shuffle(c)
        c = [i for j in range(1, n + 1) for i in (j, -j)]
        for width in (2, 4, 24):
            verify(c, nc(list(range(4 * n * width)), rng), rng, width)
    print("Verified prefix transports, root counts, independent corners and blocks.")


if __name__ == "__main__":
    main()
