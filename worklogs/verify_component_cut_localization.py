"""Check the identities and local tables in the component cut argument."""

from itertools import combinations, product

from verify_relative_involutions import (
    binary_rank,
    check,
    components,
    compose,
    cycles,
    inverse,
)


def xor_all(values):
    total = 0
    for value in values:
        total ^= value
    return total


def dual_colours(rows, b):
    """Keep original row indices and return the dual basis modulo constants."""
    pivots = {}
    basis = []
    for j, row in enumerate(rows):
        r = row
        while r and (p := r.bit_length() - 1) in pivots:
            r ^= pivots[p]
        if r:
            pivots[r.bit_length() - 1] = r
            basis.append(j)
    assert len(basis) == b - 1
    matrix = [rows[j] | (1 << (b + q)) for q, j in enumerate(basis)]
    # Fix the last colour to zero.
    for i in range(b - 1):
        k = next(k for k in range(i, b - 1) if matrix[k] >> i & 1)
        matrix[i], matrix[k] = matrix[k], matrix[i]
        for k in range(b - 1):
            if k != i and matrix[k] >> i & 1:
                matrix[k] ^= matrix[i]
    result = {}
    for q, j in enumerate(basis):
        mask = sum(((r >> (b + q)) & 1) << i for i, r in enumerate(matrix))
        assert all((rows[l] & mask).bit_count() % 2 == (l == j) for l in basis)
        result[j] = mask
    return result


def check_cuts(a, z, pi):
    n = len(z)
    sites = range(n)
    assert inverse(a) == a and inverse(pi) == pi
    q = compose(z, a)
    k = compose(q, pi)
    y = compose(q, q, inverse(z), inverse(q))
    c = compose(inverse(z), pi, z)
    assert inverse(y) == y and compose(a, c, a, c) == pi
    assert compose(k, k) == compose(y, k, z)
    assert binary_rank(q, z) == n
    assert len(list(components(k, z))) == 1
    blocks = list(components(y, z))
    b = len(blocks)
    label = {i: j for j, block in enumerate(blocks) for i in block}
    assert all(label[i] == label[q[i]] for i in sites)

    def graph(p):
        return {
            tuple(sorted((label[i], label[j])))
            for i, j in enumerate(p)
            if label[i] != label[j]
        }

    edges = graph(pi)
    assert edges == graph(k) == graph(c)
    # One bit per colour variable. All equations are identities of linear forms.
    f = [1 << label[i] for i in sites]
    u = [f[i] ^ f[pi[i]] for i in sites]
    v = [u[z[i]] for i in sites]
    assert all(v[i] == v[c[i]] for i in sites)
    assert all(u[i] == u[a[i]] == u[k[i]] ^ v[i] for i in sites)
    delta = [u[i] ^ u[q[i]] ^ v[i] for i in sites]
    assert all(delta[i] == u[i] ^ u[c[i]] for i in sites)

    rows, support = [], []
    for orbit in components(a, c):
        if pi[orbit[0]] == orbit[0]:
            assert all(delta[i] == 0 for i in orbit)
            continue
        touched = {label[i] for i in orbit}
        assert len(touched) <= 4
        assert all(e in edges for e in combinations(sorted(touched), 2))
        if len(orbit) == 8:
            row = xor_all(f[i] for i in orbit if i < a[i])
        else:
            assert len(orbit) == 4
            if any(i == c[i] for i in orbit):
                assert all(delta[i] == 0 for i in orbit)
                continue
            row = xor_all(f[i] for i in orbit if i == a[i])
        assert all(delta[i] == row for i in orbit)
        rows.append(row)
        support.append(touched)

    dual = dual_colours(rows, b)
    extra = [j for j, r in enumerate(rows) if r and j not in dual]
    deleted = set().union(*(support[j] for j in extra))
    assert len(deleted) <= 4 * len(extra)
    assert len({tuple(mask >> i & 1 for mask in dual.values()) for i in range(b)}) == b
    for j, mask in dual.items():
        for i in sites:
            if label[i] not in support[j] | deleted:
                assert (u[i] & mask).bit_count() % 2 == 0
        for x, y in edges:
            if not {x, y} & deleted and ((mask >> x) ^ (mask >> y)) & 1:
                assert {x, y} <= support[j]
    return b, edges, len(extra), len(rows)


