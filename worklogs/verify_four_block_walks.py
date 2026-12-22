"""Check both binary walk systems in the four-block twisted square."""

from collections import Counter
from random import Random

from verify_commutator_cube import involutions
from verify_prefix_crossings import rank
from verify_two_hub_rotations import c, cyc, mul, o, orbs


def binary(R, H, K, V):
    pair = [i for i in V if i < V[i]]
    mask = [0] * len(V)
    for j, i in enumerate(pair):
        mask[i] = mask[V[i]] = 1 << j

    def value(i, word):
        t = 0
        for a in word:
            if a == "v":
                t ^= mask[i]
            i = {"v": V, "h": H, "k": K, "r": R}[a][i]
        return i, t

    rows = []
    for i in V:
        l, b = value(i, "vkvk" + "v" + "kvkv")
        r, a = value(i, "hvrvh")
        assert l == r
        rows.append([((a ^ b) >> j) & 1 for j in range(len(pair))])
    return rank(rows, 2) == len(pair)


def roots(groups):
    return {i: j for j, G in enumerate(groups) for i in G}


def links(n, es):
    q = list(range(n))
    for x, y in es:
        a, b = q[x], q[y]
        q = [a if c == b else c for c in q]
    return q


def check(K, V, H, stats):
    T = mul(V, H)
    R = mul(T, T, T, H)
    n = len(V)
    if o(R, H, K) != 1:
        return
    if c(mul(H, K)) + c(R) + c(K) + c(mul(H, R)) != 2 * n + 2:
        return
    q = o(R, H)
    assert o(H, K) == c(H) - q + 1
    stats["numeric"] += 1
    if not binary(R, H, K, V):
        return
    stats["binary"] += 1
    G = roots(orbs(R, H))
    B = roots(orbs(V, H))
    b = o(R, H, V)
    assert o(H, V) == b
    E = [i for i in V if i < K[i]]
    if not E:
        assert b == 1
        return
    ports = [i for i in V if K[i] != i]
    local = []
    walks = []
    for j, L in enumerate((H, V)):
        for z in orbs(K, L):
            if not all(i != K[i] and i != L[i] for i in z):
                continue
            if j and len(z) != 8:
                continue
            if j:
                stats["eight"] += 1
            local.extend((i, L[i]) for i in z if i < L[i])
            walks.append([int(i in z) for i in E])
        if not j:
            assert len(walks) == len(E) - q + 1 == rank(walks, 2)
    assert rank(walks, 2) == len(E) - b + 1
    assert all(sum(row[i] for row in walks) <= 2 for i in range(len(E)))
    for x, selected in ((G, walks[: len(E) - q + 1]), (B, walks)):
        for row in selected:
            for j in set(x.values()):
                assert (
                    sum(z * ((x[i] == j) + (x[K[i]] == j)) for i, z in zip(E, row)) % 2
                    == 0
                )
    st = links(n, local)
    z = {st[i] for i in ports}
    assert all(B[st[i]] == B[i] for i in ports)
    cm = links(n, local + [(i, K[i]) for i in E])
    parts = {cm[i] for i in ports}
    assert len(z) == b + len(parts) - 1
    for h in parts:
        edges = [k for k, i in enumerate(E) if cm[i] == h]
        verts = {st[i] for i in ports if cm[i] == h}
        assert (
            rank([[row[k] for k in edges] for row in walks], 2)
            == len(edges) - len(verts) + 1
        )
    stats["split"] += int(len(parts) > 1)
    stats["nontrivial join"] += int(q > b)
    stats["many blocks"] += int(b > 1)


def main():
    stats = Counter()
    rng = Random(9332)
    for n in range(1, 11):
        invs = list(involutions(n))
        for q in range(n // 2 + 1):
            V = cyc(n, *[(i, i + 1) for i in range(0, 2 * q, 2)])
            ks = [k for k in invs if mul(k, V, k, V, k, V, k, V) == tuple(range(n))]
            if n <= 6:
                for K in ks:
                    for H in invs:
                        check(K, V, H, stats)
            else:
                for _ in range(1500):
                    check(rng.choice(ks), V, rng.choice(invs), stats)
    print(stats)


if __name__ == "__main__":
    main()
