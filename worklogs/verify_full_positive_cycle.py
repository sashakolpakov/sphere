"""Whole paired edges, first returns, ordered splits and positive cycles."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_residue_complements import cycles
from verify_two_hub_rotations import c, cyc, inv, mul, o


def table(h, A, B):
    p = mul(inv(A), h, A)
    K = mul(inv(B), A)
    return p, K, mul(p, h, K)


def first_return(P, n):
    out = []
    for i in range(n):
        x = P[i]
        while x >= n:
            x = P[x]
        out.append(x)
    return tuple(out)


def words(A, h, n):
    ans = Counter()
    for z in cycles(A):
        w = tuple(min(i, h[i]) for i in z if i < n)
        if w:
            ans[min(w[j:] + w[:j] for j in range(len(w)))] += 1
    return ans


def edge_list(h, A, rng):
    back = inv(A)
    for i, j in (z for z in cycles(h) if len(z) == 2):
        a, b = (i, j) if rng.randrange(2) else (j, i)
        yield (a, b), (back[a], back[b])


def tree(K, pairs, rng):
    parts = {i: t for t, z in enumerate(cycles(K)) for i in z}
    edges = [(k, side, e) for k, q in enumerate(pairs) for side, e in enumerate(q)]
    rng.shuffle(edges)
    use = set()
    for k, side, (a, b) in edges:
        x, y = parts[a], parts[b]
        if x != y:
            use.add((k, side))
            parts = {i: x if j == y else j for i, j in parts.items()}
    assert len(use) == c(K) - 1 and len(set(parts.values())) == 1
    return use


def extend(h, A, B, K, L, pairs, use):
    hx, Ax, Bx, Kx, Lx = map(list, (h, A, B, K, L))
    back = inv(B)
    selected = []
    for k, ((a, b), (x, y)) in enumerate(pairs):
        take, other = (k, 0) in use, (k, 1) in use
        if take:
            selected.append((a, b))
        if take == other:
            continue
        z, w = len(hx), len(hx) + 1
        hx.extend([w, z])
        if other:
            selected.append((z, w))
        Ax.extend([a, b])
        Ax[x], Ax[y] = z, w
        Bx.extend([a, w])
        Bx[back[a]] = z
        for obj in (Kx, Lx):
            obj.extend([z, obj[y]])
            obj[y] = w
    hx, Ax, Bx, Kx, Lx = map(tuple, (hx, Ax, Bx, Kx, Lx))
    px, k, ell = table(hx, Ax, Bx)
    assert (k, ell) == (Kx, Lx)
    assert c(k) + c(ell) == 2 * (len(hx) - c(hx)) + 2 and o(hx, px, k) == 1
    assert 2 * len(selected) == c(k) - 1
    F = cyc(len(hx), *selected)
    P = mul(inv(Ax), F, Ax)
    assert o(F, P, k) == 1
    return hx, Ax, Bx, F, P


def split_test(h, p, D, rng):
    Q = D
    for T in (h, p):
        pairs = [z for z in cycles(T) if len(z) == 2]
        rng.shuffle(pairs)
        for i, j in pairs:
            U = mul(cyc(len(D), (i, j)), Q)
            assert c(U) == c(Q) + 1
            Q = U
    assert Q == mul(p, h, D)


def check(h, A, B, rng, stats):
    p, K, L = table(h, A, B)
    n = len(h)
    if c(K) + c(L) != 2 * (n - c(h)) + 2 or o(p, h, K) != 1:
        return
    pairs = list(edge_list(h, A, rng))
    use = tree(K, pairs, rng)
    hx, Ax, Bx, F, P = extend(h, A, B, K, L, pairs, use)
    px, k, ell = table(hx, Ax, Bx)
    m = len(hx)
    assert m <= 2 * n and max(map(len, cycles(Ax) + cycles(Bx))) <= 6
    assert all(Bx[w] == w and hx[w] == w - 1 for w in range(n + 1, m, 2))
    for before, after in ((A, Ax), (B, Bx)):
        assert words(before, h, n) == words(after, hx, n)
    D = mul(F, k, P)
    B0 = mul(Ax, inv(D))
    assert c(D) == 1 and B0 == mul(F, Bx, F)
    assert words(Bx, hx, m) == words(B0, hx, m)
    assert mul(P, k, P) == mul(P, F, D)
    assert mul(P, ell, P) == mul(px, P, hx, F, D)
    for H, J in ((F, P), (mul(hx, F), mul(px, P))):
        assert mul(Ax, J, inv(Ax)) == H
        split_test(H, J, D, rng)
    assert hx[:n] == h
    assert first_return(Ax, n) == A
    assert first_return(mul(F, B0, F), n) == B
    stats["trees"] += 1
    stats["singleton"] += int(any(h[i] == i for i in range(n)))
    stats["insertions"] += (m - n) // 2
    stats["all_pairs_split"] += int(m == 2 * n)
    stats["six"] += int(any(len(z) == 6 for z in cycles(Ax) + cycles(Bx)))


def random_short(n, rng):
    names = rng.sample(range(n), n)
    parts = []
    while names:
        k = rng.randint(1, min(3, len(names)))
        parts.append(names[:k])
        names = names[k:]
    return cyc(n, *parts)


def main():
    rng = Random(65234)
    stats = Counter()
    for n in (2, 4):
        h = tuple(i ^ 1 for i in range(n))
        ok = [x for x in permutations(range(n)) if max(map(len, cycles(x))) <= 3]
        for A, B in product(ok, repeat=2):
            check(h, A, B, rng, stats)
    for n in (3, 5, 7):
        h = tuple(i ^ 1 for i in range(n - 1)) + (n - 1,)
        for _ in range(300):
            check(h, random_short(n, rng), random_short(n, rng), rng, stats)
    for n in (6, 8, 10, 12):
        h = tuple(i ^ 1 for i in range(n))
        for _ in range(1400):
            check(h, random_short(n, rng), random_short(n, rng), rng, stats)
    for n in (8, 16, 32, 64, 128):
        h = tuple(i ^ 1 for i in range(n))
        t = cyc(n, *((i, i + 1) for i in range(1, n - 1, 2)))
        for _ in range(5):
            for B in (t, tuple(range(n))):
                check(h, t, B, rng, stats)
    assert all(stats[k] for k in ("insertions", "all_pairs_split", "six", "singleton"))
    print("Full numerical cycle", stats)


if __name__ == "__main__":
    main()
