"""Test the ternary orders in the four-return action of F2."""

from itertools import permutations, product
from random import Random

from verify_binary_four_return_rank import rank
from verify_transport_folds import connected, inverse, multiply, permutation, rows


def tree(n, rng):
    if n == 0:
        return None
    a, b = sorted(rng.sample(range(n + 1), 2))
    return tuple(tree(k, rng) for k in (a, b - a - 1, n - b))


def orders(shape, bits, pi):
    r = len(pi)
    h = [None] * (2 * r)
    letters = [None] * (2 * r)
    for i, j in enumerate(pi):
        a, b = 2 * i, 2 * j + 1
        h[a] = b
        h[b] = a
        letters[a] = i + 1
        letters[b] = -i - 1

    cyclic = []
    types = []
    sites = {}
    edges = []
    ends = [None]
    wedge = [0] * r
    branch_bits = iter(bits)

    def walk(t, parent):
        if t is None:
            a = len(ends)
            ends.append(parent)
            return [a], 1 << (abs(letters[a]) - 1)
        v = len(types)
        bit = next(branch_bits)
        types.append(bit)
        cyclic.append([None] * 4)
        if parent is None:
            ends[0] = (v, 0)
        else:
            edges.append((parent, (v, 0), 0))
        children = [walk(sub, (v, j + 1)) for j, sub in enumerate(t)]
        if bit:
            a, b, c = [x for _, x in children]
            u, vv = a ^ b, b ^ c
            for j in range(r):
                if u >> j & 1:
                    wedge[j] ^= vv
                if vv >> j & 1:
                    wedge[j] ^= u
            children.reverse()
        return [i for w, _ in children for i in w], children[0][1] ^ children[1][
            1
        ] ^ children[2][1]

    order, mask = walk(shape, None)
    assert len(ends) == 2 * r and len(types) == r - 1 and mask == 1
    assert all((k - i) % 2 == 0 for i, k in enumerate(order, 1))
    for i in range(0, 2 * r, 2):
        edges.append((ends[i], ends[h[i]], letters[i]))

    def join(a, b, x):
        v, i = a
        w, j = b
        assert types[v] != types[w]
        k = len(sites)
        cyclic[v][i] = cyclic[w][j] = k
        sites[k] = x if types[v] else -x

    for a, b, x in edges:
        if types[a[0]] == types[b[0]]:
            v = len(types)
            types.append(1 - types[a[0]])
            cyclic.append([None] * 2)
            join(a, (v, 0), 0)
            a = (v, 1)
        join(a, b, x)

    p, y = (
        permutation(
            *(row for bit, row in zip(types, cyclic, strict=True) if bit == want)
        )
        for want in (1, 0)
    )
    assert 2 * r - 2 <= len(p) <= 4 * r - 4 and connected(p, y)
    return (
        p,
        y,
        sites,
        permutation(list(range(2 * r))),
        permutation([0] + order),
        tuple(h),
        letters,
        wedge,
    )


def cyclic(w):
    return min(tuple(w[j:] + w[:j]) for j in range(len(w)))


def interlace(d, h, letters):
    visited = 0
    mat = [0] * (len(d) // 2)
    for a in rows(d)[0]:
        i = abs(letters[a]) - 1
        assert letters[h[a]] == -letters[a]
        mat[i] ^= visited & ~(1 << i)
        visited ^= 1 << i
    assert visited == 0
    return mat


def check(shape, bits, pi):
    p, y, sites, a, b, h, letters, wedge = orders(shape, bits, pi)
    r = len(pi)
    binary = []
    full = []
    for d, q in ((a, p), (b, inverse(p))):
        original = []
        for c in rows(multiply(q, y)):
            original.append(
                cyclic([z for i in c for z in (sites[i], -sites[y[i]]) if z])
            )
        reduced = [cyclic([letters[i] for i in c]) for c in rows(multiply(d, h))]
        assert sorted(original) == sorted(reduced)
        full += reduced
        k = interlace(d, h, letters)
        assert rank(k) == r + 1 - len(reduced)
        binary.append(k)
    f, g = binary
    assert [x ^ y for x, y in zip(f, g, strict=True)] == wedge
    assert rank(wedge) <= 2 * min(sum(bits), len(bits) - sum(bits))
    exp = [sum(1 << (abs(i) - 1) for i in row) for row in full]
    assert (rank(exp) == r) == (rank(f) + rank(g) == rank(wedge))

    u = inverse(tuple(x // 2 for x in b[::2]))
    v = tuple(x // 2 for x in b[1::2])
    t = tuple(range(1, r)) + (0,)
    assert len(rows(multiply(v, inverse(u)))) == 1
    pos = [
        cyclic([i + 1 for i in c])
        for z in (pi, multiply(t, pi), multiply(u, pi), multiply(v, pi))
        for c in rows(z)
    ]
    normalized = [
        cyclic([-i for i in reversed(row)]) if row[0] < 0 else row for row in full
    ]
    assert sorted(normalized) == sorted(pos)


def main():
    rng = Random(2535)
    for r in range(2, 6):
        shape = tree(r - 1, rng)
        for bits in product(range(2), repeat=r - 1):
            for pi in permutations(range(r)):
                check(shape, bits, pi)
    for r in (8, 15, 31, 54):
        for _ in range(28):
            check(
                tree(r - 1, rng),
                [rng.randrange(2) for _ in range(r - 1)],
                tuple(rng.sample(range(r), r)),
            )
    print(
        "Ternary orders, signed Schreier returns, positive systems and crossing ranks passed"
    )


if __name__ == "__main__":
    main()
