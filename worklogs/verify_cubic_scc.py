"""Check local plane pairs, two paths, face gauges and arbitrary products."""

from collections import Counter
from itertools import combinations, product
from random import Random

from verify_basis_pinned import SYM, accepts, components, independent, joined, returns
from verify_cubic_generator_expansion import choose, expand
from verify_two_hub_rotations import c, inv, mul, o, orbs, plane


def both(A, W):
    B = mul(inv(W), A, W)
    L = mul(A, W, inv(A))
    assert o(A, B) == o(W, L) == 1
    assert c(A) == c(W) and plane(A, B) and plane(W, L)
    F = mul(A, inv(B))
    assert mul(W, F, inv(W)) == mul(W, inv(L))
    return components(orbs(F))


def matching(rows):
    assigned = {}

    def augment(j, seen):
        for x in rows[j]:
            if x in seen:
                continue
            seen.add(x)
            if x not in assigned or augment(assigned[x], seen):
                assigned[x] = j
                return True
        return False

    for j in range(len(rows)):
        assert augment(j, set())
    return {v: k for k, v in assigned.items()}


def scc(A, W, stats):
    both(A, W)
    n = len(A)
    X = components(orbs(A))
    Y = components(orbs(W))
    words = [tuple(X[i] for i in row) for row in orbs(W)]
    M = matching(words)
    q = len(M)
    G = {x: {x} for x in range(q)}
    for i in range(n):
        G[X[i]].add(M[Y[i]])
    for j, targets in G.items():
        for prior in G.values():
            if j in prior:
                prior.update(targets)
    rem = set(G)
    prefix = set()
    while rem:
        r = next(x for x in sorted(rem) if all(x not in G[y] or y in G[x] for y in rem))
        K = {x for x in rem if x in G[r] and r in G[x]}
        prefix.update(K)
        rem -= K
        keep = [i for i in range(n) if M[Y[i]] in prefix]
        assert all(X[i] in prefix for i in keep)
        both(returns(A, keep), returns(W, keep))
        assert sum(
            X[i] in prefix and M[Y[i]] not in prefix for i in range(n)
        ) == 2 * bool(rem)
        block = [i for i in keep if X[i] in K]
        a, w = returns(A, block), returns(W, block)
        both(a, w)
        stats["blocks"] += 1
        if len(K) == 1:
            assert len(block) in (1, 2, 3)
            continue
        t = 3 * len(K) - len(block)
        assert t in (1, 2)
        assert (
            sorted(map(len, orbs(a)))
            == sorted(map(len, orbs(w)))
            == [2] * t + [3] * (len(K) - t)
        )
        stats["type " + str(t)] += 1
        yield a, w
    stats["cubic"] += 1


def canonical(A, W):
    def read(start):
        slots = [start]
        key = {start: 0}
        for i in slots:
            for h in (A[i], W[i]):
                if h not in key:
                    key[h] = len(slots)
                    slots.append(h)
        assert len(slots) == len(A)
        return tuple((key[A[i]], key[W[i]]) for i in slots)

    return min(read(s) for s in range(len(A)))


def check_power(seq, stats, rng):
    A = [0]
    W = [0]
    last = 0
    for a, w in seq:
        h = len(A)
        A.extend(h + i for i in a)
        W.extend(h + i for i in w)
        x = next(h + i for i in range(len(w)) if i != w[i] and w[w[i]] == i)
        A[last] = len(A)
        last = len(A)
        A.append(0)
        W.append(W[x])
        W[x] = len(W) - 1
        both(A, W)
    f = tuple(rng.sample(range(len(A)), len(A)))
    A, W = (mul(f, p, inv(f)) for p in (A, W))
    o0 = next(i for i in range(len(A)) if W[i] == i)
    z = A[o0]
    ordered = []
    while z != o0:
        ordered.append(z)
        z = A[z]
    keep = sorted(set(range(len(A))) - {o0} - set(ordered))
    a, w = returns(A, keep), returns(W, keep)
    parts = orbs(a, w)
    Y = components(parts)
    assert len(parts) == len(seq)
    for slot, (u, v) in zip(ordered, seq, strict=True):
        part = parts[Y[keep.index(W[slot])]]
        assert canonical(returns(a, part), returns(w, part)) == canonical(u, v)
    stats["products"] += 1


def gauges(stats):
    # Join two order-two examples at a shared pinned name, then
    # extend each assignment by new words on arbitrary old letters.
    a, w = joined((2, 3, 0, 1), (3, 2, 1, 0), (1, 0, 3, 2))
    # Identify the anchor names, retaining a single pin.
    n = len(a) - 1
    p = a.index(n)
    A = list(a[:-1]) + [x + n for x in a[:-1]] + [a[n]]
    A[p] = n + a[n]
    W = list(w[:-1]) + [x + n for x in w[:-1]] + [2 * n]
    f = both(A, W)
    Z = components(orbs(a))
    rows = [tuple(Z[i] for i in row) for row in orbs(w)]
    vals = [
        tuple(g[Z[j]] for j in range(n))
        for g in product(SYM, repeat=c(a))
        if accepts(rows, g)
    ]
    assert len(vals) > 1
    d = inv(W)
    for left, right in product(vals, repeat=2):
        x = left + right + (SYM[0],)
        assert accepts(orbs(W), x)
        pot = {f[0]: SYM[0]}
        while len(pot) < len(set(f.values())):
            old = len(pot)
            for i in range(len(x)):
                h, k = f[d[i]], f[i]
                if h in pot:
                    pot[k] = mul(pot[h], x[i])
                if k in pot:
                    pot[h] = mul(pot[k], inv(x[i]))
            assert old < len(pot)
        assert all(x[i] == mul(inv(pot[f[d[i]]]), pot[f[i]]) for i in range(len(x)))
        for i in range(len(x)):
            # Inserting a new word (x_i y), with y a new singleton.
            h, k = pot[f[d[i]]], pot[f[i]]
            y = mul(inv(k), h)
            assert mul(x[i], y) == SYM[0]
            for z in SYM:
                assert mul(x[i], inv(k), z, h) == mul(inv(h), z, h)
        if any(mul(a0, b0) != mul(b0, a0) for a0 in left for b0 in right):
            stats["noncommuting"] += 1
        stats["gauges"] += 1
    assert stats["noncommuting"]


def main():
    stats = Counter()
    rng = Random(391)
    blocks = []
    for n in range(1, 6):
        t = tuple(range(1, n)) + (0,)
        done = set()
        for _ in range(100):
            A, B, C = (tuple(rng.sample(range(n), n)) for _ in range(3))
            if any(
                o(f, g) != 1 or not plane(f, g) for f, g in ((A, B), (B, C), (C, A))
            ):
                A, B = t, t
                if not plane(A, C):
                    continue
            a, w = joined(A, B, C)
            labels = components(orbs(a))
            for selected in combinations(orbs(w), c(a)):
                if not independent([tuple(labels[i] for i in row) for row in selected]):
                    continue
                keep = sorted(i for row in selected for i in row)
                key = returns(a, keep), returns(w, keep)
                if key not in done:
                    R = choose(*key, stats)
                    u, v = expand(*key, R)
                    blocks.extend(scc(u, v, stats))
                    done.add(key)
                if len(done) >= 20:
                    break
            if len(done) >= 20:
                break
    # Include a one-transposition square independently.
    blocks.append(((1, 0, 3, 4, 2), (2, 3, 0, 4, 1)))
    for _ in range(80):
        check_power(rng.choices(blocks, k=rng.randint(1, 5)), stats, rng)
    gauges(stats)
    print(stats)


if __name__ == "__main__":
    main()
