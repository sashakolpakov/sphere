"""One fixed pair of coefficient permutations, a single unknown cube permutation."""

from collections import defaultdict

from verify_bounded_commutator import connected
from verify_cubic_phases import build
from verify_positive_to_three import labels
from verify_residue_complements import cycles, inv, mul

ROWS = ((6, 0, 4), (3, 7, 0), (8, 1, 3), (5, 8, 1), (2, 6, 5), (4, 2, 8), (7, 5, 2))
LEFT_J = {2, 3, 4, 5}
LEFT_K = {2, 6, 7, 8}


def verify_rows():
    names = list(range(9))
    for i, j, a, b in [
        (3, 4, 3, 5),
        (5, 7, 6, 7),
        (1, 2, 4, 3),
        (5, 6, 6, 8),
        (2, 3, 0, 1),
    ]:

        def others(s, h, names=names):
            row = ROWS[s - 1]
            p = row.index(h)
            return [names[row[(p + j) % 3]] for j in [1, 2]]

        assert others(i, a) == others(j, b)
        names = [
            min(names[a], names[b]) if x in (names[a], names[b]) else x for x in names
        ]
    assert names == [0, 0, 2, 3, 3, 3, 6, 6, 6]
    for row in ROWS:
        w = tuple(names[i] for i in row)
        assert min(w, w[1:] + w[:1], w[2:] + w[:2]) in {(0, 3, 6), (2, 6, 3)}
        for i, u in enumerate(row):
            assert (u in LEFT_J) == (row[(i + 1) % 3] in LEFT_K)


def coefficients(J, K, col, known_arrows, singles):
    # No R or matching of holes. The original K rotation corresponds to J.
    roles = {*known_arrows, *known_arrows.values(), *singles}
    jl, kl = labels(J), labels(K)
    keys = {}
    for i in range(len(J)):
        if i not in roles:
            keys[i] = [(jl[i], -1), (kl[i], -1), col[i]]
    for h in sorted(set(known_arrows) | singles):
        left = h in singles
        a = h
        if left:
            outgoing = [(h, 3)]
            incoming = [(h, 6)]
        else:
            # z is directly before x in the fixed insertion table.
            z = known_arrows[h]
            outgoing = [(h, 0), (z, 6)]
            incoming = [(z, 0), (h, 3)]
        for site, v in outgoing:
            for i, k in enumerate((J[site], J[J[site]])):
                keys[k][0] = (a, v + i)
        for site, v in incoming:
            for i, k in enumerate((K[site], K[K[site]])):
                keys[k][1] = (a, v + i)
        offset = (col[h] - int(bool(left))) % 3
        for i, row in enumerate(ROWS):
            for d, u in enumerate(row):
                if (u in LEFT_J) == bool(left):
                    v = row[(d + 1) % 3]
                    assert (v in LEFT_K) == bool(left)
                    keys[a, i, d] = [(a, u), (a, v), (d + offset) % 3]

    def index(k):
        names = defaultdict(list)
        for site, entry in keys.items():
            names[entry[k]].append(site)
        assert all(sorted(keys[x][2] for x in li) == [0, 1, 2] for li in names.values())
        return {name: i for i, name in enumerate(sorted(names))}

    ji, ki = index(0), index(1)
    n = len(ji)
    assert n == len(ki)
    edges = [[None] * n for _ in range(3)]
    by_j = {}
    for site, (j, k, d) in keys.items():
        edges[d][ki[k]] = ji[j]
        by_j[d, ji[j]] = site
    L, M, N = map(tuple, edges)
    C, D = mul(N, inv(M)), mul(L, inv(N))
    connected(C, D)
    return C, D, keys, by_j, ji


def check(size, mixed=False):
    J, K, R, col, triples = build(size, mixed)
    arrows = {x: z for x, y, z in triples}
    singles = {y for x, y, z in triples}
    C, D, keys, by_j, ji = coefficients(J, K, col, arrows, singles)
    n = len(C)
    assert n == len(J) // 3 + 6 * len(triples)
    H = {i: R[i] for i in range(len(R)) if i in keys}
    for x, y, z in triples:
        for i, row in enumerate(ROWS):
            ids = [(y if u in LEFT_J else x, i, d) for d, u in enumerate(row)]
            H.update(zip(ids, ids[1:] + ids[:1], strict=True))
    assert all(R[K[i]] == J[R[i]] for i in range(len(R)))
    assert set(H) == set(H.values()) == set(keys)
    letter = {s: ji[k[0]] for s, k in keys.items()}
    T = [[None] * n for _ in range(3)]
    for s, t in H.items():
        d = keys[s][2]
        assert keys[t][2] == (d + 1) % 3
        T[d][letter[s]] = letter[t]
    T0, T1, W = map(tuple, T)
    assert T1 == mul(W, C) and T0 == mul(W, inv(D))
    assert mul(W, W, C, W) == D
    back = inv(C)
    rows = [(letter[s], letter[H[s]], letter[H[H[s]]]) for s in H if keys[s][2] == 1]
    assert sorted(rows) == sorted((back[i], W[i], W[W[i]]) for i in range(n))
    T = mul(W, inv(D)), mul(W, C), W
    result = {s: by_j[(d + 1) % 3, T[d][letter[s]]] for s, (_, _, d) in keys.items()}
    assert result == H
    old = {s: t for s, t in result.items() if isinstance(s, int)}
    for x, z in arrows.items():
        y, i, d = result[x, 0, 1]
        assert (i, d) == (0, 2) and y in singles
        old.update({x: y, y: z, z: x})
    assert tuple(old[i] for i in range(len(J))) == R
    count = tuple(len(cycles(a)) for a in (C, D, mul(C, D)))
    defect = n + 2 - sum(count)
    assert defect >= 0 and defect % 2 == 0
    print("degree", n, "mixed", mixed, "cycles", count, "defect", defect)


if __name__ == "__main__":
    verify_rows()
    for size in (1, 2, 3, 4, 5, 6, 17, 79, 233):
        check(size)
    check(3, True)
