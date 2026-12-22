"""Check pin cofactor and cycle-flow determinant by separate bases."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_third_permutation_alternating import det
from verify_two_hub_rotations import c, cyc, inv, mul, orbs


def flow_basis(u, w):
    n = len(u)
    left, right = orbs(u), orbs(w)
    ends = [
        {i: j + s for j, group in enumerate(G) for i in group}
        for s, G in ((0, left), (len(left), right))
    ]
    conn = [[] for _ in range(len(left) + len(right))]
    basis = []
    for i in range(n):
        a, b = ends[0][i], ends[1][i]
        way = {b: []}
        visit = [b]
        for x in visit:
            for y, j, s in conn[x]:
                if y not in way:
                    visit.append(y)
                    way[y] = way[x] + [(j, s)]
        if a not in way:
            conn[a].append((b, i, 1))
            conn[b].append((a, i, -1))
            continue
        v = [0] * n
        v[i] = 1
        for j, s in way[a]:
            v[j] = s
        assert all(sum(v[j] for j in z) == 0 for z in left + right)
        basis.append(v)
    assert len(basis) == n + 1 - len(left) - len(right)
    return basis


def verify(u, w, P, stats):
    n = len(P)
    f = sum(i == j for z in (u, w) for i, j in enumerate(z))
    jmat = []
    for i in range(n):
        row = [0] * n
        if not i:
            row[0] = 1
        else:
            row[u[i]] += 1
            row[u[u[i]]] += 1
            row[w[P[i]]] -= 1
            row[w[w[P[i]]]] -= 1
        jmat.append(row)
    d = abs(det(jmat))
    b = n + 1 - c(u) - c(w)
    p = n - c(P)
    if p < b + f - 2:
        assert d % 3 == 0
    if p < b:
        assert d == 0
    if p != b:
        return
    basis = flow_basis(u, w)
    D = [[v[P[i]] - v[i] for v in basis] for group in orbs(P) for i in group[1:]]
    assert d == 3 ** (f - 2) * det(D) ** 2
    stats["singular" if not d else "unit" if d == 1 else "larger"] += 1
    stats["fixed factor"] += int(d > 0 and f > 2)
    stats["flow index"] += int(abs(det(D)) > 1)


def main():
    stats = Counter()
    rng = Random(97215)
    for k in (1, 3, 5, 7, 9, 11, 13, 15, 17, 19):
        I = tuple(range(k))
        for _ in range(80):
            s = list(I[1:])
            rng.shuffle(s)
            u = cyc(k, *(s[j : j + 3] for j in range(0, k - 3, 3)))
            s = [0] + s
            rng.shuffle(s)
            w = cyc(k, *(s[j : j + 3] for j in range(0, k - 2, 3)))
            if c(mul(inv(w), u)) != 1:
                continue
            b = k + 1 - c(u) - c(w)
            for _ in range(35):
                rng.shuffle(s)
                verify(u, w, cyc(k, s[: b + 1]), stats)
                verify(u, w, cyc(k, *zip(s[: 2 * b : 2], s[1 : 2 * b : 2])), stats)
    u = tuple(2 * i % 7 for i in range(7))
    w = tuple((2 * i - 2) % 7 for i in range(7))
    for P in permutations(range(7)):
        verify(u, w, P, stats)
    assert all(stats.values())
    print(stats)


if __name__ == "__main__":
    main()
