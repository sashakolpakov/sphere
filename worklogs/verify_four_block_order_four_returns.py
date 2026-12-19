"""Compare cubic-graph transports with both mixed returns over the diagonal C4."""

from collections import Counter
from random import Random

from verify_positive_tree_branch_extension import cycles


def inverse(word):
    return tuple(-i for i in reversed(word))


def cyclic(word):
    result = []
    for i in word:
        if result and result[-1] == -i:
            result.pop()
        else:
            result.append(i)
    while len(result) > 1 and result[-1] == -result[0]:
        result = result[1:-1]
    if not result:
        return ()
    s = tuple(result)
    return min(w[j:] + w[:j] for w in (s, inverse(s)) for j in range(len(w)))


def return_words(table):
    return Counter(
        cyclic(tuple(x for i in orbit for x in table[i][1]))
        for orbit in cycles([target for target, _ in table])
    )


def transposition(p, u, v):
    n = len(p)
    t = tuple(v if i == u else u if i == v else i for i in range(n))
    curve = []
    for i, j in enumerate(p):
        w = (n + 1,) if j == u else (-n - 1,) if j == v else ()
        curve.append((t[j], (-i - 1, j + 1) + w))
    rows = return_words(curve)
    del rows[()]
    if any({u, v}.issubset(s) for s in map(set, cycles(p))):
        assert rows == {cyclic((-u - 1, v + 1, -n - 1)): 2}
    else:
        assert not rows


def forest_comparison(p, rng):
    n = len(p)
    orbits = cycles(p)
    w = list(range(n))
    steps = [() for _ in p]
    spare = []
    internal = 0
    for orbit in orbits:
        available = list(orbit)
        for _ in range(rng.randint(0, len(orbit) // 2)):
            j = rng.randrange(len(available) - 1)
            u, v = available[j : j + 2]
            del available[j : j + 2]
            w[u], w[v] = v, u
            steps[u] = (-u - 1, v + 1)
            steps[v] = inverse(steps[u])
            internal += 1
        spare.append(available)

    def returns():
        return [(w[j], (-i - 1, j + 1) + steps[j]) for i, j in enumerate(p)]

    assert len(cycles([w[j] for j in p])) == len(orbits) + internal
    assert set(return_words(returns())) == {()}
    joined = 0
    for j, available in enumerate(spare):
        previous = [k for k in range(j) if spare[k]]
        if available and previous:
            u, v = available.pop(), spare[rng.choice(previous)].pop()
            w[u], w[v] = v, u
            steps[u], steps[v] = (n + j + 1,), (-n - j - 1,)
            joined += 1
    assert len(cycles([w[j] for j in p])) == len(orbits) + internal - joined
    assert set(return_words(returns())) == {()}


def check(perms):
    n = len(perms[0])
    inverses = [tuple(p.index(i) for i in range(n)) for p in perms]

    def apply(i, path):
        word = []
        for item in path:
            k = abs(item) - 1
            p = perms[k]
            if item > 0:
                word.append(k * n + i + 1)
                i = p[i]
            else:
                i = inverses[k][i]
                word.append(-k * n - i - 1)
        return i, tuple(word)

    edges = ((), (1,), (1, 3, 2), (2,))
    original = Counter()
    for direction in (1, -1):
        table = []
        for h in range(4):
            for i in range(n):
                # a first on the black bank, then b or b^{-1} on the white bank
                k = (h + 1) % 4
                l = (k + direction) % 4
                target, word = apply(i, edges[k] + inverse(edges[l]))
                table.append((l * n + target, word))
        original.update(return_words(table))
    simplified = Counter()
    for path in ((1,), (2,), (1, 3), (3, 2), (3,), (1, -2, -3, -1, 2)):
        simplified.update(return_words([apply(i, path) for i in range(n)]))
    assert original == simplified
    # The literal white rotation closes after four steps with each edge-voltage
    # immediately reversed at the next corner.
    for h in range(4):
        path = ()
        for j in range(4):
            k = (h + j) % 4
            path += edges[k] + inverse(edges[(k + 1) % 4])
        for i in range(n):
            target, word = apply(i, path)
            assert target == i and not cyclic(word)


def main():
    rng = Random(124631)
    count = 0
    for n in range(1, 24):
        for _ in range(12):
            p, r, w = [tuple(rng.sample(range(n), n)) for _ in range(3)]
            check((p, r, w))
            check((p, r, tuple(range(n))))
            if n > 1:
                u, v = rng.sample(range(n), 2)
                transposition(p, u, v)
                transposition(r, u, v)
            forest_comparison(p, rng)
            count += 2
    print(f"Checked {count} induced word systems through 92 total sites.")


if __name__ == "__main__":
    main()
