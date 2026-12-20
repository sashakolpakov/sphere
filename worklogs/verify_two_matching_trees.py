"""Common noncrossing trees and the signed chart of the eight-return mother."""

from collections import Counter
from itertools import combinations, product
from random import Random

from verify_five_directed_returns import parts
from verify_two_block_five_returns import nullity, relations
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm, transitive


def free(*words):
    out = []
    for word in words:
        for x in word:
            if out and out[-1] == -x:
                out.pop()
            else:
                out.append(x)
    return out


def pairs(F):
    return [(i, j) for i, j in enumerate(F) if i < j]


def mate(F, D):
    return mul(F, D, F, inv(D), F)


def signed(u, F, D, i):
    I = inv(D)
    return free(u[i], u[I[F[i]]], inverse(u[I[i]]))


def nodes(D):
    return {i: k for k, block in enumerate(parts(D)) for i in block}


def graph(J, D):
    vertex = nodes(D)
    return Counter(tuple(sorted((vertex[i], vertex[j]))) for i, j in pairs(J))


def insert(F, D, i):
    x = len(D)
    y, h = x + 1, x + 2
    I, j = list(inv(D)), F[i]
    assert i != j
    I.extend([I[i], I[j], y])
    I[i], I[j] = x, h
    G, E = F + (y, x, h), inv(I)
    b, a = mate(F, D), mate(G, E)
    v = nodes(D)
    assert graph(G, E) == graph(F, D) + Counter([tuple(sorted((v[i], v[j])))])
    assert graph(a, E) == graph(b, D) + Counter([(v[j], v[j])])
    assert cycles(mul(a, E)) == cycles(mul(b, D)) + 1
    u = [[] for _ in F]
    for p, q in pairs(F):
        u[p], u[q] = [p + 1], [-p - 1]
    z = u + [u[i], u[j], []]
    assert not signed(z, G, E, i)
    assert signed(z, G, E, x) == signed(u, F, D, i)
    for p, q in pairs(F):
        if {i, j} != {p, q}:
            assert signed(z, G, E, p) == signed(u, F, D, p)
    return G, E


def rank(edges, owner):
    parent = {}

    def root(i):
        p = owner[i]
        while p in parent:
            p = parent[p]
        return p

    for i, j in edges:
        p, q = root(i), root(j)
        if p != q:
            parent[p] = q
    return len(parent), {i: root(i) for i in owner}


def forests(T, owners):
    return all(rank(T, a)[0] == len(T) for a in owners)


def crossing(a, b, c, d, T, owners, lengths):
    # Check the actual components after deleting the crossing pair.
    def edge(i, j):
        return tuple(sorted((i, j)))

    old = {edge(a, c), edge(b, d)}
    cut = T - old
    repeated = []
    for owner in owners:
        _, w = rank(cut, owner)
        (pair,) = [edge(i, j) for i, j in combinations((a, b, c, d), 2) if w[i] == w[j]]
        repeated.append(set(pair))
    both = repeated[0] & repeated[1]
    if len(both) == 1:
        (q,) = both
        (s,) = {a, b, c, d} - repeated[0] - repeated[1]
        p, r = repeated[0] ^ repeated[1]
        assert old == {edge(p, r), edge(q, s)}
        choices = [edge(p, s), edge(r, s)]
        assert all(forests(cut | {edge(p, r), z}, owners) for z in choices)
        new = {edge(p, r), min(choices, key=lengths.get)}
    else:
        options = ({edge(a, b), edge(c, d)}, {edge(a, d), edge(b, c)})
        (new,) = [t for t in options if all(set(e) not in repeated for e in t)]
    assert forests(cut | new, owners)
    assert sum(lengths[z] for z in new) < sum(lengths[z] for z in old)
    return cut | new


def polygon_checks():
    count = 0
    for n in range(4, 13):
        S = list(range(n))
        lengths = chord_lengths([S])
        for a, b, c, d in combinations(S, 4):
            adj = [(a, b), (b, c), (c, d), (a, d)]
            T = {(a, c), (b, d)}
            for first, second in product(adj, repeat=2):
                owners = [
                    {i: p if i == q else i for i in (a, b, c, d)}
                    for p, q in (first, second)
                ]
                crossing(a, b, c, d, T, owners, lengths)
                count += 1
    return count


def chord_lengths(blocks):
    return {
        tuple(sorted((v[i], v[j]))): (j - i) * (len(v) - j + i)
        for v in blocks
        for i, j in combinations(range(len(v)), 2)
    }


def cuts(F, D):
    b = mate(F, D)
    V = set(nodes(D).values())
    edges = [graph(J, D) for J in (F, b)]

    def beta(X, E):
        inside = [e for e in E.elements() if set(e) <= X]
        return len(inside) - rank(inside, {i: i for i in X})[0]

    return {
        mask: beta(V, edges[0]) - beta(X, edges[0]) - beta(V - X, edges[1])
        for mask in range(1 << len(V))
        for X in [{v for v in V if mask >> v & 1}]
    }


