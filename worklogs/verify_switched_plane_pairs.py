"""Test three cycle-list forms over F2 and compare nonabelian potentials."""

from collections import Counter
from random import Random

from verify_binary_four_return_rank import rank
from verify_register_first_return import hom
from verify_residue_complements import cycles
from verify_two_hub_rotations import c, inv, mul, o, orbs, plane


def masks(P):
    return [sum(1 << i for i in z) for z in cycles(P)]


def basis(rows, n):
    piv = {}
    for v in rows:
        while v:
            i = v.bit_length() - 1
            if i not in piv:
                piv[i] = v
                break
            v ^= piv[i]
    result = []
    for i in range(n):
        if i in piv:
            continue
        v = 1 << i
        for j in sorted(piv):
            v ^= ((v & piv[j]).bit_count() % 2) << j
        result.append(v)
    return result


def primitive(P, x):
    h = 0
    for z in cycles(P):
        a = 0
        for i in z:
            h |= a << i
            a ^= x >> i & 1
        assert not a
    return h


def check(t, u, p, stats):
    assert plane(t, p) and plane(u, p)
    n = len(t)
    F = basis(masks(t) + masks(u), n)
    ker = basis(masks(t) + masks(u) + masks(p), n)
    G = mul(inv(t), u)
    g = (n + 2 * o(t, u) - c(t) - c(u) - c(G)) // 2
    rows = []
    edge = {i: j for j, z in enumerate(cycles(p), 1) for i in z}
    walk = []
    for z in cycles(G):
        v = 0
        for i in z:
            v ^= (1 << i) ^ (1 << u[i])
        rows.append(v)
        walk.append([x for i in z for x in (edge[i], -edge[u[i]])])

    def gram(B):
        mat = []
        for x in B:
            diff = primitive(t, x) ^ primitive(u, x)
            assert (diff & x).bit_count() % 2 == 0
            mat.append(
                sum((((diff & y).bit_count() % 2) << j) for j, y in enumerate(B))
            )
        return mat

    assert rank(gram(F)) == 2 * g
    assert not any(gram(ker))
    assert rank(rows) == len(F) - 2 * g
    assert rank(rows + F) == len(F)

    def project(x):
        return sum((((x & v).bit_count() % 2) << j) for j, v in enumerate(masks(p)))

    gap = rank(map(project, F)) - rank(map(project, rows))
    assert gap >= g
    stats["tests"] += 1
    stats["sharp"] += gap == g and g > 0
    stats["positive"] += g > 0
    if not g and n <= 5 and stats["tests"] % 9 == 1:
        y = {i: j for j, z in enumerate(cycles(t), 1 + c(p)) for i in z}
        w = {i: j for j, z in enumerate(cycles(u), 1 + c(p) + c(t)) for i in z}
        rel = [[y[i], edge[i], -w[i]] for i in range(n)]
        rel.extend([[y[z[0]]] for z in orbs(t, u)])
        assert hom(c(p), walk, {}) == hom(c(p) + c(t) + c(u), rel, {})
        stats["group"] += 1


def main():
    rng = Random(256480)
    stats = Counter()
    for n in range(2, 11):

        def rand(n=n):
            return tuple(rng.sample(range(n), n))

        for _ in range(1100):
            t, u, p = rand(), rand(), rand()
            if plane(t, p) and plane(u, p):
                check(t, u, p, stats)
                check(mul(t, inv(p)), mul(u, inv(p)), inv(p), stats)
    print("Projected cycle forms", stats)
    assert stats["group"] and stats["sharp"]


if __name__ == "__main__":
    main()
