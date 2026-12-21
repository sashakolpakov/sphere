"""Cyclic images in the five-return subgroup, with and without layers."""

from itertools import permutations, product
from math import gcd
from random import Random

from verify_all_commuting_registers import invariants
from verify_five_return_defects import data
from verify_palindromic_returns import arm_words, presentation
from verify_residue_complements import clock, cycles, inv, prefix
from verify_seven_site_lifts import prod


def evaluate(rows, labels, n):
    for row in rows:
        assert sum((1 if i > 0 else -1) * labels[abs(i) - 1] for i in row) % n == 0


def check(a, p):
    n = len(a)
    u = clock(n)
    b, c = prod(p, inv(u)), prod(inv(a), u)
    _, j, r, _, _, _ = data(a, b, c)
    delta = [i - t for i, t in enumerate(inv(a))]
    labels = [i + 1 - t for i, t in enumerate(p)]
    g = gcd(n, *(sum(delta[i] - delta[p[i]] for i in cyc) for cyc in cycles(j)))
    d = gcd(g, *labels)
    assert all((p[i] - i - 1) % d == 0 for i in range(n))
    rows = [[i + 1 for i in cyc] for cyc in cycles(b)]
    for t, v in ((j, a), (r, u)):
        rows.extend(
            [[k for i in cyc for k in (i + 1, -1 - inv(v)[t[i]])] for cyc in cycles(t)]
        )
    evaluate(rows, labels, g)
    rank, torsion = invariants(n, rows)
    if not rank:
        assert (torsion[-1] if torsion else 1) % (g // d) == 0
    return g, d


def arms(ps):
    m = len(ps[0])
    h = len(ps) - 1
    n = 2 * h * m
    # Clock position i is role j on arm b at the root or b+1 otherwise.
    a = tuple(
        (
            i
            + (
                2 * h
                if i % (2 * h) == 0
                else 0
                if i % (2 * h) == h
                else 2 * (h - i % (2 * h))
            )
        )
        % n
        for i in range(n)
    )

    # In clock order role j and 2h-j refer to the two ends at level j.
    def actual(i):
        b, j = divmod(i, 2 * h)
        k = min(j, 2 * h - j)
        t = ps[k][(b + int(j > 0)) % m]
        return ((t - int(j > 0)) % m) * 2 * h + j

    p = tuple(map(actual, range(n)))
    assert prefix(a, clock(n))
    labels = [1 + 2 * h * (i - t) for pi in ps for i, t in enumerate(pi)]
    evaluate(presentation(arm_words(h)[0], [clock(m), *ps]), labels, n)
    assert check(a, p) == (n, gcd(n, *labels))


def main():
    for n in range(1, 5):
        for a, p in product(
            (q for q in permutations(range(n)) if prefix(q, clock(n))),
            permutations(range(n)),
        ):
            check(a, p)
    rng = Random(32)
    for h in range(1, 6):
        for m in range(1, 7):
            arms([tuple(rng.sample(range(m), m)) for _ in range(h + 1)])
            if gcd(m, 2 * h) == 1:
                t = pow(2 * h, -1, m)
                arms([tuple((i + t) % m for i in range(m))] * (h + 1))
    print(
        "Cyclic quotient checked on general prefixes, arbitrary layers and translations."
    )


if __name__ == "__main__":
    main()
