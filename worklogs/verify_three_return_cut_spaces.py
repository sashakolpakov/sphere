"""Check the three cut-space identities without using the order of a tour."""

from collections import Counter
from random import Random

from verify_binary_four_return_rank import rank
from verify_half_turn_group import tree
from verify_one_involution_tree_switches import rows
from verify_two_hub_rotations import o


def mask(bits):
    return sum(1 << i for i in bits)


def dots(a, b):
    return [mask(i for i, y in enumerate(b) if (x & y).bit_count() % 2) for x in a]


def dependencies(a):
    pivots = {}
    for i, x in enumerate(a):
        y = 1 << i
        while x:
            j = x.bit_length()
            if j not in pivots:
                pivots[j] = x, y
                break
            s, t = pivots[j]
            x ^= s
            y ^= t
        else:
            yield y


def combo(a, v):
    z = 0
    for i, x in enumerate(a):
        if v >> i & 1:
            z ^= x
    return z


def change(X, F, G, A):
    joined = X + G
    supported = list(dependencies([z & ~A for z in joined]))
    subgroup = [combo(joined, y) for y in supported]
    pieces = [combo(X, y) for y in supported]
    nullity = rank(subgroup) - rank(dots(pieces, pieces))
    rho = rank([x & A for x in F])
    assert rank(subgroup) == A.bit_count() - rho
    return rho - nullity


def check(q, rng, stats):
    b = tuple((i + q) % (2 * q) for i in range(2 * q))
    v = tuple(rng.sample(range(2 * q), 2 * q))
    if o(b, v) != 1:
        return
    edge = {}
    for i, j in enumerate(v):
        x, y = 4 * (i % q) + i // q, 4 * (j % q) + 2 + j // q
        edge[x] = y
        edge[y] = x
    labels = rng.sample([1, 2, 3], 3)
    circuits = [rows(edge, [a] * q) for a in labels]
    joint = [mask(i for i in row if i % 4 < 2) for rr in circuits for row in rr]
    if rank(joint) != q + 1:
        return
    cuts = [
        [
            mask(i for i in range(q) if sum(4 * i + j in row for j in range(4)) == 2)
            for row in rr[:-1]
        ]
        for rr in circuits
    ]
    delta = sum(map(len, cuts)) - q
    for i, x in enumerate(cuts):
        y, z = cuts[i - 1], cuts[i - 2]
        assert not any(dots(x, y + z))
        assert rank(y + z) + len(x) == q
        assert len(x) - rank(dots(x, x)) == delta
    X, W, D = cuts
    src = {i: k for k, row in enumerate(circuits[0]) for i in row}
    other = 1 if labels[0] != 1 else 2
    S = mask(
        i // 4
        for i in tree(
            src,
            {i: src[i + other] for i in range(0, len(src), 4)},
            [4 * j for j in rng.sample(range(q), q)],
        )
    )
    assert S.bit_count() == len(X)
    K = [combo(X, c) for c in dependencies([z & ~S for z in X])]
    for A in (0, S, rng.randrange(1 << q)):
        E = A ^ S
        cost = 0
        for Y, Z, f, g, P in (
            (W, D, labels[1], labels[2], A),
            (D, W, labels[2], labels[1], E),
        ):
            drop = change(X, Y, Z, P)
            assert (
                len(rows(edge, [g if P >> i & 1 else f for i in range(q)]))
                == len(Y) + 1 - drop
            )
            cost += drop
        assert cost >= delta
        if A == 0:
            assert cost <= len(X) - 2 * len(K) + rank(dots(K, K))
    stats[delta] += 1


def main():
    rng = Random(17634)
    stats = Counter()
    for q in range(1, 15):
        for _ in range(90):
            check(q, rng, stats)
    assert stats[0] and stats[1]
    print("Three cut spaces and circuit counts by surplus", stats)


if __name__ == "__main__":
    main()
