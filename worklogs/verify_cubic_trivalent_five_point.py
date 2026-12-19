"""Check the signed cubic inverse directly in the two five-position permutations."""

from functools import reduce
from operator import xor


def compose(*perms):
    out = list(range(len(perms[0])))
    for perm in perms:
        out = [perm[i] for i in out]
    return out


def inverse(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return out


def cycles(p):
    seen = set()
    out = []
    for i in range(len(p)):
        if i in seen:
            continue
        cycle = []
        while i not in seen:
            seen.add(i)
            cycle.append(i)
            i = p[i]
        out.append(cycle)
    return out


def rank(rows):
    pivots = {}
    for v in rows:
        while v:
            i = v.bit_length() - 1
            if i not in pivots:
                pivots[i] = v
                break
            v ^= pivots[i]
    return len(pivots)


def wreath(base, fibre):
    d = len(fibre[0])
    return [base[i] * d + j for i, perm in enumerate(fibre) for j in perm]


def check(words):
    g = len(words)
    d = 6 * g
    identity = list(range(d))
    W = [i - i % 3 + (i % 3 + (1 if i % 6 < 3 else -1)) % 3 for i in identity]
    J = [i + (3 if i % 6 < 3 else -3) for i in identity]
    eta = identity[:]
    edge = identity[:]
    used = [0] * g
    rows = []
    for word in words:
        a = []
        row = 0
        for letter in word:
            r = abs(letter) - 1
            a.append(6 * r + used[r] + (3 if letter < 0 else 0))
            used[r] += 1
            row ^= 1 << r
        rows.append(row)
        for i, j in zip(a, a[1:] + a[:1]):
            eta[i] = j
            edge[J[i]] = j
            edge[j] = J[i]
    assert used == [3] * g
    assert compose(inverse(eta), J, eta) == edge

    gamma = compose(J, inverse(eta), J)
    A = compose(J, W)
    H = compose(inverse(W), eta, W)
    E = compose(J, gamma, W)
    U = wreath([2, 3, 0, 4, 1], [identity, identity, H, identity, identity])
    V = wreath([1, 0, 3, 4, 2], [inverse(W), W, compose(inverse(W), A), W, compose(W, E)])
    gen = cycles(U)
    name = [0] * len(U)
    for k, cycle in enumerate(gen):
        for i in cycle:
            name[i] = k
    rel = [reduce(xor, (1 << name[i] for i in row), 0) for row in cycles(V)]
    assert len(gen) == len(rel)
    assert len(gen) - rank(rel) == 2 * (g - rank(rows))
    F = compose(inverse(V), U, V)
    native = 2 * len(gen) + len(cycles(compose(U, inverse(F)))) - 5 * d
    assert native == len(cycles(compose(W, edge))) - g


def inv_word(w):
    return [-i for i in reversed(w)]


def red(*words):
    out = []
    for w in words:
        for i in w:
            if out and out[-1] == -i:
                out.pop()
            else:
                out.append(i)
    return out


def mixed():
    s1, s2, z = [1], [2], [3]
    s3 = s1 + s2
    p = [s1, s2, red(inv_word(s3), z)]
    n = [red(s2, inv_word(s3)), red(inv_word(s3), s1), s3]
    darts = p + n
    W = [1, 2, 0, 5, 3, 4]
    J = [3, 4, 5, 0, 1, 2]
    rel = [red(inv_word(darts[i]), darts[W[J[i]]], darts[W[W[J[i]]]]) for i in range(6)]
    assert [rel[i] for i in (0, 1, 5)] == [[], [], []]
    assert [rel[i] for i in (3, 4, 2)] == [z, red(inv_word(s1), z, s1), inv_word(z)]


if __name__ == "__main__":
    cases = (
        [[1, -1, 1]],
        [[1, 2, -1], [2, -1, 2]],
        [[1, 2, 3], [-1, 2, -3], [1, -2, 3]],
        [[1], [2, -3, 1, 3], [-2, -1, 2, 3]],
        [[1, 2, -3, 4], [1, -2, 3, -4], [1, -4], [2, 3]],
    )
    for words in cases:
        check(words)
        check([[-i for i in row[::-1]] if j % 2 == 0 else row for j, row in enumerate(words)])
    mixed()
    print("Checked the original and five-block binary nullities, both Euler values and all six mixed free words.")
