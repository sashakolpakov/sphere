"""Recover signed paths from free product identities on two lists."""

from itertools import chain, permutations, product
from random import Random

from verify_two_block_orders import circle, connect, nc, paths, reduce


def inverse(w):
    return [-i for i in reversed(w)]


def power(w, n):
    return (w if n >= 0 else inverse(w)) * abs(n)


def check_identity(pi, words):
    lhs = reduce(chain.from_iterable(words[i] for i in pi))
    rhs = reduce(chain.from_iterable([i, *w, -i] for i, w in words.items()))
    assert lhs == rhs


def check_skew(pi, words):
    matrix = {i: {j: w.count(j) - w.count(-j) for j in words} for i, w in words.items()}
    inv = [(i, j) for i in pi for j in pi if i < j and pi.index(i) > pi.index(j)]
    for a in pi:
        for b in pi:
            wedge = sum(
                matrix[i][a] * matrix[j][b] - matrix[i][b] * matrix[j][a]
                for i, j in inv
            )
            assert matrix[a][b] - matrix[b][a] + wedge == 0


def check_matching(pi, words, rng):
    check_identity(pi, words)
    check_skew(pi, words)
    d = {i: len(w) for i, w in words.items()}
    t = circle(d, pi[::-1])
    label = {}
    for i, w in words.items():
        assert w and reduce(w) == w
        label["L", i] = i
        label["R", i] = -i
        for k, x in enumerate(w, 1):
            label["I", i, k] = x
            label["E", i, k] = -x

    # Check different choices of starting gap for adjacent cancellations.
    for start in {0, rng.randrange(len(t)), len(t) - 1}:
        stack = []
        edges = {}
        for slot in t[start:] + t[:start]:
            if stack and label[stack[-1]] == -label[slot]:
                connect(edges, stack.pop(), slot)
            else:
                stack.append(slot)
        assert not stack and nc(t, edges)
        table, _ = paths(d, edges)
        got = {}
        for i, length in d.items():
            got[i] = []
            for k in range(1, length + 1):
                j, _, sign = table[i, k]
                got[i].append(sign * j)
        assert got == words


def inserted(pi, signs):
    words = {}
    for i, sign in enumerate(signs, 1):
        suffix = [j for j in pi[pi.index(i) + 1 :] if j < i]
        b = reduce(chain.from_iterable(words[j] for j in suffix))
        w = reduce(power(b + [i], sign))
        assert [a for a in w if abs(a) >= i] == [sign * i]
        words[i] = w
    return words


def pair_example():
    for p, q, s in product(range(-3, 4), repeat=3):
        w = reduce(power([1], p) + power([-1, 2], q))
        v = reduce(power([-1, 2], -q) + power([2], s))
        check_identity((1, 2), {1: w, 2: v})
    words = {1: [1, 2], 2: [-2, 1, 2, 2, 2]}
    assert reduce([-2 if a == 1 else a for a in words[2]]) == [2]
    maps = {1: [1, 2, 0, 3], 2: [2, 0, 3, 1]}
    for i in (1, 2):
        maps[-i] = [maps[i].index(s) for s in range(4)]
        state = 0
        for x in words[i]:
            state = maps[x][state]
        assert state == 0 and maps[i][0] != 0
    return words


def main():
    rng = Random(32613)
    check_matching((1, 2), pair_example(), rng)
    for m in range(1, 7):
        for pi in permutations(range(1, m + 1)):
            for signs in ([1] * m, [-1] * m, rng.choices([-1, 1], k=m)):
                check_matching(pi, inserted(pi, signs), rng)
    print("Free products, skew identity, path recovery and subgroup checks passed.")


if __name__ == "__main__":
    main()
