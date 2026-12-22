"""Two-opposite-page dipoles, local stars and their inverse."""

from collections import Counter
from itertools import combinations, pairwise, permutations, product

from verify_positive_cycle_forms import rank
from verify_residue_complements import cycles
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs, plane


def labels(parts):
    return {x: i + 1 for i, part in enumerate(parts) for x in part}


def rotate(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def words(L, R, z):
    return Counter(
        rotate(tuple(a for i in orbit for a in (-z[i], z[L[i]])))
        for orbit in cycles(mul(R, L))
    )


def binary_rank(rows):
    packed = []
    for w in rows:
        v = 0
        for j in w:
            v ^= 1 << abs(j)
        packed.append(v)
    return rank(packed)


def partition(*pp):
    return {frozenset(z) for z in orbs(*pp)}


def dipole(L, R, E, F, counts, star=False):
    n = len(L)
    assert c(L) == c(R) == 1
    for K in E, F:
        assert all(i != K[i] and K[K[i]] == i for i in range(n))
        for order in L, R:
            assert c(mul(K, order)) == n // 2 + 1

    # Number slots H_U, P_U, H_V, P_V inside each index.
    N = 4 * n
    W = [0] * N
    G = [0] * N
    M = tuple(x ^ 3 for x in range(N))
    for offset, order in ((0, inv(L)), (2, inv(R))):
        for i in range(n):
            u = 4 * i + offset
            W[u], W[u + 1] = u + 1, 4 * order[i] + offset
    for i in range(n):
        for j in range(4):
            G[4 * i + j] = 4 * (E if j in (1, 2) else F)[i] + j
    W, G = tuple(W), tuple(G)
    assert mul(M, G) == mul(G, M)
    assert len(orbs(M, G)) == n
    C = mul(cyc(N, (1, 3)), W)
    assert c(C) == 1 and all((C[i] ^ i) & 1 for i in C)
    for page in ((1, 2), (0, 3)):
        J = tuple(G[i] if i % 4 in page else i for i in range(N))
        assert c(mul(C, J)) == 1 + n

    # Split a single transposition. Compare cyclic words before free reduction.
    joined = mul(C, M)
    fixed = tuple(i for i in joined if joined[i] == i and i % 2)
    assert sorted(fixed) == [1, 3]
    assert all(joined[i] == i ^ 2 for i in range(5, N, 2))
    z = labels(orbs(E, F))
    realized = Counter()
    for seg in cycles(joined):
        if seg[0] % 2 == 0:
            w = tuple(z[i // 4] * (1 if i % 4 == 2 else -1) for i in reversed(seg))
            realized[rotate(w)] += 1
    target = words(L, R, z)
    assert realized == target

    # Recover from the singleton positions and common registration.
    raw = mul(cyc(N, fixed), C)
    assert c(raw) == 2
    assert inv(tuple(raw[4 * i + 1] // 4 for i in range(n))) == L
    assert inv(tuple(raw[raw[M[4 * i + 1]]] // 4 for i in range(n))) == R
    assert tuple(G[4 * i + 1] // 4 for i in range(n)) == E
    assert tuple(G[4 * i] // 4 for i in range(n)) == F

    T, X, Y = mul(F, E), mul(E, L), mul(R, E)
    a, b = o(X, Y), o(mul(T, X), mul(Y, inv(T)))
    v = o(X, Y, T)
    r, k = binary_rank(target), len(orbs(E, F))
    assert r <= c(mul(Y, X)) - a - b + v <= v - 2 <= k - 1
    if r == k - 1:
        assert k + 1 == v and a == b and c(mul(Y, X)) == 2 * a - 2
        assert partition(X, T) == partition(Y, T) == partition(X, Y, T)
        idx = labels(orbs(X, T))
        assert all(idx[i] != idx[E[i]] for i in E)
        assert len({frozenset((idx[i], idx[E[i]])) for i in E}) == k
        assert plane(inv(X), T) and plane(Y, T)
        for component in orbs(X, T):

            def local(q, sites=component):
                return tuple(sites.index(q[i]) for i in sites)

            TX, YT = mul(T, X), mul(Y, inv(T))
            aa = o(local(X), local(Y))
            bb = o(local(TX), local(YT))
            assert c(local(mul(Y, X))) == aa + bb + c(local(T)) - 2
            local_z = {i: z[j] for i, j in enumerate(component)}
            assert binary_rank(words(local(X), local(Y), local_z)) == c(local(T)) - 1
        counts["rank"] += 1
        counts["refined"] += a > v
    elif star:
        raise AssertionError("star rank")
    counts["dipoles"] += 1


def disjoint(A, B):
    return A + tuple(len(A) + j for j in B)


def matchings(pts):
    if not pts:
        yield []
        return
    for i in range(1, len(pts)):
        for tail in matchings(pts[1:i] + pts[i + 1 :]):
            yield [(pts[0], pts[i]), *tail]


def projected(X, Y, T):
    m = len(X)
    ix, iy = labels(cycles(X)), labels(cycles(Y))
    paths = [(a, b) for s in cycles(T) for a, b in pairwise(s)]
    rows = [
        (1 << ix[a]) ^ (1 << ix[b]) ^ (1 << (m + iy[a])) ^ (1 << (m + iy[b]))
        for a, b in paths
    ]
    return paths if rank(rows) == len(paths) else None


def star(X, Y, T, paths, counts):
    m = len(T)
    E = tuple(range(m, 2 * m)) + tuple(range(m))
    F = mul(disjoint(T, inv(T)), E)
    generated = 0
    for sub in combinations(paths, c(X) - 1):
        xp = cyc(m)
        yp = cyc(m)
        for edge in paths:
            if edge in sub:
                xp = mul(xp, cyc(m, edge))
            else:
                yp = mul(cyc(m, edge), yp)
        if c(mul(xp, X)) > 1 or c(mul(Y, yp)) > 1:
            continue
        L, R = mul(E, disjoint(X, xp)), mul(disjoint(Y, yp), E)
        dipole(L, R, E, F, counts, True)
        recovered = mul(E, L)[:m], mul(R, E)[:m], mul(F, E)[:m]
        assert recovered == (X, Y, T)
        assert partition(mul(E, L), mul(F, E)) == {
            frozenset(range(m)),
            *(frozenset(m + i for i in s) for s in cycles(T)),
        }
        z = labels(orbs(E, F))
        central = words(X, Y, z)
        extra = words(L, R, z)
        assert not (central - extra)
        assert all(
            all(a == -b for a, b in zip(w[::2], w[1::2])) for w in extra - central
        )
        if all(len(cy) == 2 for cy in cycles(T)):
            for p in orbs(E, F):
                assert len(p) == 4

                def near(K, W, points=p):
                    return all(W[i] == K[i] or W[K[i]] == i for i in points)

                assert (near(E, L) and near(F, R)) or (near(F, L) and near(E, R))
            P, W = mul(X, T), mul(inv(Y), T)
            assert plane(P, W) and plane(P, T) and plane(W, T)
            assert o(P, W) == o(P, T) == o(W, T) == 1
            assert (mul(T, inv(P)), mul(T, inv(W))) == (inv(X), Y)
            counts["matching"] += 1
        counts["stars"] += 1
        generated += 1
    assert generated


def check_integration(X, Y, T, counts):
    # Compare the two sets of S3-valued solutions on the central letter values.
    z = labels(cycles(T))
    ix, iy = labels(cycles(X)), labels(cycles(Y))
    m = len(T)
    unit = (0, 1, 2)
    group = tuple(permutations(unit))
    lifted = Counter()
    for assign in product(group, repeat=c(X) + c(Y) - 2):
        a = (None, unit, *assign[: c(X) - 1])
        b = (None, unit, *assign[c(X) - 1 :])
        w = tuple(mul(a[ix[i]], b[iy[i]]) for i in range(m))
        if all(w[i] == w[T[i]] for i in range(m)):
            lifted[tuple(w[s[0]] for s in cycles(T))] += 1
    rows = words(X, Y, z)
    direct = Counter()
    for tail in product(group, repeat=c(T) - 1):
        values = (None, unit, *tail)
        if all(
            mul(unit, *(values[i] if i > 0 else inv(values[-i]) for i in w)) == unit
            for w in rows
        ):
            direct[values[1:]] += 1
    assert lifted == direct and max(lifted.values()) == 1
    counts["S3"] += 1


def main():
    counts = Counter()
    for n in (2, 4, 6):
        L = cyc(n, tuple(range(n)))
        match = [cyc(n, *edges) for edges in matchings(tuple(range(n)))]
        for p in permutations(range(1, n)):
            R = cyc(n, (0,) + p)
            both = [e for e in match if plane(e, L) and plane(e, R)]
            for E, F in product(both, repeat=2):
                dipole(L, R, E, F, counts)
    for m in range(1, 5):
        perms = tuple(permutations(range(m)))
        for A, Y, T in product(perms, repeat=3):
            if c(A) + c(Y) + c(T) != m + 2:
                continue
            if any(o(p, q) > 1 or not plane(p, q) for p, q in ((A, Y), (A, T), (Y, T))):
                continue
            X = inv(A)
            check_integration(X, Y, T, counts)
            paths = projected(X, Y, T)
            if paths is not None:
                star(X, Y, T, paths, counts)
    for k in (3, 4, 5, 8, 11):
        m = 2 * k
        join = cyc(m, tuple(range(0, m, 2)))
        pairs = tuple((i, i + 1) for i in range(0, m, 2))
        A = mul(join, cyc(m, *pairs[::2]))
        Y = mul(join, cyc(m, *pairs[1::2]))
        T = cyc(m, *pairs)
        X = inv(A)
        star(X, Y, T, projected(X, Y, T), counts)
    assert all(counts[key] for key in ("matching", "stars", "S3", "refined"))
    print("Opposite pages", counts)


if __name__ == "__main__":
    main()
