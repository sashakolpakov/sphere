"""Recognize all numerical lifts of an ordered Hamilton edge list via parity."""

from itertools import permutations
from random import Random

from verify_five_directed_returns import parts, transitive
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import cycles, mul, perm


def toggle(x, mask):
    return tuple(j if mask >> (i // 2) & 1 else i for i, j in enumerate(x))


def requirements(b, x):
    # Left switches, with chord endpoints i and Xi in the joined cycle.
    owner = {i: min(row) for row in parts(b) for i in row}
    tree = 0
    p = b
    for i in range(0, len(b), 2):
        j = x[i]
        if owner[i] != owner[j]:
            tree |= 1 << (i // 2)
            p = mul(perm(len(b), (i, j)), p)
            owner = {k: min(row) for row in parts(p) for k in row}
    assert cycles(p) == 1
    where = {i: j for j, i in enumerate(parts(p)[0])}
    for i in range(0, len(b), 2):
        l, r = sorted((where[i], where[x[i]]))
        for j in range(0, i, 2):
            if (l < where[j] < r) != (l < where[x[j]] < r):
                yield (
                    i // 2,
                    j // 2,
                    1 ^ ((tree >> (i // 2)) & 1) ^ ((tree >> (j // 2)) & 1),
                )


def solutions(n, rows):
    graph = [[] for _ in range(n)]
    for i, j, v in rows:
        graph[i].append((j, v))
        graph[j].append((i, v))
    bits = {}
    components = []
    for start in range(n):
        if start in bits:
            continue
        todo = [start]
        bits[start] = 0
        for i in todo:
            for j, v in graph[i]:
                if j in bits:
                    if bits[i] ^ bits[j] != v:
                        return None
                else:
                    todo.append(j)
                    bits[j] = bits[i] ^ v
        components.append(todo)
    return bits, components


def candidates(edges):
    m = len(edges)
    n = 2 * m
    a = [-1] * n
    slots = [2 * i for i in range(m)]
    for i, (p, q) in enumerate(edges):
        a[2 * i + 1] = slots[p]
        slots[p] += 1
        a[(2 * i + 2) % n] = slots[q]
        slots[q] += 1
    assert sorted(a) == list(range(n))
    x = tuple(i ^ 1 for i in range(n))
    y = perm(n, *[(i, (i + 1) % n) for i in range(1, n, 2)])
    a = tuple(a)
    d = mul(a, y)
    rows = [[1 + i, -1 - p, 1 + (i + 1) % m, -1 - q] for i, (p, q) in enumerate(edges)]
    if nullity((perm(m),), rows + [[1]]):
        return None
    assert transitive(x, a) and transitive(x, d)
    eq = [*requirements(a, x), *requirements(d, x)]
    result = solutions(m, eq)
    predicted = set()
    if result is not None:
        bits, parts_ = result
        predicted = {sum(v << k for k, v in bits.items())}
        for piece in parts_:
            mask = sum(1 << i for i in piece)
            predicted |= {t ^ mask for t in predicted}
    if m <= 10:
        actual = set()
        for subset in range(1 << m):
            b = mul(toggle(x, subset), a)
            count = sum(cycles(g) for g in (b, mul(b, x), mul(b, y), mul(b, y, x)))
            assert count <= 2 * m + 4
            if count == 2 * m + 4:
                actual.add(subset)
        assert actual == predicted
    return len(predicted)


def main():
    rng = Random(2031)
    observed = set()
    for m in range(1, 11):
        for _ in range(40):
            b = rng.sample(range(m), m)
            z = list(zip(b, b[1:] + b[:1]))
            rng.shuffle(z)
            edges = [tuple(rng.sample(row, 2)) for row in z]
            observed.add(candidates(edges))
    for t in permutations(range(4)):
        observed.add(candidates([(j, (j + 1) % 4) for j in t]))
    assert {None, 0, 2} <= observed
    print("Simultaneous parity test for all lifts of the signed Hamilton lists passed")


if __name__ == "__main__":
    main()
