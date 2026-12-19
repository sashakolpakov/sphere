"""Verify the return-pair construction and its inverse without supplying a tower."""

from itertools import combinations
from random import Random

from verify_three_block_twisted_square import cycles, inverse, product


def returns(y, z):
    w = product(inverse(y), z)
    return [(s, frozenset(row)) for s, p in enumerate((y, z, w)) for row in cycles(p)]


def read(y, z, base):
    order = [base]
    names = {base: 0}
    record = []
    for i in order:
        for j in (y[i], z[i]):
            if j not in names:
                names[j] = len(order)
                order.append(j)
            record.append(names[j])
    assert len(names) == len(y)
    return tuple(record), order


def inspect(y, z):
    n = len(y)
    walks = [read(y, z, i) for i in range(n)]
    same = [order for word, order in walks if word == walks[0][0]]
    assert len(same) == 2
    deck = dict(zip(*same, strict=True))
    assert all(deck[i] != i and deck[deck[i]] == i for i in range(n))
    rows = returns(y, z)
    assert len(rows) == n + 2
    action = [rows.index((s, frozenset(deck[i] for i in row))) for s, row in rows]
    assert sum(i == j for i, j in enumerate(action)) == 2
    b = product(inverse(z), product(y, z))
    d = product(b, z)
    assert product(d, d) == product(y, product(d, z))
    killed = {i for i in range(n) if b[i] == i}
    assert len(killed) == n // 2
    assert all(
        z[i] in killed and z[b[i]] in killed for i in range(n) if i not in killed
    )
    return min(walks)[0], deck, action


def double(y, z, pair):
    n = len(y)
    rows = returns(y, z)
    index = {(s, i): r for r, (s, sites) in enumerate(rows) for i in sites}
    graph = [[] for _ in rows]
    w = product(inverse(y), z)
    for i in range(n):
        r = index[2, i]
        for s, j in ((0, w[i]), (1, i)):
            t = index[s, j]
            graph[r].append((t, s, j))
            graph[t].append((r, s, j))
    root, goal = pair
    path = {root: set()}
    stack = [root]
    while stack:
        i = stack.pop()
        for j, s, u in graph[i]:
            if j not in path:
                path[j] = path[i] | {(s, u)}
                stack.append(j)
    assert len(path) == n + 2
    return tuple(
        tuple(
            2 * p[i] + (bit ^ int((s, i) in path[goal]))
            for i in range(n)
            for bit in range(2)
        )
        for s, p in enumerate((y, z))
    )


def recover(a, b, deck):
    reps = sorted(i for i in range(len(a)) if i < deck[i])
    point = {x: j for j, i in enumerate(reps) for x in (i, deck[i])}
    parent = tuple(tuple(point[p[i]] for i in reps) for p in (a, b))
    rows = returns(*parent)
    active = [
        rows.index((s, frozenset(point[x] for x in r)))
        for s, r in returns(a, b)
        if all(deck[x] in r for x in r)
    ]
    return parent, tuple(sorted(active))


def main():
    y, z = (2, 1, 0, 3), (1, 2, 3, 0)
    rng = Random(38501)
    checked = 0
    for _ in range(6):
        n = len(y)
        _, _, action = inspect(y, z)
        eligible = [j for j, (s, r) in enumerate(returns(y, z)) if s != 0 or len(r) > 1]
        assert len(eligible) == n // 2 + 2
        choices = {}
        for i, j in combinations(eligible, 2):
            other = tuple(sorted((action[i], action[j])))
            if (i, j) == other:
                continue
            choices[i, j] = min((i, j), other)
        assert len(choices) >= n * n // 8
        pairs = list(choices)
        if n > 16:
            pairs = rng.sample(pairs, min(16, len(pairs)))
        seen = {}
        for pair in pairs:
            a, b = double(y, z, pair)
            key, deck, _ = inspect(a, b)
            assert recover(a, b, deck) == ((y, z), pair)
            assert seen.setdefault(key, choices[pair]) == choices[pair]
            checked += 1
        assert len(seen) == len({choices[p] for p in pairs})
        y, z = double(y, z, rng.choice(pairs))
    print(
        f"Verified {checked} double extensions through {len(y)} names, both returns and inverse classes."
    )


if __name__ == "__main__":
    main()
