"""Check the relative equation, the groups at cuts, and endpoint exchanges."""

from itertools import combinations, product

from verify_cubic_involution_tree import defect
from verify_residue_complements import inv, mul
from verify_three_letter_square_root import orbits


def juxtapose(*perms):
    seq = []
    for perm in perms:
        k = len(seq)
        seq.extend(k + i for i in perm)
    return tuple(seq)


def support(p):
    return {i for i, j in enumerate(p) if i != j}


def closure(I, gens):
    todo = [I]
    seen = {I}
    for g in todo:
        for k in gens:
            z = mul(g, k)
            if z not in seen:
                seen.add(z)
                todo.append(z)
    return seen


def run():
    # Each independent six-name change supports repeated switches under
    # the binary hypothesis. The final eight-name switch is single-use.
    u = tuple(range(6))
    v = (3, 5, 4, 1, 0, 2)
    r = (1, 2, 0, 4, 5, 3)
    h = tuple(range(8))
    d0 = (1, 5, 7, 0, 2, 6, 4, 3)
    d1 = (1, 2, 4, 7, 3, 6, 0, 5)
    d = juxtapose(u, u, d0)
    z = juxtapose(v, v, (2, 1, 0, 3, 5, 4, 6, 7))
    y = mul(d, d, inv(z), inv(d))
    n = len(d)
    I = tuple(range(n))
    a = juxtapose(r, u, h)
    b = juxtapose(u, r, h)
    c = juxtapose(u, u, mul(inv(d0), d1))
    bnd = 6

    def alpha(g):
        return mul(inv(d), g, d)

    def beta(g):
        return mul(inv(z), g, z)

    def check(p):
        assert beta(p) == mul(alpha(p), p)
        v = mul(d, p)
        assert mul(v, v) == mul(y, v, z)
        assert not defect(n, [[i, v[i], z[i]] for i in I])
        # Check constancy of the change on each component of its support.
        graph = {i: {i} for i in support(p)}
        for i in I:
            triple = {i, d[i], z[i]} & graph.keys()
            for j in triple:
                graph[j] |= triple
        for i in graph:
            reach = {i}
            for _ in range(n):
                reach = set().union(*(graph[j] for j in reach))
            assert p[i] in reach

    for i, j, k in product(range(3), range(3), range(2)):
        check(mul(I, I, *([a] * i + [b] * j + [c] * k)))
    assert mul(c, alpha(c)) != mul(alpha(c), c)
    # A simultaneous choice across two distant components.
    assert support(mul(a, b)) == support(a) | support(b)
    assert not support(a) & support(b)
    openings = [(a, 1), (b, 1), (c, 0), (a, -1), (b, -1)]

    def expanded(events):
        group = {I}
        active = set()
        for g, kind in events:
            if kind == 1:
                active.add(g)
            if kind == -1:
                active.remove(g)
            if kind == 0:
                group |= {mul(x, g) for x in group}
            gap = closure(I, active)
            for p in gap:
                assert beta(p) == mul(alpha(p), p)
                for q in gap:
                    assert mul(p, alpha(q)) == mul(alpha(q), p)
            assert max(map(len, orbits(*gap))) <= bnd
            group = {mul(p, q) for p in group for q in gap}
        return group

    original = expanded(openings)
    assert len(original) == 18
    tests = 0
    for i, j in combinations(range(5), 2):
        for k, last in combinations(sorted(set(range(5)) - {i, j}), 2):
            seq = [(c, 0)] * 5
            seq[i], seq[j] = (a, 1), (a, -1)
            seq[k], seq[last] = (b, 1), (b, -1)
            assert expanded(seq) == original
            tests += 1
    print("Checked", tests, "orders with", len(original), "common outputs")


if __name__ == "__main__":
    run()
