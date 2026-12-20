"""Free words, prefix changes and the matching in the six-return mother."""

from itertools import pairwise
from random import Random

from verify_one_relator_chains import reduce_word
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm


def prod(words):
    return reduce_word([x for w in words for x in w])


def power(w, k):
    return (w if k >= 0 else inverse(w)) * abs(k)


def verify(v, order, powers):
    d = len(v) - 1
    assert sorted(v) == list(range(d + 1)) and v[0] == 0 and v[-1] == d
    sig = [v.index(y - 1) for y in v[1:]]
    delta = [None] * d
    for j, k in pairwise(v):
        delta[j] = k - 1
    back = inv(delta)
    # Use an independent triangular basis so some products shorten.
    t = [[i + 1, -i] if i else [1] for i in range(d)]
    s = [prod(t[i] for i in order if i < j) for j in range(d + 1)]
    r = [prod(t[i] for i in order if sig[i] < j) for j in range(d + 1)]
    before = [order[: order.index(i)] for i in range(d)]
    prefix = [prod(t[i] for i in before[j]) for j in range(d)]
    y = [prod([prefix[i], inverse(t[i]), inverse(prefix[i])]) for i in range(d)]
    a, b, c = ([None] * d for _ in range(3))
    for j in range(d):
        u = v[j]
        k = v[j + 1] - 1
        l = prod(t[i] for i in before[j] if sig[i] < sig[j])
        g = prod(t[i] for i in before[j] if i < j)
        c[k] = prod([l, t[j], inverse(l)])
        b[k] = prod([l, power(t[j], powers[j]), inverse(g)])
        a[u] = prod([s[j], inverse(r[j + 1])])
        assert a[u] == prod(
            [
                prod(y[i] for i in order if i >= j),
                inverse(prod(y[i] for i in order if sig[i] > j)),
            ]
        )
        assert b[k] == prod(
            [
                prod(y[i] for i in before[j] if sig[i] > sig[j]),
                power(y[j], -powers[j]),
                inverse(prod(y[i] for i in before[j] if i > j)),
            ]
        )

    left, right = [], []
    for i in range(d):
        difference = prod([inverse(left), right])
        assert c[i] == prod([inverse(a[i]), difference])
        left = prod([left, a[i], b[i]])
        right = prod([right, b[i], a[back[i]]])
    assert left == right
    assert prod(c[u] for u in v[-2::-1]) == s[d]
    # Build the oriented matching from the formal lists.
    forward = [x for j in range(d) for x in (j, j + d)]
    second = [x for j in range(d) for x in (j + d, back[j])]
    roots = forward + second[::-1]
    e = perm(4 * d, *((i, roots.index(x, 2 * d)) for i, x in enumerate(forward)))
    assert cycles(mul(perm(4 * d, tuple(range(4 * d))), e)) == 1
    q = [0]
    for _ in range(d):
        q.append((-e[2 * q[-1]] // 2) % (2 * d))
    assert q == list(v)
    assert [q.index(x - 1) for x in q[1:]] == sig


def main():
    rng = Random(92154)
    for d in range(1, 29):
        for _ in range(10):
            path = [0] + rng.sample(range(1, d), d - 1) + [d]
            verify(path, list(range(d)), [0] * d)
            verify(
                path, rng.sample(range(d), d), [rng.randint(-3, 3) for i in range(d)]
            )
    for d in range(1, 13):
        for _ in range(8):
            last_crossings(
                [0] + rng.sample(range(1, d), d - 1) + [d], rng.sample(range(d), d)
            )
    print("560 path identities, 96 last-crossing tests and matching recoveries passed.")


def last_crossings(v, order):
    d = len(v) - 1
    sig = [v.index(y - 1) for y in v[1:]]
    p, q = ([[] for _ in range(d + 1)] for _ in range(2))
    words = [None] * d
    P, Q = ([[] for _ in range(d + 1)] for _ in range(2))
    for i in order:
        a, b, z = i + 1, sig[i], [i + 1]
        if a > b:
            y = prod([inverse(P[a]), z, Q[b]])
            assert prod([Q[b], inverse(y), inverse(P[a])]) == inverse(z)
            for k in range(b, a):
                words[k] = prod([prod(p[k + 1 : a]), z, prod(q[b + 1 : k + 1])])
        else:
            y = prod([inverse(Q[b]), z, P[a]])
            assert prod([Q[b], y, inverse(P[a])]) == z
            for k in range(a, b):
                words[k] = prod(
                    [
                        inverse(prod(p[a + 1 : k + 1])),
                        inverse(z),
                        inverse(prod(q[k + 1 : b])),
                    ]
                )
        p[a] = prod([P[a], y, inverse(P[a])])
        q[b] = prod([Q[b], y, inverse(Q[b])])
        for k in range(d):
            if a > k:
                P[k] = prod([P[k], y])
            if b > k:
                Q[k] = prod([Q[k], y])
            assert P[k] == prod(p[k + 1 :]) and Q[k] == prod(q[k + 1 :])
            assert (words[k] or []) == prod([P[k], inverse(Q[k])])
    assert all(words)


if __name__ == "__main__":
    main()
