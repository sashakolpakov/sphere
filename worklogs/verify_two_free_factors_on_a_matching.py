"""Check the two projections and the ordered six-return coordinates."""

from itertools import chain
from random import Random

from verify_two_block_free_identity import inserted, inverse
from verify_two_block_orders import reduce


def mult(words):
    return reduce(chain.from_iterable(words))


def backward(pi, words):
    g = len(pi)
    assert mult(words[i] for i in pi) == mult(
        [i, *words[i], -i] for i in range(1, g + 1)
    )
    b = list(range(g + 1, 2 * g + 1))
    order = inverse(b + pi) + [k for i, j in enumerate(b, 1) for k in (i, j)]
    lam = [order.index(-x) for x in order]
    assert [1 + (lam[g - i - 1] - 2 * g) // 2 for i in range(g)] == pi
    proj = {i: ([], words[i]) for i in pi}
    for i, j in enumerate(b, 1):
        proj[j] = ([j], [-i, i + 1] if i < g else [-i])
    for i in range(g):
        first = order.index(pi[i])
        j = pi[i - 1]
        steps = (
            ([-2 * g] if i == 0 else [])
            + [-j, g + j]
            + ([-g - j + 1] if j > 1 else [])
            + [j]
        )
        for expected in steps:
            first = (lam[first] + 1) % (4 * g)
            assert order[first] == expected

    def get(k):
        return proj[k] if k > 0 else tuple(inverse(x) for x in proj[-k])

    return lam, [get(k) for k in order]


def forward(lam, pairs):
    n = len(lam)
    g = n // 4
    cost = sum(len(a) + len(b) for a, b in pairs) // 2
    v, w = map(list, zip(*pairs, strict=True))
    if sum(map(len, v)) > cost:
        v, w = w, v
    assert not mult(v) and not mult(w)
    y = {n - 1: []}
    letter = 2 * g

    for i in reversed(range(n)):
        if lam[i] in y:
            assert y[lam[i]] == mult([w[i], y[i], inverse(v[i])])
            continue
        if i != n - 1:
            letter += 1
            y[i] = [letter]
        y[lam[i]] = mult([w[i], y[i], inverse(v[i])])
    assert letter == 4 * g - 1
    p = [0]
    while (j := (lam[p[-1]] + 1) % n) != 0:
        p.append(j)
    assert len(p) == n
    x = [[]]
    for row in v:
        x.append(mult([x[-1], row]))
    assert x.pop() == []
    words = [mult([inverse(y[(i - 1) % n]), y[lam[i]]]) for i in range(n)]
    assert not mult(words[i] for i in p)
    assert mult(words[i] for i in p[1:]) == mult(
        x[i] + words[i] + inverse(x[i]) for i in range(1, n)
    )
    z = inverse(mult(v[1:] + [words[i] for i in p[1:]]))
    assert z == mult([words[0], v[0]])
    d = len(z) + sum(map(len, v[1:] + words[1:]))
    assert 8 * (n - 1) + 2 + d <= 40 * g - 10 + 3 * cost
    current = []
    for i in p[:0:-1]:
        current = mult([current, inverse(words[i])])
        assert current == y[i - 1]


def main():
    rng = Random(8192303)
    for g in range(1, 12):
        for _ in range(12):
            pi = rng.sample(range(1, g + 1), g)
            sol = inserted(pi, rng.choices([1, -1], k=g))
            forward(*backward(pi, sol))
    forward(*backward([1, 2], {1: [1, 2], 2: [-2, 1, 2, 2, 2]}))
    print("Checked paired readings, full orders, inverse gradients, and degree bound.")


if __name__ == "__main__":
    main()
