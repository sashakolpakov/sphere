"""Verify the signed turn rotation against the four cubic routings."""

from random import Random

from verify_four_site_switches import (
    count,
    cycles,
    group,
    inverse,
    perm,
    port_group,
    product,
    routes,
)


def signed(T, V):
    m = sum(map(len, T))
    len(T)
    # site x has end 2*x departing, 2*x+1 arriving.
    E = perm(
        [
            [2 * a, 2 * b + 1]
            for i, c in enumerate(T)
            for a, b in zip([m + i] + c, c + [m + i])
        ]
    )
    R = perm(
        [[2 * (m + i) + 1] + [2 * a for a in c] for i, c in enumerate(V)]
        + [[2 * (m + i)] + [2 * a + 1 for a in c[::-1]] for i, c in enumerate(V)]
    )
    return count(product(R, E))


def score(T, V, f):
    k = len(T)
    m = sum(map(len, T))
    n = m - k
    pc = {}
    z = 0

    def slots(T, i):
        D = {}
        for a, c in enumerate(T):
            D[a + n] = c[-i]
            for b in range(len(c) - 1):
                D[len(D) - a - 1] = c[b + 1 - i]
        return tuple(D[h] for h in range(m))

    for i in (0, 1):
        for j in (0, 1):
            p = product(inverse(slots(V, j)), slots(T, i))
            cs = cycles(p)
            closed = sum(min(c) >= n for c in cs)
            z += closed
            pc[i, j] = perm([[h for h in c if h < n] for c in cs if min(c) < n])
            assert (pc[i, j], closed) == routes(f, i, j)
    return z + count(
        product(
            inverse(pc[1, 1]), product(pc[1, 0], product(inverse(pc[0, 0]), pc[0, 1]))
        )
    )


def build(rng, T, V):
    k = len(T)
    m = sum(map(len, T))
    n = m - k

    def forest(rows, offset):
        roots = {}
        leaves = {}
        inner = {}

        def tree(c, start):
            h = rng.randrange(1, len(c))
            root = start + h - 1
            for child, base, node in [
                (c[:h], start, root),
                (c[h:], start + h, root + n),
            ]:
                if len(child) == 1:
                    leaves[child[0]] = offset + node
                else:
                    inner[offset + node] = tree(child, base)
            return root

        base = 0
        for a, c in enumerate(rows):
            roots[a] = tree(c, base)
            base += len(c) - 1
        return roots, leaves, inner

    a, x, r = forest(T, 0)
    b, y, s = forest(V, n)
    edges = (
        r
        | {2 * n + j: i for i, j in s.items()}
        | {2 * n + b[i]: a[i] for i in range(k)}
        | {x[i]: y[i] for i in x}
    )
    return tuple(edges[i] for i in range(3 * n))


def main():
    rng = Random(941)

    def rows(m, k):
        sizes = [2] * k
        for _ in range(m - 2 * k):
            sizes[rng.randrange(k)] += 1
        free = rng.sample(range(m), m)
        return [[free.pop() for _ in range(j)] for j in sizes]

    for k in range(1, 10):
        for rep in range(42):
            m = 2 * k + rng.randrange(10)
            T, V = rows(m, k), rows(m, k)
            ids = {x: i + 1 for i, c in enumerate(V) for x in c}
            g = group(k, [[-1 - i] + [ids[x] for x in c] for i, c in enumerate(T)])
            faces = signed(T, V)
            for _ in range(2):
                f = build(rng, T, V)
                assert score(T, V, f) == faces
                if rep < 4:
                    assert g.abelianisation() == port_group(f).abelianisation()
    print(
        "Checked forest expansion, root circuits, all four path maps and face counts."
    )


if __name__ == "__main__":
    main()
