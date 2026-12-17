"""Check the raw corner returns, the central presentation, and the two-rim count."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import comb
from random import Random

from verify_prism_registrations_from_trivalent_maps import signature
from verify_reversing_cycle_registrations import compose, cycles, group_from_words, inverse, signed_words
from verify_twelve_site_corner_prisms import prism_edges, registration


def rim_chart(tau, rho):
    m = len(rho)
    back = inverse(rho)
    prev = inverse(tau)
    perimeter = (
        tuple(2*m + back[j] for j in range(m))
        + tuple(m + rho[j] for j in range(m))
        + tuple(3*m + prev[j] for j in range(m))
        + tuple(range(m))
    )
    sigma = (
        tuple(2*m + j for j in range(m))
        + tuple(range(m))
        + tuple(m + j for j in range(m))
        + tuple(3*m + tau[j] for j in range(m))
    )
    q, p, labels = registration(sigma)
    return perimeter, prism_edges(perimeter), q, p, labels


def check(tau, rho):
    m = len(rho)
    assert all(tau[tau[tau[j]]] == j for j in range(m))
    r, ordinary, _, p, lab = rim_chart(tau, rho)
    delta = compose(rho, tau)
    assert len(list(cycles(r))) == len(list(cycles(rho))) + len(list(cycles(delta)))
    raw = signed_words(ordinary, p, lab)
    back, prev = inverse(rho), inverse(tau)
    expected = []
    for j in range(m):
        a, b, c, d = (role*m + j + 1 for role in range(4))
        expected += [
            (a, c, -(2*m + back[j] + 1)),
            (b, a, -(m + rho[j] + 1)),
            (c, b, -(3*m + prev[j] + 1)),
            (d, 3*m + tau[j] + 1, -a),
        ]
    assert Counter(map(signature, raw)) == Counter({
        w: 2*c for w, c in Counter(map(signature, expected)).items()
    })
    if len(list(cycles(rho))) != 1:
        return
    pins = [(j+1,) for j in range(m)]
    pinned = group_from_words(4*m, [*raw, *pins])
    assert pinned.countGenerators() == 2 and pinned.countRelations() == 1
    assert pinned.abelianisation().rank() == 1
    assert pinned.abelianisation().invariantFactor(0) == 2
    if any(tau[j] == j for j in range(m)):
        return
    # For one black vertex, one p-edge per site, q triangular cells and
    # c(delta) other cells. Each vertex root supplies one free factor.
    signed = group_from_words(4*m, raw).abelianisation()
    q = m//3
    assert signed.rank() == m - q + 1
    assert signed.countInvariantFactors() == 1
    assert signed.invariantFactor(0) == m-q


def one_rim_probability(q):
    # Expand ((1−t)^3 + t^3)^q in its nonnegative beta-integral form.
    return sum(
        Fraction(comb(q, j), (3*q + 1)*comb(3*q, 3*j))
        for j in range(q+1)
    )


def exhaustive_count(tau):
    m = len(tau)
    good = total = 0
    for row in permutations(range(1, m)):
        span = (0, *row)
        rho = [0]*m
        for j, k in zip(span, span[1:] + span[:1]):
            rho[j] = k
        total += 1
        good += len(list(cycles(compose(rho, tau)))) == 1
    q = sum(tau[j] != j for j in range(m))//3
    assert Fraction(good, total) == one_rim_probability(q)


if __name__ == '__main__':
    rng = Random(21107)
    checked = 0
    for m in range(3, 15):
        for trial in range(8):
            slots = list(range(m))
            rng.shuffle(slots)
            tau = list(range(m))
            full_triples = m//3 if trial % 2 == 0 else rng.randrange(m//3 + 1)
            for i in range(0, 3*full_triples, 3):
                a, b, c = slots[i:i+3]
                tau[a], tau[b], tau[c] = b, c, a
            rho = list(range(1, m)) + [0]
            if trial == 7:
                rng.shuffle(rho)
            check(tau, rho)
            checked += 1
    for tau in ((1, 2, 0), (1, 2, 0, 3, 4), (1, 2, 0, 4, 5, 3),
                (1, 2, 0, 4, 5, 3, 6, 7)):
        exhaustive_count(tau)
    print(f"Checked {checked} raw charts and four exact full-rim proportions.")