def star(m):
    """A large component and m two-site leaves. Only binary rank is assumed."""
    a, z, pi = [], [], []
    for j in range(m):
        s = 12 * j
        a.extend(s + i for i in [0, 2, 1, 3, 5, 4, 7, 6, 9, 8, 11, 10])
        z.extend(s + i for i in [6, 10, 11, 7, 0, 2, 1, 4, 8, 9, 5, 3])
        pi.extend(s + i for i in [3, 2, 1, 0, 8, 9, 10, 11, 4, 5, 6, 7])
        z[s + 4] = (s + 12) % (12 * m)
        z[s + 11] = z[s + 4] + 3
    b, edges, k, count = check_cuts(a, z, pi)
    assert (b, k, count) == (m + 1, 0, 2 * m)
    assert edges == {(0, j) for j in range(1, b)}


def repeated_base():
    a = [1, 0, 3, 2, 5, 4, 7, 6]
    z = [2, 4, 0, 7, 3, 5, 1, 6]
    pi = [4, 5, 6, 7, 0, 1, 2, 3]
    q, _, y, _, counts = check(a, z, pi, (0, 0, 1))
    assert sum(counts) == 10 and all(i != j for i, j in enumerate(a))
    for b in [1, 2, 3, 5, 11]:

        def repeat(p, b=b):
            return [8 * j + v for j in range(b) for v in p]

        assert binary_rank(repeat(q), repeat(z)) == 8 * b
        assert len(list(components(repeat(y), repeat(z)))) == b


OFFSETS = (1, 2, 4, 3)


def local_z(x, e, bits):
    if e == 0:
        return (-x) % 5, bits[(3 * x) % 5]
    return (2 * x) % 5, 1 - bits[(-x) % 5]


def five_components(reversed_edges):
    """Generate Z by transporting C edges directly, then check formula (5)."""
    n = 40
    a = [i ^ 1 for i in range(n)]
    pi = [i ^ 4 for i in range(n)]
    c = [8 * (i // 8) + ((i + (1 if i % 2 else -1)) % 8) for i in range(n)]
    label = [(i // 8 + OFFSETS[(i // 2) % 4]) % 5 for i in range(n)]
    bits = {}
    for u, v in combinations(range(5), 2):
        bits[u, v] = int((u, v) in reversed_edges)
        bits[v, u] = 1 - bits[u, v]
    z = [None] * n
    for i, j in cycles(c):
        u, v = label[i], label[j]
        m = (3 * (u + v)) % 5
        assert (i // 8 - m) % 5 in {(u - v) % 5, (v - u) % 5}
        e = bits[u, v] if i // 8 == (m + u - v) % 5 else bits[v, u]
        z[i] = 8 * m + 2 * OFFSETS.index((u - m) % 5) + e
        z[j] = pi[z[i]]
    for i, j in enumerate(z):
        u = label[i]
        assert label[j] == u
        local = {s: bits[u, (u + s) % 5] for s in OFFSETS}
        assert local_z((i // 8 - u) % 5, i % 2, local) == ((j // 8 - u) % 5, j % 2)
    assert check_cuts(a, z, pi) == (5, set(combinations(range(5), 2)), 1, 5)


def tournament_table():
    table = {
        "0000": (3, 1),
        "0001": (2, 2),
        "0011": (1, 3),
        "0101": (3, 3),
        "0111": (2, 4),
        "1111": (1, 5),
    }
    a = [i ^ 1 for i in range(8)]
    names = list(product(OFFSETS, range(2)))
    for word in product(range(2), repeat=4):
        bits = dict(zip(OFFSETS, word))
        z = [names.index(local_z(x, e, bits)) for x, e in names]
        q = compose(z, a)
        y = compose(q, q, inverse(z), inverse(q))
        assert len(list(cycles(y))) == 4
        key = "".join(map(str, min(word[i:] + word[:i] for i in range(4))))
        counts = tuple(len(list(cycles(p))) for p in [z, compose(y, z)])
        assert counts == table[key]
        if sum(counts) == 6:
            assert sum(word) >= 2
            if sum(word) == 2:
                assert word[0] == word[2] != word[1] == word[3]


def main():
    for m in [1, 2, 3, 7, 19]:
        star(m)
    # One path with C-fixed ends and two paths with A-fixed ends.
    a = [1, 0, 3, 2, 4, 6, 5, 7, 8, 10, 9, 11, 13, 12]
    z = [13, 5, 6, 12, 4, 7, 10, 9, 1, 2, 0, 3, 8, 11]
    pi = [3, 2, 1, 0, 7, 6, 5, 4, 11, 10, 9, 8, 12, 13]
    assert check_cuts(a, z, pi) == (2, {(0, 1)}, 0, 2)
    repeated_base()
    five_components(set())
    for edge in combinations(range(5), 2):
        five_components({edge})
    tournament_table()
    print(
        "Verified the cut identities, repeated base, edge transport and six local cases."
    )


if __name__ == "__main__":
    main()
