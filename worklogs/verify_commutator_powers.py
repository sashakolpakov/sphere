"""Direct cycle words, labelled conjugation and the layer transfer."""

from itertools import permutations, product
from random import Random

from verify_all_commuting_registers import invariants
from verify_palindromic_returns import cocycle
from verify_register_first_return import hom
from verify_residue_complements import cycles, from_cycles, inv
from verify_seven_site_lifts import prod
from verify_signed_dual_pair import count, rank
from verify_twin_tour import orb


def local(e):
    slots = {1: [], 2: [], -1: [], -2: []}
    turns = []
    j = 0
    for word in [(2,), (1,) * e + (-2,), (1, 2, -1, -2)]:
        start = j
        for z in word:
            slots[z].append(j)
            slots[-z].append(j + 1)
            j += 2
        turns.extend((i, i + 1 if i < j - 1 else start) for i in range(start + 1, j, 2))
    orders = {1: [*range(e), e + 1, e], 2: [0, 2, 1, 3]}
    r = from_cycles(
        [[slots[i][k] for k in orders[abs(i)][:: 1 if i > 0 else -1]] for i in slots]
    )
    match = from_cycles(turns)
    assert len(orb(match, r)) == 1
    assert count(prod(match, r)) == e + 4


def raw(t, b, powers):
    n = len(t)
    ps = [tuple(range(n)), t, b]
    rows = []
    for w in [(3,), (2, 3, -2, -3)]:
        move, labels = cocycle(w, ps)
        rows.extend([[j for i in z for j in labels[i]] for z in cycles(move)])
    c = []
    windows = []
    for i in range(n):
        assert powers[i] == powers[t[i]]
        v = i
        walk = []
        for _ in range(powers[i]):
            walk.append(v)
            v = t[v]
        c.append(inv(b)[v])
        windows.append(walk)
    rows.extend(
        [
            [x for i in z for x in [*(j + 1 for j in windows[i]), -n - 1 - c[i]]]
            for z in cycles(c)
        ]
    )
    return tuple(c), rows, windows


def check(t, b, powers, solve):
    n = len(t)
    m = prod(t, b, inv(t), inv(b))
    c, rows, windows = raw(t, b, powers)
    assert m == prod(t, inv(c), inv(t), c)
    assert prod(c, inv(m), t) == prod(t, c)
    u, v, h, q = [len(orb(*ps)) for ps in [(b, m), (c, m), (b, c, m), (b, c)]]
    d1 = n + 2 * u - 2 * count(b) - count(m)
    d2 = n + 2 * v - 2 * count(c) - count(m)
    assert d1 >= 0 and d2 >= 0
    mat = [[row.count(i) - row.count(-i) for i in range(1, 2 * n + 1)] for row in rows]
    for prime in (2, 101):
        assert n + 1 - rank([row[:] for row in mat], prime) >= (d1 + d2) // 2
    assert count(m) - u - v + h >= 0 and q >= h
    if d1:
        return
    mb = prod(m, b)
    alt = [[i + 1, -j - 1] for i, j in enumerate(mb)]
    alt.extend([[j + 1 for i in z for j in windows[i]] for z in cycles(c)])
    d, a = invariants(2 * n, rows)
    assert invariants(n, alt) == (d - (n - u), a)
    if solve:
        assert hom(2 * n, rows, {}) == 6 ** (n - u) * hom(n, alt, {})


def lift(l, x, e):
    n = len(l)
    _, base, _ = raw(l, x, [1] * n)
    t = tuple(range(n, n * e)) + l
    b = tuple(n * j + i for j in range(e) for i in x)
    _, expanded, _ = raw(t, b, [e] * (n * e))
    d, a = invariants(2 * n, base)
    assert invariants(2 * n * e, expanded) == (d + n * (e - 1), a)
    if n <= 3 and e <= 3:
        pinned = expanded + [[i + 1] for i in range(n * (e - 1))]
        assert hom(2 * n * e, pinned, {}) == hom(2 * n, base, {})


def main():
    for e in range(1, 35):
        local(e)
    for n in range(1, 4):
        for t, b in product(permutations(range(n)), repeat=2):
            if len(orb(t, b)) != 1:
                continue
            for ex in product((1, 2, 5), repeat=count(t)):
                powers = [0] * n
                for z, r in zip(cycles(t), ex, strict=True):
                    for i in z:
                        powers[i] = r
                check(t, b, powers, True)
            if count(t) == 1:
                for e in (2, 3):
                    lift(t, b, e)
    rng = Random(111)
    for n in (4, 6, 9):
        t = tuple((i + 1) % n for i in range(n))
        for _ in range(6):
            b = tuple(rng.sample(range(n), n))
            check(t, b, [n + 3] * n, False)
            lift(t, b, 4)
    print(
        "Commutator cycle ranks, positive words, repeated layers and all local rotations through power 34 checked."
    )


if __name__ == "__main__":
    main()
