"""Check the two-star reconstruction from the visible slot marks alone."""

from itertools import permutations
from random import Random

from verify_cross_cycle_label_exchanges import reduced_group, s3_homs
from verify_modular_edge_phases import rank
from verify_residue_complements import cycles, from_cycles, inv, mul, prefix, prefixes
from verify_reversing_the_poles import back
from verify_three_active_roles import ids
from verify_triangular_tree_returns import cut, tree_basis


def reconstruct(P, s, H, B, R, u, A, bits):
    """Only positions of H and R are supplied."""
    initial = H | R
    assert set(u) == initial
    previous = inv(P)
    si = inv(s)
    where = {x: i for i, x in u.items()}
    assert len(where) == len(u)

    def mark(i, x):
        if i in u:
            assert u[i] == x
        if x in where:
            assert where[x] == i
        u[i] = x
        where[x] = i

    while True:
        old = len(u)
        for i in B:
            if bits[i]:
                mark(i, previous[A[i]])
            elif A[i] in where:
                j = where[A[i]]
                k = s[j]
                if k in u:
                    mark(i, previous[u[k]])
                if i in u:
                    mark(k, P[u[i]])
            elif i in u:
                k = where[P[u[i]]]
                assert k in initial
                mark(si[k], A[i])
        if len(u) == old:
            break
    assert len(u) == len(s)
    return tuple(u[i] for i in range(len(s)))


def first(p, T):
    out = list(range(len(p)))
    for i in T:
        j = p[i]
        while j not in T:
            j = p[j]
        out[i] = j
    return tuple(out)


def cover(s, S):
    edges = {(j, s[j]) for j in S if s[j] in S and s[j] != j}
    R = set(S)
    for x in S:
        if all(i in R - {x} or j in R - {x} for i, j in edges):
            R.remove(x)
    return R


def check(c, w, s, p, h, rng):
    g = len(p)
    H = set(range(h))
    S = set(range(h, g))
    B = {0} | S
    alpha = mul(inv(s), p)
    v = mul(alpha, w, inv(alpha))
    legal = (
        len(set(ids(p, c, v))) == 1
        and len(cycles(mul(c, inv(p)))) + len(cycles(mul(v, p))) == g + 1
    )
    V = {alpha[i] for i in B}
    both = sum(bool(H.intersection(row) and V.intersection(row)) for row in cycles(p))
    by_slots = (
        all((H | V).intersection(row) for row in cycles(p))
        and both == 1
        and prefix(first(p, H), c)
        and prefix(first(mul(inv(alpha), p, alpha), B), inv(w))
    )
    assert legal == by_slots
    if not legal:
        return 0
    y = [() if i in H else (i - h + 1,) for i in range(g)]
    rows = [(g - h + 1,) + y[i] + back(y[p[i]]) + y[alpha[i]] for i in B]
    a, d = tree_basis(c, w)
    expanded = [d[i] + a[i] + back(a[p[i]]) + a[alpha[i]] for i in range(g)]
    assert g - rank(expanded) == len(B) - rank(rows)
    if g <= 5:
        assert s3_homs(*reduced_group(g, expanded)) == s3_homs(
            *reduced_group(len(B), rows)
        )
    if rank(rows) < len(B):
        return 1
    R = cover(s, S)
    u = tuple(rng.sample(range(g), g))
    P = mul(u, p, inv(u))
    A = {i: u[alpha[i]] for i in B}
    bits = {i: alpha[i] == p[i] for i in B}
    assert reconstruct(P, s, H, B, R, {j: u[j] for j in H | R}, A, bits) == u
    return 2


def stars(g, h):
    c = from_cycles([tuple(range(h))] + [(i,) for i in range(h, g)])
    w = from_cycles([(0,) + tuple(range(h, g))] + [(i,) for i in range(1, h)])
    return c, w


def main():
    rng = Random(719)
    modes = set()
    for g in range(1, 6):
        for h in range(1, g + 1):
            c, w = stars(g, h)
            for s in prefixes(mul(c, w)):
                for p in permutations(range(g)):
                    modes.add(check(c, w, s, p, h, rng))
    assert modes == {0, 1, 2}
    for g in range(6, 24):
        for _ in range(40):
            h = rng.randrange(1, g + 1)
            c, w = stars(g, h)
            s = cut(mul(c, w), rng)
            for p in (s, tuple(range(g)), tuple(rng.sample(range(g), g))):
                check(c, w, s, p, h, rng)
    print(
        "Verified the two cyclic restrictions, tree-word elimination and slot reconstruction."
    )


if __name__ == "__main__":
    main()