def common(F, D, rng):
    owners = [nodes(F), nodes(mate(F, D))]
    blocks = parts(D)
    for block in blocks:
        assert all(D[i] == j for i, j in zip(block, block[1:] + block[:1]))
    lengths = chord_lengths(blocks)
    edges = list(lengths)
    rng.shuffle(edges)
    T = set()
    # Independent searches for augmenting paths on the two graphic matroids.
    exchanges = 0
    while len(T) < cycles(F) - 1:
        left, right = owners
        unused = [e for e in edges if e not in T]
        queue = [e for e in unused if forests(T | {e}, [left])]
        prev = dict.fromkeys(queue)
        for e in queue:
            if e in T:
                out = [
                    f
                    for f in unused
                    if f not in prev and forests(T - {e} | {f}, [left])
                ]
            else:
                if forests(T | {e}, [right]):
                    break
                out = [
                    f for f in T if f not in prev and forests(T - {f} | {e}, [right])
                ]
            for f in out:
                queue.append(f)
                prev[f] = e
        else:
            raise AssertionError("no augmentation")
        while e is not None:
            exchanges += e in T
            T ^= {e}
            e = prev[e]
        assert forests(T, owners)
    count = 0
    while True:
        witness = next(
            (
                (a, b, c, d)
                for S in blocks
                for a, b, c, d in combinations(S, 4)
                if tuple(sorted((a, c))) in T and tuple(sorted((b, d))) in T
            ),
            None,
        )
        if not witness:
            break
        T = crossing(*witness, T, owners, lengths)
        count += 1
    _, p = rank(T, {i: i for i in D})
    C = perm(
        len(D),
        *[
            [i for i in block if p[i] == v]
            for block in blocks
            for v in {p[j] for j in block}
        ],
    )
    assert cycles(C) + cycles(mul(inv(C), D)) == len(D) + cycles(D)
    assert cycles(C) + cycles(F) == len(D) + 1
    assert all(transitive(J, C) for J in (F, mate(F, D)))
    return C, count, exchanges


def check(F, D, rng):
    old = F, D
    before = cuts(F, D)
    n = len(F)
    assert 2 * len(pairs(F)) == n
    assert transitive(F, D) and transitive(mate(F, D), D)
    G = graph(F, D)
    for i, j in pairs(F):
        for k in (i, j, i, j):
            F, D = insert(F, D, k)
    after = cuts(F, D)
    for mask, value in after.items():
        assert value >= 0
        assert value - before[mask] == 2 * sum(
            ((mask >> i) ^ (mask >> j)) & 1 for i, j in G.elements()
        )
    C, uncross, augment = common(F, D, rng)
    m = len(F)
    assert m == 7 * n
    b = mate(F, D)
    a, c, d, e, f = b, mul(b, C), mul(F, C, inv(D), F), mul(F, D, F), mul(b, F, b)
    assert mul(e, inv(c), f, inv(b), d) == a
    assert cycles(c) == 1 and transitive(f, e)
    assert mul(inv(e), b, e) == mul(b, f, b) == F
    assert cycles(mul(f, e)) + cycles(mul(inv(mul(f, e)), c)) == m + 1
    assert mul(b, f, e) == D
    assert F[:n] == old[0]
    for i in range(n):
        j = D[i]
        while j >= n:
            j = D[j]
        assert j == old[1][i]

    # Compare free words before imposing any relation at all.
    z = [[i + 1] for i in range(m)]
    w = [free(z[i], inverse(z[b[i]])) for i in range(m)]
    u = [w[F[D[i]]] for i in range(m)]
    s = [free(w[F[i]], z[b[i]]) for i in range(m)]
    for j in range(m):
        i = b[e[j]]
        raw = free(w[d[i]], z[f[b[d[i]]]], inverse(z[j]), inverse(w[i]))
        r = signed(u, F, D, j)
        assert raw == free(s[C[j]], inverse(s[j]), inverse(r))

    # Read all eight families and all mother relations independently.
    moves = a, b, c, d, e, f
    returns = [
        (1,),
        (3,),
        (1, 2),
        (3, 2),
        (4,),
        (6,),
        (5, 6),
        (4, 5),
        (4, -2, 6, -3, 5, -1),
    ]
    dim = nullity(moves, relations(moves, returns))
    for J, L in (old, (F, D)):
        letters = [[] for _ in J]
        for k, (i, j) in enumerate(pairs(J), 1):
            letters[i], letters[j] = [k], [-k]
        rel = [signed(letters, J, L, i) for i, j in pairs(J)]
        assert nullity((perm(len(rel)),), rel) == dim
    return dim, uncross, augment


def main():
    rng = Random(183)
    tests = polygon_checks()
    results = []
    for k in (1, 2, 3, 4):
        F = perm(2 * k, *[(i, i + k) for i in range(k)])
        D = perm(2 * k, tuple(range(k)))
        assert cycles(mul(inv(D), F)) == 1
        results.append(check(F, D, rng))
        assert results[-1][0] == 0
        if k > 1:
            D = perm(2 * k, tuple(range(k)), tuple(reversed(range(k, 2 * k))))
            results.append(check(F, D, rng))
    results.append(check((1, 0, 3, 2), (0, 2, 1, 3), rng))
    dims, crossings, exchanges = map(sum, zip(*results))
    assert dims and crossings and exchanges
    print(
        f"{tests} local uncrossings and {len(results)} signed actions. "
        f"{crossings} actual uncrossings, {exchanges} exchanges. "
        "Cut slacks, free words, inverse, pass and nonpass binary ranks checked."
    )


if __name__ == "__main__":
    main()
