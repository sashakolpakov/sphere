"""Check the wheel cycle sums, full-rim simplicity, and the two labelled equations."""

from itertools import permutations
from random import Random

from verify_positive_tree_branch_extension import (
    cycles,
    cyclic_word,
    inverse,
    invert_word,
    product,
)


def labels(p):
    return {i: j for j, cycle in enumerate(cycles(p)) for i in cycle}


def simple_incidence(p, q):
    a, b = labels(p), labels(q)
    return len({(a[i], b[i]) for i in a}) == len(a)


def check(sigma, tau):
    k = len(sigma)
    c = tuple(range(1, k)) + (0,)
    s_inv, t_inv = inverse(sigma), inverse(tau)
    u = product(s_inv, product(tau, sigma))
    h = product(inverse(c), tau)
    v = product(inverse(h), product(sigma, h))

    # Banks X,Y,U,V.
    a = (
        tuple(c)
        + tuple(2 * k + i for i in range(k))
        + tuple(3 * k + i for i in range(k))
        + tuple(k + i for i in range(k))
    )
    b = (
        tuple(3 * k + i for i in c)
        + tuple(k + i for i in c)
        + tuple(range(k))
        + tuple(2 * k + i for i in inverse(c))
    )
    match = (
        tuple(2 * k + i for i in sigma)
        + tuple(3 * k + i for i in tau)
        + tuple(s_inv)
        + tuple(k + i for i in t_inv)
    )
    ac, bc = product(a, match), product(b, match)
    assert len(cycles(ac)) == len(cycles(u)) + len(cycles(product(c, inverse(u))))
    assert len(cycles(bc)) == len(cycles(v)) + len(cycles(product(c, inverse(v))))
    assert simple_incidence(a, b)
    t = product(a, inverse(b))
    assert all(len(p) == 2 for p in cycles(t))
    if u == v == c:
        assert simple_incidence(ac, bc)

    # Before using any relations substitute a_i=b_(sigma inverse(i)) b_i^-1.
    def word(i):
        return (s_inv[i] + 1, -i - 1)

    bare = [()] * (4 * k)
    for i in range(k):
        bare[i] = (i + 1,)
        bare[k + i] = word(i)
        bare[2 * k + i] = word(i) + (i + 1,)
        bare[3 * k + i] = word(i) + ((i - 1) % k + 1,)
    for i in range(2 * k):
        actual = cyclic_word(bare[i] + invert_word(bare[match[i]]))
        if i < k:
            assert not actual
        else:
            j = tau[i - k]
            emitted = (
                j + 1,
                -s_inv[j] - 1,
                s_inv[t_inv[j]] + 1,
                -t_inv[j] - 1,
                -((j - 1) % k) - 1,
            )
            assert actual == cyclic_word(emitted)
    return u == v == c


if __name__ == "__main__":
    rng = Random(4137)
    for k in range(3, 16):
        c = tuple(range(1, k)) + (0,)
        assert check(c, c)
        for _ in range(30):
            check(tuple(rng.sample(range(k), k)), tuple(rng.sample(range(k), k)))
    for s in permutations(range(5)):
        for t in permutations(range(5)):
            check(s, t)
    print(
        "Verified the two exact wheel prefixes, ordered group substitutions, and full-rim dual simplicity."
    )
