"""Verify the five-slot lift to two registrations, using right actions."""

from itertools import pairwise

from verify_alternating_transport_products import many
from verify_positive_to_three import (
    Components,
    check_helper,
    choose_intervals,
    face,
    labels,
    make_odd,
    realize,
    subdivide,
    universal,
)
from verify_residue_complements import cycles, inv, length


def lift(d, slots, transports):
    return tuple(
        d * j + k for i, j in enumerate(slots) for k in transports.get(i, range(d))
    )


def conjugate(a, b):
    return many((a, b, inv(a)))


def positive_rows(p, q, P, Q):
    d = len(p)
    old = labels(p)
    new = labels(P)
    assert len(set(new)) == len(set(old)) + 2 * d
    for i in range(d):
        assert new[2 * d + i] == 2 * d + old[i]
        assert new[4 * d + i] == new[3 * d + i] == new[2 * d + i]
        assert new[i] == i and new[d + i] == d + i
        assert Q[i] == 4 * d + i and Q[4 * d + i] == i
        assert Q[d + i] == 3 * d + i and Q[3 * d + i] == d + i
    assert tuple(x - 2 * d for x in Q[2 * d : 3 * d]) == q


def check(p, q, regs):
    (b1, s1), (b2, s2) = regs
    d = len(p)
    e = tuple(range(d))
    g1 = conjugate(s1, b1)
    g2 = conjugate(s2, b2)
    H = Components(enumerate(q))
    for i, j in enumerate(s1):
        H.link(i, j)
    for i, j in enumerate(inv(g1)):
        if s2[i] != i:
            assert H(i) == H(j)
    assert many((p, b1, b2)) == many((conjugate(q, p), g1, g2))

    P = inv(lift(d, (0, 1, 3, 4, 2), {2: inv(p)}))
    Q = lift(d, (4, 3, 2, 1, 0), {2: q})
    B0 = lift(d, (1, 2, 0, 3, 4), {3: b1, 4: b2})
    S0 = lift(d, (0, 4, 3, 2, 1), {2: s1, 1: s2})
    L = lift(
        d,
        (0, 1, 2, 3, 4),
        {
            0: many((inv(q), p, b1, b2)),
            1: many((p, inv(q), g1)),
            3: p,
            4: many((p, b1)),
        },
    )
    B = conjugate(L, B0)
    S = conjugate(L, S0)
    E = tuple(range(5 * d))
    step = (1, 2, 3, 4, 0)
    assert face(P, Q) == lift(d, step, {1: many((p, inv(q))), 2: inv(p), 4: q})
    assert many((B0, S0, inv(B0), inv(S0))) == lift(
        d, step, {0: inv(g2), 1: inv(g1), 3: b1, 4: b2}
    )
    assert face(P, Q) == many((B, S, inv(B), inv(S)))
    assert many((P, B)) == many((conjugate(Q, P), conjugate(S, B)))
    assert length(many((P, B))) == length(P) + length(B) == 5 * d - 1
    assert length(many((Q, S))) == length(Q) + length(S) == 5 * d - 1
    assert (
        sum(length(many((inv(i), j))) for i, j in pairwise((E, Q, S, E))) == 10 * d - 2
    )
    positive_rows(p, q, P, Q)
    check_helper(B, S)

    # The old names are precisely the second slot, with its own unknown ordering.
    for g, h in ((P, p), (Q, q)):
        for i in e:
            x = g[2 * d + i]
            while x // d != 2:
                x = g[x]
            assert x == 2 * d + h[i]
    powers = [max(map(len, cycles(x))) for x in (p, q, b1, s1, b2, s2, P, Q, B, S)]
    print("maxima", powers)
    assert all(k <= m for k, m in zip(powers, [4, 18, 3, 3, 2, 2, 12, 18, 3, 6]))
    print("Two factors", d, "to", 5 * d)
    return P, Q, B, S


def cases():
    yield (1, 0, 2), (0, 2, 1)
    yield (0,), (0,)
    for n in (1, 2, 3):
        yield subdivide(*make_odd(*universal(n)))


if __name__ == "__main__":
    for p, q in cases():
        check(*realize(p, q, choose_intervals(p, q), True, return_action=True))
