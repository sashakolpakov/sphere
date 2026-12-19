"""Check the exact long-return words on both parities and the rotating-packet stock."""

from random import Random

from verify_positive_tree_branch_extension import cycles, inverse
from verify_seven_block_lifts import assemble, check_lift, mul


def check(a, b, s, *, seven=False):
    m = len(s)
    names = tuple(range(m))
    c = mul(inverse(s), b)
    g = mul(s, inverse(a))
    h = assemble((0, 1), (a, b))
    matching = assemble((1, 0), (names, names))
    long_return = mul(h, matching)
    ell = assemble((1, 0), (g, inverse(g)))
    unknown = mul(inverse(h), ell)
    jay = mul(inverse(unknown), ell, unknown)
    valid = mul(s, a, inverse(s)) == mul(c, c, a, c)
    assert valid == (
        mul(unknown, long_return, jay) == mul(matching, unknown, long_return)
    )
    if not valid:
        return
    if seven:
        assert len(cycles(long_return)) == 1
        check_lift(matching, h, long_return, long_return, unknown)
    ci = inverse(c)
    u = mul(ci, a, c)
    q = mul(b, u, inverse(b), inverse(u))
    assert mul(c, c, c) == q
    for j in names:
        i = c[j]
        assert tuple(
            ci[t] for t in (a[i], a[s[i]], a[ci[s[i]]], ci[ci[s[i]]])
        ) == tuple(
            t[j] for t in (u, mul(u, ci, b), mul(u, ci, ci, b), mul(inverse(q), b))
        )
    letters = tuple(i + 1 for i in names) + tuple(-1 - i for i in inverse(g))
    f = inverse(unknown)
    for i in names:
        rhs = tuple(
            mult * letters[j]
            for mult, j in (
                (-1, f[i]),
                (1, long_return[f[i]]),
                (-1, long_return[f[ell[i]]]),
                (1, f[ell[i]]),
            )
        )
        assert rhs == tuple(1 + j for j in (a[i], a[s[i]], a[ci[s[i]]], ci[ci[s[i]]]))


def packet_example(pi):
    d = len(pi)
    names = range(4 * d)
    b = tuple(i ^ 1 for i in names)
    a = [*names]
    hubs = [4 * j + bit for bit in (0, 2) for j in range(d)]
    for u, v in zip(hubs, hubs[1:] + hubs[:1]):
        a[u] = v
    s = tuple(4 * pi[i // 4] + (0, 3, 1, 2)[i % 4] for i in names)
    check(tuple(a), b, s, seven=True)
    for cycle in cycles(pi):
        if len(cycle) == 1:
            continue
        vals = dict(zip(cycle, (2, 1, -3)))
        x = [0] * len(a)
        for i in names:
            x[a[i]] = vals.get(i // 4, 0)
        ci = inverse(mul(inverse(s), b))
        assert all(
            x[i] == x[a[i]] + x[a[s[i]]] + x[a[ci[s[i]]]] + x[ci[ci[s[i]]]]
            for i in names
        )


if __name__ == "__main__":
    rng = Random(23)
    for m in range(3, 11):
        for _ in range(80):
            s = list(range(m))
            for i, j, k in zip(*[iter(rng.sample(s, m))] * 3):
                s[i], s[j], s[k] = j, k, i
            check(tuple(rng.sample(s, m)), tuple(rng.sample(s, m)), tuple(s))
    # The unknown rotation here has order ten and the numerical commutator is full.
    check(
        (6, 3, 2, 4, 1, 5, 0),
        (0, 1, 3, 2, 5, 6, 4),
        (5, 6, 4, 0, 3, 2, 1),
        seven=True,
    )
    for pi in ((0,), (1, 2, 0), (1, 2, 0, 3, 5, 6, 4)):
        packet_example(pi)
    print(
        "Verified numerical equivalence, exact words, packet characters and seven-block lifts."
    )
