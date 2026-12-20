"""Free words, prefix changes and the matching in the six-return mother."""

from itertools import pairwise
from random import Random

from verify_one_relator_chains import reduce_word
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm


def prod(words):
    return reduce_word([x for w in words for x in w])


def verify(v):
    d = len(v) - 1
    assert sorted(v) == list(range(d + 1)) and v[0] == 0 and v[-1] == d
    sig = [v.index(y - 1) for y in v[1:]]
    delta = [None] * d
    for j, k in pairwise(v):
        delta[j] = k - 1
    back = inv(delta)
    # Use an independent triangular basis so some products shorten.
    t = [[i + 1, -i] if i else [1] for i in range(d)]
    s = [prod(t[:j]) for j in range(d + 1)]
    r = [prod(t[i] for i in range(d) if sig[i] < j) for j in range(d + 1)]
    y = [prod([s[i], inverse(t[i]), inverse(s[i])]) for i in range(d)]
    a, b, c = ([None] * d for _ in range(3))
    for j in range(d):
        u = v[j]
        k = v[j + 1] - 1
        l = prod(t[i] for i in range(j) if sig[i] < sig[j])
        c[k] = prod([l, t[j], inverse(l)])
        b[k] = prod([l, inverse(s[j])])
        a[u] = prod([s[j], inverse(r[j + 1])])
        assert a[u] == prod(
            [prod(y[j:]), inverse(prod(y[i] for i in range(d) if sig[i] > j))]
        )
        assert b[k] == prod(y[i] for i in range(j) if sig[i] > sig[j])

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


if __name__ == "__main__":
    rng = Random(92154)
    for d in range(1, 29):
        for _ in range(10):
            verify([0] + rng.sample(range(1, d), d - 1) + [d])
    print("280 path identities, basis changes and matching recoveries passed.")
