"""Direct walks and unmarked matching recovery for simultaneous full cycles."""

from random import Random

from verify_ternary_cubic import inv, mul, perm


def full(p):
    i = 0
    for k in range(len(p)):
        i = p[i]
        if not i:
            return k + 1 == len(p)
    return False


def build(m, pairs):
    n = 20 * m - 3
    triples = []
    edges = []
    leaves = [0]
    i = 1
    for _ in range(2 * m - 1):
        u = leaves.pop()
        triples.append((u, i, i + 1))
        edges.extend([(i, i + 2), (i + 1, i + 3)])
        leaves.extend([i + 2, i + 3])
        i += 4
    for x, y in pairs:
        slots = [leaves[x], i, i + 1, leaves[y], *range(i + 2, i + 12)]
        i += 12
        triples.extend(tuple(slots[j : j + 3]) for j in (0, 3, 6, 9))
        edges.extend(
            (slots[a], slots[b])
            for a, b in ((1, 6), (2, 9), (4, 7), (5, 10), (8, 12), (11, 13))
        )
    assert i == n
    return perm(n, *edges), perm(n, *triples)


def recover(a, p):
    def vertex(i):
        return frozenset([i, p[i], p[p[i]]])

    singles = {i for i, j in enumerate(p) if i == j}
    cores = {vertex(a[i]) for i in singles}
    ports = {}
    for c in cores:
        pair = []
        for i in c:
            if a[i] in singles:
                continue
            v = vertex(a[i])
            (x,) = [j for j in v if vertex(a[j]) not in cores]
            pair.append(x)
        u, v = pair
        ports[u], ports[v] = v, u
    (root,) = [i for i, j in enumerate(a) if i == j]
    leaves = []

    def walk(i):
        if i in ports:
            leaves.append(i)
            return
        walk(a[p[i]])
        walk(a[p[p[i]]])

    walk(root)
    return {tuple(sorted([j, leaves.index(ports[i])])) for j, i in enumerate(leaves)}


def main():
    rng = Random(617)
    for m in range(1, 34):
        r = 20 * m - 3
        order = rng.sample(range(2 * m), 2 * m)
        pairs = [tuple(sorted(order[i : i + 2])) for i in range(0, 2 * m, 2)]
        a, p = build(m, pairs)
        t = mul(p, a)
        assert full(t) and full(mul(a, p, a, inv(p)))
        c = tuple(rng.sample(range(r), r))
        assert recover(mul(c, a, inv(c)), mul(c, p, inv(c))) == set(pairs)
        index = [0] * r
        j = 0
        for k in range(r):
            index[j] = k
            j = t[j]
        assert {
            ((index[p[i]] - index[i]) % r) % 2
            for i in range(r)
            if a[i] != i and p[i] != i
        } == {0, 1}
    print(
        "Two full cycles, both distance parities and unmarked matching recovery verified."
    )


if __name__ == "__main__":
    main()
