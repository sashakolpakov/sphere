"""Verify the sixth-order current space and its power constraints over F2."""

from random import Random

from verify_positive_tree_branch_extension import cycles, inverse, product


def row(indices):
    result = 0
    for i in indices:
        result ^= 1 << i
    return result


def rank(rows):
    basis = {}
    for v in rows:
        while v:
            index = v.bit_length()
            if index not in basis:
                basis[index] = v
                break
            v ^= basis[index]
    return len(basis)


def verify(t, z):
    n = len(t)
    s = product(t, t)
    a = product(s, t)
    y = product(a, product(inverse(z), inverse(s)))
    zi = inverse(z)
    u = [j for j in range(n) if s[j] != j]
    edges = [c for c in cycles(a) if len(c) == 2 and all(z[i] in u for i in c)]
    b = list(range(n))
    for i, j in edges:
        b[z[i]], b[z[j]] = z[j], z[i]
    sb = product(s, b)
    known = [None] * n
    for i in range(n):
        if s[z[i]] == z[i]:
            known[i] = y[z[i]]
            known[known[i]] = i
        if a[i] == i:
            known[i] = i
    yi = inverse(y)
    for j in u:
        expected = yi[zi[j]] if b[j] != j else yi[known[zi[j]]]
        assert sb[j] == expected

    components = [{i for i in triple} for triple in cycles(s) if len(triple) == 3]
    for i, j in edges:
        left = next(c for c in components if z[i] in c)
        right = next(c for c in components if z[j] in c)
        if left is not right:
            left.update(right)
            components.remove(right)
    beta = len(edges) - len(u) // 3 + len(components)
    k = sum(len(c) == 6 for c in cycles(t))
    # Coordinates are a_i, with b_j equal to a_{z inverse(j)}.
    flat_rows = [row(c) for c in cycles(a)]
    flat_rows += [row(zi[i] for i in c) for c in cycles(s)]
    assert n - rank(flat_rows) == beta
    commute = [row((i, zi[a[i]], zi[i], s[i])) for i in range(n)]
    assert rank(flat_rows + commute) - rank(flat_rows) <= 2 * k
    direct = [row((i, t[i], s[i], z[i], t[z[i]])) for i in range(n)]
    power = [row((i, a[i], zi[i], zi[s[i]], zi[s[s[i]]])) for i in range(n)]
    assert rank(direct) == rank(power + commute)
    assert n - rank(direct) >= beta - 2 * k
    if 6 * k != n:
        return
    packets = cycles(t)
    where = {i: j for j, p in enumerate(packets) for i in p}
    cap = []
    for component in components:
        triples = [min(c) for c in cycles(s) if c[0] in component]
        registered = [i for i, _ in edges if z[i] in component]
        cap.append(row(where[i] for i in triples + registered))
    equal_h = [row((i, a[i], t[i], a[t[i]])) for i in range(n)]
    assert n - rank(power + equal_h) == beta + k - rank(cap)


if __name__ == "__main__":
    rng = Random(329143)
    for n in (6, 12, 18, 30, 42):
        for sample in range(35):
            ids = rng.sample(range(n), n)
            t = list(range(n))
            i = 0
            while i < n:
                h = 6 if sample % 2 == 0 else rng.choice([d for d in (1, 2, 3, 6) if d <= n - i])
                c = ids[i : i + h]
                for source, target in zip(c, c[1:] + c[:1]):
                    t[source] = target
                i += h
            verify(t, tuple(rng.sample(range(n), n)))
    print("Verified the recovered permutation and the binary native, current and power row ranks.")
