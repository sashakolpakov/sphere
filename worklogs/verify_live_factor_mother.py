"""Build both projections and the six-return action from an edit trace."""

from itertools import pairwise
from random import Random

from verify_matching_direct_product import classes, compare, cycles, invol
from verify_one_walk_free_group import inverse, mul


def coordinate(labels, lam):
    stack = []
    pairs = []
    for j, word in enumerate(labels):
        assert labels[lam[j]] == inverse(word)
        for k, x in enumerate(word):
            if stack and stack[-1][0] == -x:
                pairs.append((stack.pop()[1], (j, k)))
            else:
                stack.append((x, (j, k)))
    assert not stack
    return list(map(len, labels)), invol(pairs)


def build(trace, basis, actual):
    n = len(basis)
    assert len(trace) == 2 * n
    current = []
    names = []
    prefixes = []
    total = []
    order = []
    for i, gap in trace:
        if i < 0:
            assert current.pop(gap) == -i
        prefix = mul(*(basis[t] for t in current[:gap]))
        prefixes.append(prefix)
        if i > 0:
            assert i == len(order) + 1
            order.append(i)
            current.insert(gap, i)
        w = basis[i] if i > 0 else inverse(basis[-i])
        total = mul(prefix, w, inverse(prefix), total)
        assert total == mul(*(basis[t] for t in current))
        names.append(i)
    assert not current and not total
    ids = names[::-1]
    x = prefixes[::-1]
    steps = [mul(inverse(a), b) for a, b in pairwise(x)]
    b = sum(len(w) for w in basis.values()) + sum(map(len, steps))
    _root, join = classes(range(1, n + 1))
    col = 0
    left = []
    right = []
    lsteps = []
    for h, i in enumerate(ids):
        left.append([])
        right.append(basis[i] if i > 0 else inverse(basis[-i]))
        if h == len(ids) - 1:
            break
        tree = join(abs(i), abs(ids[h + 1]))
        col += not tree
        lsteps.append([] if tree else [col])
        left.append(lsteps[-1])
        right.append(steps[h])
    assert col == n
    left.extend(map(inverse, lsteps[::-1]))
    right.extend(map(inverse, steps[::-1]))
    m = len(left)
    pairs = [(2 * h, 2 * ids.index(-i)) for h, i in enumerate(ids) if i > 0]
    pairs.extend((2 * h + 1, m - 1 - h) for h in range(2 * n - 1))
    lam = invol(pairs)
    assert len(lam) == 2 * (3 * n - 1) == m
    p = {j: (lam[j] + 1) % m for j in range(m)}
    assert len(list(cycles(p))) == n
    data = [coordinate(row, lam) for row in [left, right]]
    assert 2 * m + sum(sum(w) for w, j in data) == 2 * (7 * n - 2 + b)
    assert compare(lam, data, actual=actual, full=n <= 2)
    recovered = [2 * n - 1 - lam[2 * (2 * n - 1 - h)] // 2 for h in range(2 * n)]
    assert recovered == [names.index(-t) for t in names]


def sample(n, rng):
    trace = []
    alive = []
    i = 1
    for _ in range(2 * n):
        if not alive or (i <= n and rng.randrange(2)):
            a = rng.randrange(len(alive) + 1)
            alive.insert(a, i)
            trace.append((i, a))
            i += 1
        else:
            a = rng.randrange(len(alive))
            trace.append((-alive.pop(a), a))
    return trace


def main():
    rng = Random(49110)
    traces = [
        [(1, 0), (2, 0), (-1, 1), (3, 1), (-2, 0), (-3, 0)],
        [(1, 0), (-1, 0)],
        [(1, 0), (2, 1), (-2, 1), (-1, 0)],
    ]
    for trace in traces:
        build(trace, {i: [i] for i, j in trace if i > 0}, True)
    for n in [2, 3, 5, 9, 17]:
        for j in range(8):
            basis = {i: [i] for i in range(1, n + 1)}
            for k in range(n):
                i, t = rng.sample(list(basis), 2)
                basis[i] = mul(inverse(basis[t]), basis[i])
            build(sample(n, rng), basis, actual=n == 2 and j == 0)
    print(
        "Interleaved edits, exact coset degree, both projections and matching recovery passed."
    )


if __name__ == "__main__":
    main()
