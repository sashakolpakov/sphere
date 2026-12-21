"""Check the permutation-module derivative and the difference group orbit restriction."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_relative_nilpotent_roots import det, native
from verify_residue_complements import inv, mul

stats = Counter()
rng = Random(187154)


def identity(n):
    return tuple(range(n))


def read(letter, roots):
    if isinstance(letter, tuple):
        return letter
    g = roots[abs(letter) - 1]
    return g if letter > 0 else inv(g)


def lifted(words, roots):
    n = len(roots[0])
    m = len(roots)
    assert len(words) == m
    A = [[0] * (n * m) for _ in range(n * m)]
    walks = [[0] * (n * m) for _ in range(n * m)]
    for j, w in enumerate(words):
        g = identity(n)
        for s in w:
            h = mul(g, read(s, roots))
            if isinstance(s, int):
                p = g if s > 0 else h
                for x, y in enumerate(p):
                    A[n * j + y][n * (abs(s) - 1) + x] += 1 if s > 0 else -1
            g = h
        if g != identity(n):
            return None
        for x in range(n):
            y = x
            for s in reversed(w):
                z = read(s, roots)[y]
                if isinstance(s, int):
                    walks[n * j + x][n * (abs(s) - 1) + (z if s > 0 else y)] += (
                        1 if s > 0 else -1
                    )
                y = z
            assert x == y
    assert A == walks
    stats["matrix comparisons"] += 1
    return A


def generate(gens, n):
    seen = {identity(n)}
    queue = list(seen)
    for x in queue:
        for g in gens:
            y = mul(x, g)
            if y not in seen:
                seen.add(y)
                queue.append(y)
    return seen


def compare(words, x, y):
    n = len(x[0])
    fixed = [s for w in words for s in w if isinstance(s, tuple)]
    L = generate(fixed + list(x) + list(y), n)
    D = generate(
        {mul(g, v, inv(u), inv(g)) for g in L for u, v in zip(x, y, strict=True)}, n
    )
    derived = generate({mul(s, t, inv(s), inv(t)) for s in D for t in D}, n)
    assert all({s[i] for s in D} == {s[i] for s in derived} for i in range(n))
    stats["different solutions"] += int(x != y)
    return len(D), len(derived)


def random_systems(G):
    n = len(G[0])
    for _ in range(80):
        x = tuple(rng.choice(G) for _ in range(2))
        words = []
        for i in (1, 2):
            triple = [i, -i, rng.choice((-1, 1)) * (3 - i)]
            rng.shuffle(triple)
            s, t, u = triple
            w = [s, rng.choice(G), t, rng.choice(G), u]
            w.append(inv(mul(*(read(a, x) for a in w))))
            words.append(w)
        M = lifted(words, x)
        assert M is not None
        if abs(det(M)) != 1:
            continue
        stats["unimodular systems"] += 1
        for y in product(G, repeat=2):
            if y == x or lifted(words, y) is None:
                continue
            compare(words, x, y)
            if n == 6:
                raise AssertionError("S3 acting regularly is solvable and semiregular")


def regular(G):
    return [tuple(G.index(mul(g, h)) for h in G) for g in G]


def compare_cubic_fibres():
    # Group equal coefficient pairs. The matrix need be invertible only at
    # the first root, even for the nonsingular orbit test.
    for n in (3, 4):
        G = list(permutations(range(n)))
        for Z in G:
            roots = {}
            for q in G:
                Y = mul(q, q, inv(Z), inv(q))
                roots.setdefault(Y, []).append(q)
            for Y, block in roots.items():
                if len(block) < 2:
                    continue
                words = [[1, 1, inv(Z), -1, inv(Y)]]
                for x in block:
                    if abs(det(lifted(words, (x,)))) == 1:
                        for y in block:
                            if y != x:
                                compare(words, (x,), (y,))


def subgroup_checks():
    # A nonnormal order-two stabilizer and a nonnilpotent subnormal stabilizer.
    S = list(permutations(range(3)))
    R = regular(S)
    swap = tuple((i + 6) % 12 for i in range(12))
    W = generate([g + tuple(range(6, 12)) for g in R] + [swap], 12)
    assert len(W) == 72
    for G, n in ((S, 3), (W, 12)):
        A = {g for g in G if g[0] == 0}
        comm = generate({mul(u, v, inv(u), inv(v)) for u in A for v in A}, n)
        if n == 12:
            assert len(A) == 6 and len(comm) == 3
            assert all(mul(g, x, inv(g)) in A for g in G if g[0] < 6 for x in A)
            assert len(A & {mul(swap, x, swap) for x in A}) == 1
        subs = {frozenset({identity(n)})}
        todo = [([identity(n)], next(iter(subs)))]
        for gens, K in todo:
            if len({k[0] for k in K}) == n:
                full = generate(list((A & K) | comm), n) == A
                assert full == (len(K) == len(G))
                stats["stabilizer comparisons"] += 1
            # Use one representative per right coset of K.
            rem = set(G) - K
            while rem:
                u = next(iter(rem))
                rem.difference_update(mul(k, u) for k in K)
                H = frozenset(generate(gens + [u], n))
                if H not in subs:
                    subs.add(H)
                    todo.append((gens + [u], H))


def flag_words():
    from verify_flag_kernel_refinement import cyclic

    for a in (2, 3, 5, 7):
        rec, tau, _ = cyclic(a)
        A = tuple((t + 1) % a for t in range(a))
        B = tuple((t - 2) % a for t in range(a))
        words = [[B, 1, identity(a), -1, A, 1]]
        M = lifted(words, (A,))
        assert abs(det(M)) == 1
        for i in range(a):
            x = 3 * i
            row = [0] * a
            for eps in (1, -1, 1):
                y = tau[x]
                row[(y if eps == 1 else x) // 3 - a] += eps
                x = rec.J[y]
            assert x == 3 * i and M[i] == row
        stats["flag systems"] += 1


def cubic():
    x = (1, 0, 3, 2)
    y = (0, 2, 3, 1)
    Y = (1, 2, 3, 0)
    Z = (2, 1, 0, 3)
    words = [[1, 1, inv(Z), -1, inv(Y)]]
    for q in (x, y):
        A = lifted(words, (q,))
        assert [[A[mul(q, q)[i]][q[j]] for j in range(4)] for i in range(4)] == native(
            q, Z
        )
        assert abs(det(A)) == (1 if q == x else 2)
    assert compare(words, (x,), (y,)) == (12, 4)


if __name__ == "__main__":
    cubic()
    subgroup_checks()
    flag_words()
    compare_cubic_fibres()
    G = list(permutations(range(3)))
    random_systems(G)
    random_systems(regular(G))
    assert stats["unimodular systems"] >= 20
    print(dict(stats))
