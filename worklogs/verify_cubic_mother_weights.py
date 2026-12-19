"""Check signed directions, integer levels and inverse differences on cubic lists."""

from itertools import combinations, product
from math import comb
from random import Random

from verify_all_vertex_product_minors import double
from verify_original_index_mixed_direction import determinant
from verify_surplus_cycles_in_the_paired_triple_test import presentations
from verify_uniform_reset_doubly_cubic import register


def matrix(words, n):
    return [[w.count(i) - w.count(-i) for i in range(1, n + 1)] for w in words]


def transpose(a):
    return list(map(list, zip(*a)))


def inverse(a):
    det = determinant(a)
    assert abs(det) == 1
    return [
        [
            (-1) ** (i + j)
            * det
            * determinant([r[:i] + r[i + 1 :] for r in a[:j] + a[j + 1 :]])
            for j in range(len(a))
        ]
        for i in range(len(a))
    ]


def apply(a, b):
    return [sum(x * y for x, y in zip(row, b, strict=True)) for row in a]


def sign(x):
    assert x
    return 1 if x > 0 else -1


def weights(words, x, delta):
    assert all(v % 2 for v in x)
    assert apply(matrix(words, len(x)), x) == list(delta)
    d = [(abs(v) - 1) // 2 for v in x]
    triples = []
    for w, rhs in zip(words, delta, strict=True):
        signs = [sign(v * x[abs(v) - 1]) for v in w]
        major = sum(signs)
        assert abs(major) == 1
        k = signs.index(-major)
        p, a, b = (abs(w[i % 3]) - 1 for i in range(k, k + 3))
        assert d[p] == d[a] + d[b] + (1 - major * rhs) // 2
        triples.append((p, a, b))
    return d, triples


def levels(d, triples):
    u = {i for i, val in enumerate(d) if val == 0}
    component = list(range(len(d)))
    roots = set()
    for p, a, b in triples:
        if d[p] > max(d[a], d[b]):
            roots.add(p)
        for q in (a, b):
            if d[p] == d[q] > 0:
                component = [
                    component[p] if v == component[q] else v for v in component
                ]
    target = set(component) - {component[j] for j in roots | u}
    seeds = u | {component.index(c) for c in target}
    assert len(seeds) <= 4 * len(u) + len(d) - len({p for p, _, _ in triples})
    known = seeds.copy()
    while len(known) < len(d):
        old = len(known)
        for t in triples:
            if sum(j not in known for j in t) == 1:
                known.update(t)
        assert len(known) > old


def forest(words, delta, eta):
    vertices = [[] for _ in range(2 * len(words))]
    for i, w in enumerate(words):
        for t, v in enumerate(w):
            j = abs(v) - 1
            item = (3 * i + t, sign(v) * delta[i] * eta[j])
            vertices[i].append(item)
            vertices[len(words) + j].append(item)
    chosen = set()
    for items in vertices:
        major = sum(s for _, s in items)
        assert len(items) == 3 and abs(major) == 1
        chosen.update(edge for edge, s in items if s != major)
    comp = list(range(len(vertices)))
    for edge in chosen:
        i, t = divmod(edge, 3)
        j = len(words) + abs(words[i][t]) - 1
        assert comp[i] != comp[j]
        comp = [comp[i] if c == comp[j] else c for c in comp]
    assert len(set(comp)) == len(vertices) - len(chosen)


def trails(words, inv):
    # For a word (a,b,c) the three turns join -a to b, -b to c, -c to a.
    vectors = [[0] * len(words)] + inv
    for i, j in combinations(range(len(vectors)), 2):
        edges = []
        for row, w in enumerate(words):
            if (vectors[i][row] + vectors[j][row]) % 2:
                edges.extend((-a, b) for a, b in zip(w, w[1:] + w[:1]))
        odd = set()
        for a, b in edges:
            odd.symmetric_difference_update([a])
            odd.symmetric_difference_update([b])
        assert odd == {i, j, -i, -j} - {0}
        ends = []
        while odd:
            start = odd.pop()
            end = start
            while True:
                k = next(k for k, e in enumerate(edges) if end in e)
                a, b = edges.pop(k)
                end = b if a == end else a
                if end in odd:
                    odd.remove(end)
                    ends.append((start, end))
                    break
        assert any(abs(a) == abs(b) == j for a, b in ends) or (
            len(ends) == 2 and all({abs(a), abs(b)} == {i, j} for a, b in ends)
        )


def check(words):
    n = len(words)
    a = matrix(words, n)
    if abs(determinant(a)) != 1:
        return False
    inv = inverse(a)
    trials = []
    for delta in product((1, -1), repeat=n):
        x = apply(inv, delta)
        d, t = weights(words, x, delta)
        levels(d, t)
        trials.append((sum(map(abs, x)), delta, x))
    _, delta, x = max(trials)
    eta = list(map(sign, x))
    y = apply(transpose(inv), eta)
    assert list(map(sign, y)) == list(delta)
    dual = [
        [sign(v) * (i + 1) for i, w in enumerate(words) for v in w if abs(v) == j]
        for j in range(1, n + 1)
    ]
    levels(*weights(dual, y, eta))
    forest(words, delta, eta)
    for j, row in enumerate(inv):
        m = sum(x != 0 for x in row)
        small = sum(abs(vec[j]) == 1 for _, _, vec in trials)
        assert small * 2**m <= len(trials) * 2 * comb(m, m // 2)
    trails(words, inv)
    return True


def rectangular():
    words, _, circuits, _ = presentations(double())
    n = len(words)
    a = matrix(words, len(circuits))
    cols = next(
        c
        for c in combinations(range(len(circuits)), n)
        if determinant([[r[i] for i in c] for r in a])
    )
    inv = inverse([[r[i] for i in cols] for r in a])
    for delta in product((1, -1), repeat=n):
        z = apply(inv, [(d - sum(row)) // 2 for d, row in zip(delta, a, strict=True)])
        x = [1] * len(circuits)
        for i, b in zip(cols, z, strict=True):
            x[i] += 2 * b
        weights(words, x, delta)


def main():
    rectangular()
    for depth in range(4):
        assert check(
            [[a + 1, b + 1, -i - 1] for i, (a, b) in enumerate(register(depth))]
        )
    rng = Random(423)
    for n in range(2, 8):
        successes = 0
        for _ in range(50):
            slots = [rng.choice((1, -1)) * i for i in range(1, n + 1) for _ in range(3)]
            rng.shuffle(slots)
            successes += check([slots[i : i + 3] for i in range(0, len(slots), 3)])
        assert successes
    print(
        "Verified odd weights, level recovery, mutual pairs and binary path endpoints."
    )


if __name__ == "__main__":
    main()
