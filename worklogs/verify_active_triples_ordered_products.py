"""Signed graph and ordered-support checks for numerical cubic extensions."""

from collections import defaultdict
from itertools import product

from verify_mixing_two_cubic_extensions import K, Q, Y, Z, lift, tables
from verify_relative_involutions import binary_rank, compose, inverse


def supported_nullity(k, z, names):
    """Eliminate the columns belonging to the variable sites only."""
    columns = {i: 0 for i in names}
    for i in range(len(k)):
        for j in (i, k[i], z[i]):
            if j in names:
                columns[j] ^= 1 << i
    basis = {}
    for v in columns.values():
        while v and v.bit_length() in basis:
            v ^= basis[v.bit_length()]
        if v:
            basis[v.bit_length()] = v
    return len(names) - len(basis)


def component_count(vertices, edges):
    left = set(vertices)
    graph = defaultdict(set)
    for _, x, y in edges:
        graph[x].add(y)
        graph[y].add(x)
    count = 0
    while left:
        count += 1
        todo = [left.pop()]
        for x in todo:
            todo.extend(graph[x] & left)
            left.difference_update(graph[x])
    return count


def check_list(roots, y, z):
    n = len(y)
    S = {x for x in range(n) if len({k[x] for k in roots}) > 1}
    C = {x for x in range(n) if z[x] in S}
    parts = defaultdict(list)
    for k in roots:
        assert compose(k, k) == compose(y, k, z)
        B = frozenset(x for x in range(n) if k[x] in S)
        sets = [S, B, C] + [{z[x] for x in u} for u in (S, B, C)]
        parts[B, tuple(frozenset(k[x] for x in u) for u in sets)].append(k)
    t = 2 * len(S & C) - len(S)
    assert len(parts) <= 2 ** (7 * len(S))
    for (B, _), part in parts.items():
        assert 2 * len(S & B) - len(S) == t
        r = part[0]
        types = [(i in S, i in B, i in C) for i in range(n)]
        assert all(sum(bits) != 1 for bits in types)
        assert sum(all(bits) for bits in types) == t
        edges = set()
        for i, bits in enumerate(types):
            if sum(bits) != 2:
                continue
            x, w = [j for j, b in zip((i, r[i], z[i]), bits) if b]
            for e in (1, -1):
                edges.add((bits, (x, e), (w, e if bits[2] else -e)))
        c = component_count(S, [(b, v[0], w[0]) for b, v, w in edges])
        assert c <= t + supported_nullity(r, z, S) <= t + n - binary_rank(r, z)
        assert component_count(product(S, (1, -1)), edges) <= 2 * c
        for side in (1, 2):
            assert len({(edge[0], edge[side]) for edge in edges}) == len(edges)
        for k in part:
            d = compose(inverse(r), k)
            di = inverse(d)
            beta, gamma = (compose(inverse(p), d, p) for p in (r, z))
            assert compose(beta, d) == gamma
            assert all(
                [types[p[i]] for i in range(n)] == types for p in (d, beta, gamma)
            )

            def jf(v, d=d, di=di):
                x, e = v
                return (d if e == 1 else di)[x], -e

            assert all(jf(jf(v)) == v for v in product(S, (1, -1)))
            assert {(b, jf(x), jf(w)) for b, x, w in edges} == edges
    return S, t, len(parts)


def ordered(m):
    # Q on two-bit labels, Z(x) = x XOR Q(x). Both lists move label 3.
    one = list(range(m))
    q = lift([3, 0, 2, 1], [one] * 4, m)
    z = lift([3, 1, 0, 2], [one] * 4, m)
    y = compose(q, q, inverse(z), inverse(q))
    assert compose(y, y) != list(range(4 * m))
    shift, swap = one[1:] + one[:1], [1, 0] + one[2:]
    perms = [one, shift, swap, compose(shift, swap)]
    left = [lift(range(4), [one, inverse(p), one, p], m) for p in perms]
    right = [lift(range(4), [one, one, p, p], m) for p in (one, swap)]
    supports, overlaps = [], []
    for choices in (left, right):
        S, t, parts = check_list([compose(q, h) for h in choices], y, z)
        B = {i for i in range(len(q)) if q[i] in S}
        O = S & B
        assert parts == 1 and t == 0
        assert all(not (prev & B) for prev in supports)
        assert len({tuple(inverse(h)[x] for x in sorted(O)) for h in choices}) == len(
            choices
        )
        supports.append(S)
        overlaps.append(O)
    assert supports[0] & supports[1] and not (overlaps[0] & overlaps[1])
    for h, p in zip(left, perms):
        assert supported_nullity(compose(q, h), z, supports[0]) == m
        renaming = lift(range(4), [one, inverse(p), one, one], m)
        for g in right:
            assert compose(renaming, q, h, g, inverse(renaming)) == compose(q, g)
    check_list([compose(q, h, g) for h, g in product(left, right)], y, z)
    reverse = compose(q, right[1], left[1])
    assert compose(reverse, reverse) != compose(y, reverse, z)


if __name__ == "__main__":
    check_list([Q], Y, Z)
    assert check_list([Q, K], Y, Z)[1] == 2
    q, k, y, z = tables([1, 2, 0], [1, 0, 2])
    assert binary_rank(q, z) == binary_rank(k, z) == len(z)
    check_list([q, k], y, z)
    for size in (3, 5, 11):
        ordered(size)
    print(
        "Active triples, signed automorphisms, rank and ordered overlap checks passed."
    )
