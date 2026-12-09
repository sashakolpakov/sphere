#!/usr/bin/env python3
"""Algebraic checks for ternary relative orders, with no manifold census."""
from itertools import combinations, permutations
from math import factorial


def compose(p, q):
    return [p[q[i]] for i in range(len(p))]


def inverse(p):
    out = [0] * len(p)
    for i, v in enumerate(p):
        out[v] = i
    return out


def cycle_map(word):
    out = list(range(len(word)))
    for a, b in zip(word, word[1:] + word[:1]):
        out[a] = b
    return out


def cycles(p):
    todo, out = set(range(len(p))), []
    while todo:
        x, word = min(todo), []
        while x in todo:
            todo.remove(x)
            word.append(x)
            x = p[x]
        assert x == word[0]
        out.append(word)
    return out


def triple_partitions(items):
    if not items:
        yield ()
        return
    first, *rest = items
    for pair in combinations(rest, 2):
        remain = tuple(x for x in rest if x not in pair)
        for part in triple_partitions(remain):
            yield ((first,) + pair,) + part


def test_partitions():
    d = 9
    Q = [(i + 1) % d for i in range(d)]
    outputs = set()
    for partition in triple_partitions(tuple(range(d))):
        F, pi = Q[:], list(range(d))
        for triple in partition:
            word = cycles(F)[0]
            a, b, c = [x for x in word if x in triple]
            factor = list(range(d))
            factor[a], factor[b], factor[c] = b, c, a
            other = inverse(factor)
            assert len(cycles(compose(F, factor))) == 1
            assert len(cycles(compose(F, other))) == 3
            F = compose(F, factor)
            pi = compose(pi, factor)
        assert F == compose(Q, pi)
        assert len(cycles(F)) == 1
        assert {frozenset(c) for c in cycles(pi)} == {
            frozenset(t) for t in partition}
        outputs.add(tuple(F))
    expected = factorial(d) // (6 ** 3 * factorial(3))
    assert len(outputs) == expected == 280


def test_explicit():
    for g in range(1, 7):
        A = lambda i: i
        C = lambda i: g + i
        B = lambda i: 2 * g + i
        q_word = [x for i in range(g) for x in (A(i), C(i))]
        q_word += [B(i) for i in range(g)]
        Q = cycle_map(q_word)
        for sigma in permutations(range(g)):
            pi = list(range(3 * g))
            for i, j in enumerate(sigma):
                a, c, b = A(i), C(i), B(j)
                pi[a], pi[c], pi[b] = c, b, a
            R = compose(Q, pi)
            inv = inverse(sigma)
            expected = [A(i) for i in range(g)]
            expected += [x for j in range(g) for x in (B(j), C(inv[j]))]
            assert R == cycle_map(expected)
            assert all(len(c) == 3 for c in cycles(compose(inverse(Q), R)))
            assert [R[B(j)] - g for j in range(g)] == inv


if __name__ == "__main__":
    test_partitions()
    test_explicit()
    print("280 triple partitions and all explicit permutations through g=6 passed")
