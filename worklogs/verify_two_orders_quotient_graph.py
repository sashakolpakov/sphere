"""Check the graph quotient in both directions and test its two gauge actions."""

from itertools import permutations, product

from verify_comparison_of_two_orders import (
    INV,
    MULT,
    count,
    direct,
    inv,
    mul,
    nullity,
    orbits,
    perm,
    recover,
    solves,
    tree_words,
)


def test(L, X, V, *, test_group=False):
    n = len(L)
    F = mul(inv(X), L)
    A, B = mul(L, V, inv(X)), inv(V)
    k = len(orbits(A, B))
    numerical = (
        k == len(orbits(F, V))
        and count(F)+count(V)+count(mul(F, V)) == n+2*k
        and count(X)+count(mul(L, V, inv(X), inv(V))) == n+1
    )

    # Extract Q using one occurrence name for each pair of steps.
    M, C, J = mul(V, F), mul(inv(F), V, F), mul(inv(F), L)
    N = mul(J, M, inv(J))
    left, right = orbits(M, C), orbits(N, C)
    e = count(M)+count(C)
    conditions = (
        len(left) == len(right) == k
        and e+count(mul(M, inv(C))) == n+2*k
        and e+count(mul(N, inv(C))) == n+2*k
        and count(J) == e-2*k+1 and len(orbits(mul(M, inv(C)), J)) == 1
    )
    assert numerical == conditions
    if not numerical:
        return

    # Use the two edge rotations to regenerate every permutation.
    assert F == mul(M, inv(C))
    assert (L, X, V) == (mul(F, J), mul(F, J, inv(F)), mul(M, inv(F)))
    assert (A, B) == (mul(L, M, inv(L)), mul(F, inv(C), inv(F)))
    l = {i: h for h, block in enumerate(left) for i in block}
    r = {F[i]: k+h for h, block in enumerate(right) for i in block}
    arrows = []
    for rotation, ends in [
        (M, lambda i: (l[i], r[L[i]])), (C, lambda i: (r[F[i]], l[i])),
    ]:
        owners = {}
        for cycle in orbits(rotation):
            edge, = set(map(ends, cycle))
            owners.update((i, len(arrows)) for i in cycle)
            arrows.append(edge)
        if rotation is M:
            pos = owners
        else:
            neg = owners
    # Find a spanning tree, pin its letters and write the remaining face words.
    seen, pins = {r[0]}, set()
    while len(seen) < 2*k:
        edge = next(h for h, (i, j) in enumerate(arrows) if (i in seen) != (j in seen))
        pins.add(edge)
        seen.update(arrows[edge])
    free = {h: i+1 for i, h in enumerate(sorted(set(range(e))-pins))}
    graph = [[free[h] for i in row for h in (neg[i], pos[i]) if h in free]
             for row in orbits(J)]
    assert len(graph) == len(free)
    p = mul(V, inv(X))
    raw = direct(n, L, p, A, B)
    assert nullity(len(free), graph) == nullity(n, raw)

    if not test_group:
        return
    # Compare all S3 solutions after the two independent tree normalizations.
    images = set()
    for values in product(range(6), repeat=len(free)):
        if not solves(values, graph):
            continue
        edge = [0 if h in pins else values[free[h]-1] for h in range(e)]
        w = [MULT[edge[neg[i]]][edge[pos[i]]] for i in range(n)]
        z = tuple(w[j] for j in inv(F))
        assert solves(z, tree_words(X, F, V))
        s = recover(z, X, F, V)
        root = {r[min(part)]: min(part) for part in orbits(A, B)}
        h = {a: INV[s[b]] for a, b in root.items()}
        assert h[r[0]] == 0
        gauged = [MULT[h[r[i]]][s[i]] for i in range(n)]
        for i in range(n):
            a, b = h[r[F[i]]], h[r[L[i]]]
            assert MULT[gauged[F[i]]][INV[gauged[L[i]]]] == MULT[MULT[a][w[i]]][INV[b]]
        image = tuple(MULT[INV[gauged[i]]][gauged[A[i]]] for i in range(n))
        assert image not in images and solves(image, raw)
        images.add(image)
    assert images == {v for v in product(range(6), repeat=n) if solves(v, raw)}


if __name__ == "__main__":
    for n in range(1, 5):
        L = perm(n, tuple(range(n)))
        for X in permutations(range(n)):
            if count(X)+count(mul(inv(X), L)) != n+1:
                continue
            for V in permutations(range(n)):
                test(L, X, V, test_group=True)
    print("Verified both graph conversions, binary ranks and gauge actions over S3.")
