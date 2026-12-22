"""Half-turn reduction of the pinned positive incidence matrix."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_three_forests import det
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def check(u, stats):
    d = len(u)
    q = d // 2
    a = cyc(d, tuple(range(d)))
    b = tuple((i + q) % d for i in range(d))
    v = mul(a, u)
    w = mul(b, v)
    assert u[0] == q
    if c(u) + c(v) + c(w) != d + 2:
        return
    M = [
        [int(i in C) for i in range(1, d)]
        for g in (u, v, w)
        for C in orbs(g)
        if 0 not in C
    ]
    h = det(M)
    stats["condition"] += 1
    if o(v, b) > 1:
        assert h == 0
        stats["disconnected"] += 1
        return
    trees = orbs(b, u)
    if len(trees) != c(u) - q + 1:
        assert h % 2 == 0
        stats["extra cycle"] += 1
        return
    stats["forest"] += 1
    other = mul(inv(v), b, v)
    assert other == mul(inv(u), b, u)
    assert set(map(frozenset, orbs(b, other))) == set(map(frozenset, trees))
    assert 0 in trees[0]
    r = len(trees) - 1
    assert r % 2 == 0
    coords = {}
    for j, C in enumerate(trees):
        sign = {C[0]: 1}
        queue = [C[0]]
        for x in queue:
            for y, t in [(u[x], sign[x]), (b[x], -sign[x])]:
                if y not in sign:
                    sign[y] = t
                    queue.append(y)
                elif j:
                    assert sign[y] == t
        for i in C:
            coords[i] = [sign[i] * int(k + 1 == j) for k in range(r)]
    matrix = [[0] * r for _ in range(r)]
    for i in range(q):
        prev = coords[(i - 1) % d]
        now = coords[i]
        for j in range(r):
            for k in range(r):
                matrix[j][k] += prev[j] * now[k] - now[j] * prev[k]
    assert det(matrix) == h * h
    if r:
        stats["positive size"] += 1
        if h:
            stats["nonzero"] += 1
        if abs(h) > 1:
            stats["nonunit"] += 1


def random_tree_list(q, rng):
    # At a new pair, attach one end to a previous rotation or start a fresh tree.
    d = 2 * q
    u = list(range(d))
    sides = []
    for i in rng.sample(range(1, q), q - 1):
        x = rng.choice((i, i + q))
        if sides and rng.randrange(4):
            j = rng.choice(sides)
            u[x], u[j] = u[j], x
        sides.extend([i, i + q])
    u[0], u[q] = q, 0
    if sides and rng.randrange(2):
        j = rng.choice(sides)
        u[q], u[j] = u[j], 0
    return tuple(u)


def main():
    stats = Counter()
    for q in range(1, 5):
        for tail in permutations(i for i in range(2 * q) if i != q):
            check((q,) + tail, stats)
    rng = Random(19371)
    for q in range(5, 15):
        for _ in range(560):
            check(random_tree_list(q, rng), stats)
    print(stats)
    assert all(
        stats[k]
        for k in ("extra cycle", "forest", "disconnected", "nonzero", "nonunit")
    )


if __name__ == "__main__":
    main()
