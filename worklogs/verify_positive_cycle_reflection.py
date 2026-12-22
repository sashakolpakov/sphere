"""Binary losses, split cycles, omitted dual forests and bank reversal."""

from collections import Counter
from random import Random

from verify_positive_cycle_blocks import labels, sample
from verify_positive_cycle_forms import rank
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def span(S, edge, side):
    rows = []
    for w in orbs(S):
        if w[0] % 2 != side:
            continue
        row = 0
        for x in w:
            assert x % 2 == side
            row ^= 1 << edge[x]
        rows.append(row)
    return rows


def forest(vertices, pairs):
    groups = list(range(len(set(vertices.values()))))
    tree = set()
    for i, (x, y) in enumerate(pairs):
        u, v = groups[vertices[x]], groups[vertices[y]]
        if u != v:
            groups = [u if w == v else w for w in groups]
            tree.add(i)
    return tree


def split(R, E, M, side, r, rside, rng, stats):
    n = len(R)
    m = n // 4
    T = cyc(n, *[(i, R[i]) for i in range(n) if i % 2 != side])
    v = o(T, E)
    f = o(T, M)
    z = o(T, M, E)
    assert rside == f - z
    delta = m - v + 2 * z - f
    t = v - c(R) - z + o(R, M)
    assert delta >= 0 and t >= 0 and delta + t == r - rside
    stats["exceptions"] += delta
    stats["relinks"] += t
    V = labels(orbs(E, T))
    D = labels(orbs(T, M))
    edge = orbs(E, M)
    rng.shuffle(edge)
    x = [rng.choice(w) for w in edge]
    first = forest(V, [(i, M[i]) for i in x])
    y = [i for j, i in enumerate(x) if j not in first]
    second = forest(D, [(i, E[i]) for i in y])
    assert len(first) == v - z and len(second) == f - z
    # Remove the two M pairs of every dual-tree edge.
    links = list(M)
    src = [y[j] for j in second]
    rng.shuffle(src)
    for j, i in enumerate(src):
        for p in [i, E[i], M[i], M[E[i]]]:
            links[p] = E[p]
        assert o(T, tuple(links)) == f - j - 1
    assert o(T, tuple(links)) == z
    stats["dual edges"] += len(src)
    # Each pair must split in every restoration order.
    rng.shuffle(src)
    for j, i in enumerate(src):
        for p in [i, E[i], M[i], M[E[i]]]:
            links[p] = M[p]
        assert o(T, tuple(links)) == z + j + 1
    assert tuple(links) == M


def check(R, E, M, rng, stats, J=None):
    n = len(R)
    m = n // 4
    S = mul(R, M)
    r = m - c(R) + o(R, M)
    edge = labels(orbs(E, M))
    rows = [span(S, edge, i) for i in range(2)]
    a, b = map(rank, rows)
    assert rank(rows[0] + rows[1]) <= r
    for side, rside in enumerate((a, b)):
        split(R, E, M, side, r, rside, rng, stats)
    if rank(rows[0] + rows[1]) != r:
        stats["controls"] += 1
        return False
    stats["passing"] += 1
    stats["two contributions"] += int(max(a, b) < r)
    F = list(M)
    for x, y in orbs(E):
        if x % 2 == 1 and rng.randrange(2):
            F[x], F[y] = F[y], F[x]
    pi = mul(S, inv(F), S, F)
    loss = n // 2 - sum(w[0] % 2 for w in orbs(pi))
    assert r - min(a, b) <= loss
    if J is not None:
        assert mul(J, M) == mul(M, J)
        assert mul(J, R, J) == inv(R)
        F = mul(J, M)
        assert mul(S, inv(F), S, F) == tuple(range(n))
        assert a == b == r
        stats["star"] += 1
    return True


def twins(k):
    # A pair of stars with 2k-1 leaves each, matched in reverse order.
    h = 4 * k
    R = cyc(2 * h, tuple(range(h)), tuple(range(h, 2 * h)))
    M = tuple(reversed(range(2 * h)))
    center = [(0, 2 * k)]
    leaves = [(i, h - i) for i in range(1, 2 * k)]

    def both(pairs):
        return pairs + [(M[x], M[y]) for x, y in pairs]

    E = cyc(2 * h, *both(center + leaves))
    J = cyc(2 * h, *both(leaves))
    return R, E, M, J


def main():
    rng = Random(7812)
    stats = Counter()
    for k in range(1, 25):
        R, E, M, J = twins(k)
        assert check(R, E, M, rng, stats, J)
    for weights in [[1], [3], [4], [3, 1], [1, 1, 1], [3, 4]]:
        blocks = [(k, side) for k in weights for side in range(2)]
        for _ in range(90):
            R, E, M = sample(blocks, rng)
            check(R, E, M, rng, stats)
            check(cyc(len(R), list(range(len(R)))), E, M, rng, stats)
    print(stats)
    assert stats["controls"] and stats["two contributions"]
    assert stats["relinks"] and stats["exceptions"] and stats["dual edges"]


if __name__ == "__main__":
    main()
