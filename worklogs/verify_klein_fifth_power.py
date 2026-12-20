"""Check the thirteen-square fifth power and both directions of its word test."""

from itertools import pairwise
from random import Random

from verify_imprimitive_klein_registrations import lift
from verify_uniform_eight_cycle import (
    cycles,
    inv,
    inverse,
    mul,
    perm,
    transitive,
)

TURN = (
    (2, 50, 47, 46, 44, 34, 32),
    (0, 38, 35),
    (6, 3, 33, 36),
    (1, 4, 42, 39),
    (10, 7, 37, 40),
    (5, 8, 43),
    (9, 12, 41),
    (14, 11, 13, 16),
    (18, 15, 17, 20),
    (22, 19, 21, 24),
    (26, 23, 25, 28),
    (30, 27, 49),
    (31, 51),
    (29, 45, 48),
)
A = tuple(i ^ 1 for i in range(52))
Z = tuple(i ^ 2 for i in range(52))
H = perm(52, *TURN)
V = {i: t for t, turn in enumerate(TURN) for i in turn}
W = [-1, -2] * 3 + [1] * 5 + [3, -1, 3]
LISTS = ((0, 2, 4, 6, 7, 8, 9, 10, 12), (14, 1, 3, 5), (15, 13, 11))


def reduce_word(path):
    # These are open paths. Only cancel adjacent letters.
    out = []
    for x in path:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def read(path, sub):
    steps = {**sub, **{-a: inv(p) for a, p in sub.items()}}
    images = []
    labels = []
    for i in range(len(sub[1])):
        word = []
        t = i
        for x in path:
            u = steps[x][t]
            if abs(x) == 1:
                word.append(t + 1 if x == 1 else -1 - u)
            t = u
        images.append(t)
        labels.append(reduce_word(word))
    return tuple(images), labels


def base():
    assert cycles(H) == cycles(mul(H, A)) == cycles(mul(H, Z)) == 14
    assert transitive(H, A) and transitive(H, Z)
    assert transitive(H, perm(52, *((i, i + 2) for i in range(1, 52, 4))))
    j = mul(H, Z)
    assert j[32] == 32 and j[44] == 44 and j[46] == 34
    # Free words on the three formal values. Solve on the tree backwards.
    g = [[] for _ in TURN]
    for i in range(13, 0, -1):
        g[i] = reduce_word(g[(i + 1) % 14] + [W[i]])
    rows = []
    slot = 0
    for value, order in enumerate(LISTS, 1):
        for first, second in pairwise(order):
            row = []
            for pos in (first, second):
                u, v = V[slot], V[Z[slot]]
                if pos >= 14:
                    assert (u, v) == (0, 0) and (pos, slot) in ((14, 32), (15, 44))
                    z = [value]
                else:
                    assert abs(W[pos]) == value
                    edge = (pos, (pos + 1) % 14)
                    assert (u, v) == (edge if W[pos] > 0 else edge[::-1])
                    z = []
                row.append(reduce_word(inverse(g[v]) + z + g[u]))
                slot += 1
            slot += 2
            assert row[1] == [value]
            rows.append(reduce_word(row[0] + inverse(row[1])))
    assert slot == 52
    assert rows[0] == W[::-1] and not any(rows[1:])


def check(x, f, t, specialized=False):
    n = len(x)
    s = mul(t, f)
    one = perm(n)
    assert cycles(s) == 1 and cycles(t) + cycles(f) == n + 1
    sub = {1: x, 2: f, 3: t}
    left, a = read([1] * 5 + [3, -1, 3], sub)
    assert (left, a) == read([1] * 6 + [-1, 3] * 2, sub)
    right, b = read([2, 1] * 3, sub)
    full, labels = read(W, sub)
    assert full == mul(left, inv(right))
    for i in range(n):
        assert labels[right[i]] == reduce_word(inverse(b[i]) + a[i])
    if specialized:
        assert read([1] * 6, sub)[0] == one
        assert left == right == mul(*([s] * (n // 2)))
        assert any(labels)
    g = [one]
    for letter in W:
        g.append(mul(g[-1], inv(sub[letter]) if letter > 0 else sub[-letter]))
    assert g.pop() == inv(full)
    z = [one] * 52
    z[32], z[34], z[44], z[46] = f, inv(f), t, inv(t)
    h = [one] * 52
    h[32] = s
    hh, zz, aa = lift(H, h), lift(Z, z), lift(A, [one] * 52)
    assert cycles(hh) == cycles(mul(hh, aa)) == cycles(mul(hh, zz)) == 13 * n + 1
    assert transitive(hh, aa) and transitive(hh, zz)
    shift = lift(perm(52), [g[V[i]] for i in range(52)])
    r = mul(inv(shift), zz, shift)
    assert mul(hh, shift) == mul(shift, hh)
    assert (mul(aa, r) == mul(r, aa)) == (left == right)
    assert mul(inv(g[V[2]]), z[0], g[V[0]]) == x
    return left == right


def main():
    base()
    rng = Random(193)
    for n in (1, 2, 3, 4, 7, 12, 19, 29):
        one = perm(n)
        s = perm(n, list(range(n)))
        assert check(inv(mul(s, s)), one, s, n in (4, 12))
        assert check(mul(s, s, s), s, one)
        for _ in range(4):
            f = perm(n, sorted(rng.sample(range(n), rng.randrange(1, n + 1))))
            check(tuple(rng.sample(range(n), n)), f, mul(s, inv(f)))
    print(
        "Thirteen-square base, formal word, labelled arrows and lifted pairs verified."
    )


if __name__ == "__main__":
    main()
