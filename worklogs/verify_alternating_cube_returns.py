"""Check the alternating-side code against unreduced binary return rows."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_bank_exchange import cycles
from verify_cube_block_tree import tree, y_of
from verify_three_letter_square_root import rank2, small
from verify_two_hub_rotations import c, cyc, inv, mul, o


def seq(*factors):
    return mul(*reversed(factors))


def length(p):
    return len(p) - c(p)


def lift(g, X):
    return tuple(g[i] * len(x) + u for i, x in enumerate(X) for u in x)


def normalize(t, z, X, L):
    n = len(t)
    y = y_of(t, z)
    ident = tuple(range(len(X[0])))
    Y = [None] * n
    for i in t:
        Y[t[z[i]]] = seq(inv(X[z[i]]), inv(L[i]), X[i], X[t[i]], X[i])
    assert lift(y, Y) == y_of(lift(t, X), lift(z, L))
    links = [[] for _ in t]
    for p, Q in [(z, L), (y, Y)]:
        for row in cycles(p):
            for i in row[1:]:
                links[i].append((p[i], Q[i]))
                links[p[i]].append((i, inv(Q[i])))
    paths = {0: ident}
    queue = [0]
    for u in queue:
        for v, g in links[u]:
            if v not in paths:
                paths[v] = seq(paths[u], g)
                queue.append(v)
    assert len(paths) == n

    def gauge(p, Q):
        return [seq(paths[i], Q[i], inv(paths[p[i]])) for i in range(n)]

    X, L, Y = gauge(t, X), gauge(z, L), gauge(y, Y)
    R = [Y[t[z[i]]] for i in range(n)]
    return X, L, R


def run(t, z, X, L, R, side, stats, nullity):
    idx, pin, depth, edges = tree(t, z)
    ident = tuple(range(len(X[0])))
    k = 0
    records = {}
    table = (L, R)
    target = 0
    for row in cycles(z):
        for q in table:
            assert sum(int(q[j] != ident) for j in row) <= 1
        target += sum(length(table[(depth[idx[j]] + side) % 2][j]) for j in row)
    z = list(z)
    pending = []
    for a in [t[i] for _, _, i in reversed(edges)] + [pin]:
        b = t[a]
        assert z[a] == a
        A = X[a]
        assert seq(A, X[b], A) == seq(L[a], A, R[a])
        charge = (depth[idx[a]] + side) % 2
        k += length(table[charge][a])
        U = T = ident
        if charge == 0:
            seen = seq(inv(A), L[a], A)
            U = seq(seen, R[a])
            assert U == seq(X[b], A)
        else:
            seen = seq(A, R[a], inv(A))
            T = seq(L[a], seen)
            assert T == seq(A, X[b])
        assert length(seen) == length(table[charge][a])
        records[a] = (seen, R[a]) if charge else (L[a], seen)
        if a == pin:
            square = seq(U, T)
            break
        j = z.index(b)
        assert j != b and seq(U, X[b], T) == seq(L[b], X[z[b]], R[b])
        pending.append((a, b, charge, U, T, L[b], R[b], z[b]))
        L[j] = seq(L[j], inv(U), L[b])
        R[j] = seq(R[b], inv(T), R[j])
        z[j], z[b] = z[b], None
    assert target == k
    assert abs(nullity - c(X[pin])) <= k
    assert square == seq(X[pin], X[pin])
    # Determine the Schreier generators and their images from records alone.
    F, G, eps = {pin: ident}, {pin: ident}, {pin: 1}
    for a, b, _, U, T, l, r, n in reversed(pending):
        F[b] = seq(inv(U), l, F[n])
        G[b] = seq(G[n], r, inv(T))
        eps[b] = eps[n]
        F[a] = seq(T, inv(G[b]))
        G[a] = seq(inv(F[b]), U)
        eps[a] = -eps[b]
    edges = [(square, square)]
    for a, (C, conj) in records.items():
        delta = seq(inv(F[a]), C, F[a])
        image = seq(G[a], conj, inv(G[a]))
        if eps[a] < 0:
            image = seq(inv(square), image, square)
        edges.extend([(delta, image), (image, seq(inv(square), delta, square))])
    for src, dst in edges:
        assert seq(src, X[pin]) == seq(X[pin], dst)
    recovered = {pin: X[pin]}
    if nullity == 1:
        queue = [0]
        known = {0: X[pin][0]}
        for u in queue:
            for src, dst in edges:
                v = src[u]
                y = dst[known[u]]
                if v not in known:
                    known[v] = y
                    queue.append(v)
                assert known[v] == y
        assert len(known) == len(ident)
        recovered[pin] = tuple(known[i] for i in ident)
        stats["Schreier"] += 1
    if nullity == 1 and k == 0:
        assert c(square) == 1
        recovered[pin] = seq(*([square] * ((len(ident) + 1) // 2)))
        stats["unique"] += 1
    for a, b, charge, U, T, l, r, next_b in reversed(pending):
        B = seq(inv(U), l, recovered[next_b], r, inv(T))
        recovered[b] = B
        recovered[a] = seq(inv(B), U) if charge == 0 else seq(T, inv(B))
    assert [recovered[i] for i in range(len(t))] == X
    stats["tested"] += 1
    stats["zero cost"] += k == 0
    stats["sharp positive"] += int(k > 0 and abs(nullity - c(X[pin])) == k)
    return k


def trial(t, z, X, L, stats):
    before = rank2(*small(lift(t, X), lift(z, L)))
    X, L, R = normalize(t, z, X, L)
    assert before == rank2(*small(lift(t, X), lift(z, L)))
    k = [run(t, z, X, L.copy(), R.copy(), side, stats, before) for side in range(2)]
    h = lift(t, X)
    Z = lift(z, L)
    Y = y_of(h, Z)
    if o(Z, Y) == 1 and c(Z) + c(Y) + c(mul(inv(Y), Z)) == len(h) + 2:
        stats["coefficient test"] += 1
        assert min(k) <= len(X[0]) - 1


def main():
    stats = Counter()
    rng = Random(3167)
    for f, n in [(3, 1), (3, 3)]:
        t = cyc(n, *([(1, 2)] if n == 3 else []))
        z = cyc(n, *([(0, 1)] if n == 3 else []))
        for q in product(permutations(range(f)), repeat=2 * n):
            trial(t, z, q[:n], q[n:], stats)
    for n in (5, 9, 17, 39):
        for _ in range(100):
            # Add leaves at arbitrary existing vertices.
            t = [0]
            z = [0]
            for a in range(1, n, 2):
                b = a + 1
                i = rng.randrange(a)
                t.extend([b, a])
                z.extend([a, z[i]])
                z[i] = b
            t, z = tuple(t), tuple(z)
            idx, _, depth, _ = tree(t, z)
            f = rng.choice((3, 5, 9, 15))
            I = tuple(range(f))
            X = [tuple(rng.sample(I, f)) for i in t]
            L = [tuple(rng.sample(I, f)) for i in t]
            trial(t, z, X, L, stats)
            for side in (0, 1):
                L = [
                    I
                    if (depth[idx[i]] + side) % 2 == 0
                    else seq(X[i], X[t[i]], X[i], inv(X[z[i]]))
                    for i in range(n)
                ]
                trial(t, z, X, L, stats)
    print(stats)
    assert all(stats[key] for key in ("sharp positive", "unique", "coefficient test"))


if __name__ == "__main__":
    main()
