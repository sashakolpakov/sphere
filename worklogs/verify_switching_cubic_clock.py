"""Switches, duality and a spanning tree contraction on the two copies."""

from itertools import product
from random import Random

from verify_cross_cycle_label_exchanges import reduced_group
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs

P = (1, 0, 4, 7, 2, 9, 8, 3, 6, 5)
Q = (1, 0, 4, 6, 2, 8, 3, 9, 5, 7)


def clock(n):
    return tuple(range(1, n)) + (0,)


def dual(T, E, J):
    return mul(T, E), E, mul(E, J)


def check_record(T, E, J):
    assert mul(J, T, J) == inv(T)
    assert mul(E, J) == mul(J, E)
    assert E == inv(E) and J == inv(J)
    assert all(len({i, j, E[i], E[j]}) == 4 for i, j in enumerate(J))
    vertices = orbs(T, J)
    assert 2 * len(vertices) == c(T)
    assert o(T, E, J) == 1
    return len(vertices)


def keep(p, sites):
    index = {x: i for i, x in enumerate(sites)}
    out = []
    for x in sites:
        y = p[x]
        while y not in index:
            y = p[y]
        out.append(index[y])
    return tuple(out)


def record(B, D):
    n = len(B)
    L = clock(n)
    R = mul(L, D)
    V = mul(L, B, inv(L))
    assert mul(R, B, inv(R)) == V
    a = o(B, V)
    J = tuple(range(n, 2 * n)) + tuple(range(n))
    E = tuple(i + n for i in B) + B
    T = R + tuple(i + n for i in inv(R))
    system = T, E, J
    assert check_record(*system) == c(R)
    assert check_record(*dual(*system)) == a
    assert dual(*dual(*system)) == system
    delta = n // 2 + 2 - a - c(R)
    assert delta >= 0

    for v in range(c(R), 1, -1):
        vertex = {x: i for i, part in enumerate(orbs(T, J)) for x in part}
        i = next(x for x, y in enumerate(E) if vertex[x] != vertex[y])
        j = E[i]
        # Splice the two vertex cycles and simultaneously their mates.
        tau = cyc(len(T), (i, j), (J[i], J[j]))
        sites = sorted(set(range(len(T))) - {i, j, J[i], J[j]})
        if not sites:
            assert v == 2 and a == 1 and not delta
            return
        T, E, J = keep(mul(T, tau), sites), keep(E, sites), keep(J, sites)
        assert check_record(T, E, J) == v - 1
        assert check_record(*dual(T, E, J)) == a
    assert len(T) // 4 - (a - 1) == delta


def switches(B):
    n = len(B)
    for mask in product((0, 1), repeat=n // 2):
        yield cyc(n, *(p for p, b in zip(orbs(B), mask, strict=True) if b))


def block_test(blocks):
    B = tuple(10 * i + j for i, word in enumerate(blocks) for j in word)
    n = len(B)
    p, q = blocks.count(P), blocks.count(Q)
    L = clock(n)
    Z = mul(B, L)
    V = mul(L, B, inv(L))
    W = mul(V, Z)
    assert mul(L, L) == mul(V, L, Z)
    assert (c(Z), c(W), o(B, V)) == (1 + 3 * p + q, 1 + 2 * p + 4 * q, 1 + p)
    assert o(Z, V) == 1
    pairs = orbs(B)
    names = {
        x: e * i
        for i, row in enumerate(pairs, 1)
        for x, e in zip(row, (1, -1), strict=True)
    }
    rows = [(names[i], names[L[i]], -names[L[j]]) for i, j in pairs]
    assert reduced_group(n // 2, rows) == ([], [])
    if len(blocks) <= 2:
        assert max(c(mul(L, D)) for D in switches(B)) == 1 + 4 * p + 3 * q

    D = tuple(
        x if x % 10 in ((3, 7) if blocks[x // 10] == P else (3, 6, 7, 9)) else y
        for x, y in enumerate(B)
    )
    assert c(mul(L, D)) == 1 + 4 * p + 3 * q
    assert n // 2 + 2 - o(B, V) - c(mul(L, D)) == 2 * q
    record(B, D)


def main():
    rng = Random(18303)
    for n in range(2, 52, 2):
        for _ in range(12):
            sites = rng.sample(range(n), n)
            pairs = list(zip(sites[::2], sites[1::2], strict=True))
            B = cyc(n, *pairs)
            D = cyc(n, *rng.sample(pairs, rng.randrange(len(pairs) + 1)))
            record(B, D)
    for k in range(1, 6):
        for blocks in product((P, Q), repeat=k):
            block_test(blocks)
    print("Verified 300 switched records and 62 products of the two blocks.")


if __name__ == "__main__":
    main()
