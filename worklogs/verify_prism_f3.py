"""Check the five mixed and pure returns on triangular prisms."""

from itertools import permutations
from random import Random

from verify_nine_k33_returns import first_words
from verify_two_hub_rotations import inv, mul, orbs
from verify_uniform_eight_cycle import transitive

WORDS = ((1,), (2,), (3,), (1, 3, -2), (1, -2, -3))
SPLIT = ((1,), (2, 3), (4,), (5,), (5, -2), (-2, -4), (1, 4, -3), (1, -3, -5))


def link():
    turns = [[2, 4, 0, 5, 1, 3], [1, 0, 3, 2, 5, 4], [5, 2, 1, 4, 3, 0]]
    signs = (1, 1, 1, -1, -1, -1)
    for bit in (1, -1):
        walk = tuple(
            3 * j + (s + signs[j] * bit) % 3
            for i in range(6)
            for s in range(3)
            for j in [turns[s][i]]
        )
        assert sorted(map(len, orbs(walk))) == [3, 3, 4, 4, 4]
    adj = [{p[i] for p in turns} for i in range(6)]
    count = 0
    for g in permutations(range(6)):
        if all({g[j] for j in adj[i]} == adj[g[i]] for i in range(6)):
            count += 1
            if any(g[i] == i and all(g[j] == j for j in adj[i]) for i in range(6)):
                assert list(g) == list(range(6))
    assert count == 12


def read(perms, words, arrows):
    back = list(map(inv, perms))

    def step(i, word):
        out = []
        for letter in word:
            r = abs(letter) - 1
            if letter > 0:
                out.extend(arrows[r][i])
                i = perms[r][i]
            else:
                i = back[r][i]
                out.extend(-x for x in reversed(arrows[r][i]))
        return i, out

    return [
        sorted(first_words(range(len(perms[0])), lambda i, w=w: step(i, w)))
        for w in words
    ]


def mixed(a, e, t):
    n = len(a)
    x = list(range(1, n + 1))
    z = list(range(n + 1, 2 * n + 1))
    rows = read(
        (a, e, t),
        WORDS,
        [
            [[x[i], -x[a[i]]] for i in range(n)],
            [[z[i], -z[e[i]]] for i in range(n)],
            [[]] * n,
        ],
    )
    assert all(w == () for pure in rows[:3] for w in pure)
    u, v = inv(e), inv(t)
    p = sorted(
        first_words(
            range(n),
            lambda i: (u[t[a[i]]], [x[i], -x[a[i]], z[t[a[i]]], -z[u[t[a[i]]]]]),
        )
    )
    q = sorted(
        first_words(
            range(n), lambda i: (v[u[a[i]]], [x[i], -x[a[i]], z[a[i]], -z[u[a[i]]]])
        )
    )
    assert rows[3:] == [p, q]
    return p, q


def checker(perms):
    A, L, C, P, Q = perms
    d = len(A)
    high = lambda w: tuple(d + i for i in w)
    a = high(range(d)) + A
    e = high(L) + C
    t = P + high(Q)
    assert transitive(a, e, t) == transitive(*perms)
    mixed(a, e, t)
    labels = [[[d * r + i + 1] for i in range(d)] for r in range(5)]
    first = read(perms, SPLIT, labels)
    aa, ll, cc, pp, qq = labels
    second = read((a, e, t), WORDS, [[[]] * d + aa, ll + cc, pp + qq])
    assert second[:2] == first[:2]
    assert second[2] == sorted(first[2] + first[3])
    assert second[3] == sorted(first[4] + first[6])
    assert second[4] == sorted(first[5] + first[7])


def subdivision(p, y):
    n = len(p)
    d = n // 2
    e = tuple(inv(y)[i] if i < d else y[i] for i in range(n))
    t = tuple(y[y[i]] if i < d else i for i in range(n))
    assert e == inv(e) and all(e[i] != i for i in range(n))
    assert mul(e, t) == y
    assert transitive(p, y) == transitive(p, e, t)
    expected = mixed(p, e, t)
    edge = [[i + 1] if i < d else [n + y[i] + 1, -n - i - 1, i + 1] for i in range(n)]
    for w, answer in zip((y, inv(y)), expected):
        actual = sorted(
            first_words(
                range(n),
                lambda i, w=w: (w[p[i]], edge[i] + [-x for x in reversed(edge[p[i]])]),
            )
        )
        assert actual == answer


def main():
    rng = Random(61224)
    link()
    count = 0
    for d in range(1, 14):
        for _ in range(25):

            def pick(d=d):
                return tuple(rng.sample(range(d), d))

            def alt(d=d):
                return tuple(d + i for i in pick()) + pick()

            checker(tuple(pick() for _ in range(5)))
            subdivision(alt(), alt())
            count += 1
    print("Verified prism rotations, arbitrary splits and subdivisions:", count)


if __name__ == "__main__":
    main()
