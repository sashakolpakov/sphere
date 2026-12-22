"""Two-layer direct check of all symbolic words, opposite orders and cost."""

from itertools import permutations
from random import Random

from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import cycles, inv, mul


def neg(w):
    return [-a for a in w[::-1]]


def red(w):
    t = []
    for i in w:
        if t and t[-1] == -i:
            t.pop()
        else:
            t.append(i)
    return t


def cyclic(w):
    w = red(w)
    while w and w[0] == -w[-1]:
        w = w[1:-1]
    return min((w[j:] + w[:j] for j in range(len(w))), default=[])


def verify(p, u):
    n = len(p)
    i = tuple(range(n))
    h = mul(p, p)
    k = mul(p, u)
    s = tuple(range(n, 2 * n)) + i
    w = tuple(x + n for x in p) + p
    a = i + tuple(x + n for x in k)
    v = mul(inv(a), mul(w, a))
    assert mul(s, w) == mul(w, s)
    assert len(parts(s, v)) == len(parts(h, u))
    assert (
        cycles(s) + cycles(v) + cycles(mul(s, v)) - 2 * n
        == cycles(h) + cycles(u) + cycles(mul(h, u)) - n
    )
    assert mul(s, v) == inv(u) + tuple(x + n for x in mul(h, u))
    e = [[] for x in i] + [[x + 1] for x in i]
    D = [red(e[x] + neg(e[w[x]]) + e[w[s[x]]] + neg(e[s[x]])) for x in range(2 * n)]
    for x in i:
        assert D[x + n] == [1 + x, 1 + p[x]]
        assert D[x] == neg(D[x + n])
        assert red(neg(e[x]) + D[x] + e[x] + neg(D[inv(a)[x]])) == []
        y = k[x] + n
        test = neg(e[y]) + D[y] + e[y] + neg(D[inv(a)[y]])
        ref = [1 + x, 1 + p[x], -1 - k[x], -1 - p[k[x]]]
        assert cyclic(test) == cyclic(neg(ref))
    for cyc in parts(k):
        x = cyc[0] + n
        path = []
        for _ in cyc:
            path.extend(e[x])
            x = inv(a)[x]
        assert path == [1 + cyc[0]] + [1 + y for y in cyc[:0:-1]]


def main():
    count = 0
    for n in range(1, 5):
        for p in permutations(range(n)):
            for u in permutations(range(n)):
                verify(p, u)
                count += 1
    rng = Random(7)
    for n in range(5, 40):
        for _ in range(10):
            verify(tuple(rng.sample(range(n), n)), tuple(rng.sample(range(n), n)))
            count += 1
    print(count, "signed group and rotation checks passed.")


if __name__ == "__main__":
    main()
