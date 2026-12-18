"""Compare the page-tree test with first returns on the original three layers."""

from itertools import permutations, product
from random import Random

from verify_schreier_fibre_forests import ct, cycles, inv


def first_return_rows(p, q):
    n = len(p)
    back = [inv(p), inv(q)]
    rows = []
    for word in ((1,), (2,), (1, 2, -1, -2)):
        steps, boundary = [], []
        for i in range(n):
            j = i
            charge = 0
            for a in word:
                bank = abs(a) - 1
                if a > 0:
                    origin = j
                    j = (p, q)[bank][j]
                else:
                    j = back[bank][j]
                    origin = j
                charge ^= 1 << (n * bank + origin)
            steps.append(j)
            boundary.append(charge)
        for c in cycles(steps):
            row = 0
            for j in c:
                row ^= boundary[j]
            rows.append(row)
    pivots = {}
    for row in rows:
        while row and row.bit_length() in pivots:
            row ^= pivots[row.bit_length()]
        if row:
            pivots[row.bit_length()] = row
    return n + 1 - len(pivots)


def page_test(sigma, kappa, colours):
    ell = len(sigma)
    sig_cycles = list(cycles(sigma))
    n_components = n_incidence = 0
    excess = 0
    for colour in range(3):
        active = [i for i in range(ell) if colours[i] == colour]
        active_set = set(active)
        if not active:
            continue
        reindex = {v: i for i, v in enumerate(active)}
        s = [-1] * len(active)
        for c in sig_cycles:
            retained = [reindex[i] for i in c if i in active_set]
            if retained:
                n_incidence += 1
            for i, j in zip(retained, retained[1:] + retained[:1]):
                s[i] = j
        k = [reindex[kappa[i]] for i in active]
        components = ct(s, k)
        n_components += components
        face = [k[i] for i in s]
        excess += len(active) - ct(s) - ct(k) - ct(face) + 2 * components
    graph_rank = n_incidence + 1 - n_components - len(sig_cycles)
    assert graph_rank >= 0 and excess >= 0
    return not (graph_rank or excess)


def check(sigma, kappa, colouring):
    ell = len(sigma)
    if ct(sigma, kappa) != 1:
        return 0
    colours = [-1] * ell
    for c, j in zip(cycles(kappa), colouring):
        for i in c:
            colours[i] = j
    p = [(j - 1) % 3 * ell + i for j in range(3) for i in range(ell)]
    q = [
        j * ell + (kappa[h] if colours[h] == j else h)
        for j in range(3)
        for h in sigma
    ]
    assert ct(p, q) == 1
    expected = page_test(sigma, kappa, colours)
    assert (first_return_rows(p, q) == 0) == expected
    return 1


def main():
    count = 0
    for ell in (1, 2, 3):
        choices = list(permutations(range(ell)))
        for sigma, kappa in product(choices, repeat=2):
            for colours in product(range(3), repeat=ct(kappa)):
                count += check(sigma, kappa, colours)
    rng = Random(423611)
    for ell in (4, 5, 7, 12, 21):
        for _ in range(160):
            sigma = rng.sample(range(ell), ell)
            kappa = rng.sample(range(ell), ell)
            colours = [rng.randrange(3) for _ in cycles(kappa)]
            count += check(sigma, kappa, colours)
    # Each of the three pages sees the same black vertex and a nontrivial rotation.
    # Its central undetermined loop is killed at a leaf page.
    count += check([1, 2, 3, 4, 5, 0], [1, 0, 3, 2, 5, 4], [0, 1, 2])
    print(f"Original Schreier returns and the three-page tree test agree on {count} actions.")


if __name__ == "__main__":
    main()
