"""Compare the split words as cyclic free words before imposing any relations."""

from itertools import combinations

from verify_cyclic_periodic_anchor import free_reduce
from verify_dihedral_packets_with_one_open_return import packet_stock
from verify_original_index_mixed_direction import determinant
from verify_unrestricted_dihedral_returns import (
    alternating,
    c_pair,
    cycles,
    inv_word,
    inverse,
    mul,
    orbit_labels,
    permutation,
    plane,
    reduced,
    regina_group,
    seamed,
    word_group,
)


def first_return(x, D):
    lab = {v: i for i, v in enumerate(D)}

    def first(i):
        j = x[i]
        while j not in lab:
            j = x[j]
        return lab[j]

    return tuple(first(i) for i in D)


def word(*args):
    return [v for v in args if v]


def cyclic(w):
    z = tuple(free_reduce(w))
    return min([z[i:] + z[:i] for i in range(len(z))], default=())


def check(P, L, F, D):
    n, t = len(F), len(D)
    C = c_pair(P, L)[1]
    t4 = mul(L, C)
    ff = mul(F, t4)
    assert all(plane(x, y) for x, y in ((F, P), (F, L), (mul(F, L), C)))
    S = first_return(F, D)
    assert len(cycles(S)) == 1
    split = mul(inverse(permutation(n, [[D[i] for i in cycles(S)[0]]])), F)
    p, q, r = [first_return(mul(split, x), D) for x in (P, L, t4)]
    V = mul(S, r)
    assert V == first_return(ff, D)
    joint, j = orbit_labels(p, q)
    tile, h = orbit_labels(split, P, L)
    k = len(cycles(F)) - 1
    assert k >= j - h
    roots = {tile[d]: joint[i] for i, d in enumerate(D)}
    assert len(roots) == h
    names = {a: i + 1 for i, a in enumerate(sorted(set(joint) - set(roots.values())))}
    x = [names.get(a, 0) for a in joint]

    def lift(Y, y):
        a, b = orbit_labels(split, Y)
        assert len(cycles(y)) == b and b + len(cycles(mul(S, y))) == t + 1
        lookup = {a[d]: x[i] for i, d in enumerate(D)}
        assert all(lookup[a[d]] == x[i] for i, d in enumerate(D))
        return [lookup[u] for u in a]

    left, right = lift(P, p), lift(L, q)
    u = [word(a, -b) for a, b in zip(left, right)]
    letter, H, rels = reduced(P, L, F, D[0])
    phi = {v: u[i] for i, v in letter.items()}
    assert all(
        free_reduce(u[i]) == free_reduce(phi.get(letter.get(i), [])) for i in range(n)
    )

    def substitute(row):
        ans = []
        for a in row:
            z = phi[abs(a)]
            ans.extend(z if a > 0 else inv_word(z))
        return ans

    prev = inverse(S)
    rows = []
    for orb in cycles(ff):
        raw = []
        tiny = []
        for i in reversed(orb):
            raw.extend(H[C[i]] + inv_word(H[i]))
            if i in D:
                d = D.index(i)
                tiny.extend(word(-x[d], x[prev[d]]))
        assert cyclic(substitute(raw)) == cyclic(tiny)
        if any(i in D for i in orb):
            rows.append(tiny)
    assert len(rows) == len(cycles(V))
    passed = not regina_group(k, rels).countGenerators()
    compressed = regina_group(j - h, rows)
    if k == j - h:
        assert str(compressed.abelianisation()) == str(
            regina_group(k, rels).abelianisation()
        )
    if passed:
        assert (
            not compressed.abelianisation().countInvariantFactors()
            and not compressed.abelianisation().rank()
        )
        assert plane(ff, mul(P, t4))
        assert orbit_labels(p, q, r)[1] == h
        assert len(rows) >= j - h + 1
    return passed, rows, j - h


def odd(n):
    return tuple(
        permutation(n, [[i, i + 1] for i in range(start, n - 1, 2)]) for start in (0, 1)
    )


def crossing(a, b, x):
    # Strict prefix difference for an oriented transposition a, evaluated on b.
    rank = inverse(cycles(x)[0])

    def height(i):
        return int(rank[a[0]] < rank[i]) - int(rank[a[1]] < rank[i])

    return height(b[0]) - height(b[1])


def path_case(n, D):
    P, L = odd(n)
    F = permutation(n, [D])
    C = c_pair(P, L)[1]
    t4 = mul(L, C)
    p, q, r = [first_return(y, D) for y in (P, L, t4)]
    s = first_return(F, D)
    V = mul(s, r)
    assert plane(F, P) and plane(F, L)
    assert len(cycles(V)) == n - len(D) + 1
    edges = [[a for a in cycles(y) if len(a) == 2] for y in (p, q)]
    a, b = edges
    assert len(a) == len(b)

    def omega(i, k):
        return crossing(i, k, s) - crossing(i, k, inverse(r))

    assert all(omega(i, k) == 0 for bank in edges for i in bank for k in bank)
    det = abs(determinant([[omega(i, k) for k in b] for i in a]))
    if det:
        assert plane(mul(F, L), C)
    if plane(mul(F, L), C):
        passed, rows, k = check(P, L, F, D)
        assert k == n - len(D)
        ab = [
            [row.count(i) - row.count(-i) for i in range(1, k + 1)] for row in rows[:-1]
        ]
        assert det == abs(determinant(ab))
        assert not passed or det == 1
        K, z = seamed(P, L, F, D[0])
        if passed:
            assert not word_group(len(K), K, z).countGenerators()
        if det == 1:
            assert passed  # Specific test inputs only.
    return det


def main():
    assert path_case(7, (0, 3, 5, 1, 6)) == 2
    for n, D in [
        (3, (0, 2)),
        (5, (0, 2, 4)),
        (7, (0, 4, 2, 6, 5)),
        (9, (0, 7, 3, 8, 2, 5)),
        (9, (0, 3, 6, 2, 5, 8)),
    ]:
        assert path_case(n, D) == int(D != (0, 3, 6, 2, 5, 8))
    P, L = odd(9)
    D = (0, 7, 3, 8, 2, 5)
    F = permutation(9, [D])
    for k in range(1, len(D) + 1):
        for marks in combinations(D, k):
            assert check(P, L, F, marks)[0]
    for chain in (True, False):
        P, L, F, D = packet_stock(3, chain)
        for marks in [D, D[::2], D[::4], D[:1]]:
            assert check(P, L, F, marks)[0]
    p, l = alternating(6)
    P = (*p, *(i + 6 for i in p))
    L = (*l, *(i + 6 for i in l))
    D = (1, 3, 4, 5, 7, 9, 10, 11)
    F = permutation(12, [D, (0, 2), (6, 8)])
    for marks in [D, D[::2], (1, 7)]:
        assert not check(P, L, F, marks)[0]
    print(
        "Verified the fourth chart, cyclic free words, orbit ranks and odd-path crossing determinants."
    )


if __name__ == "__main__":
    main()
