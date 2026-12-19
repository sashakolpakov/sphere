"""Verify the repeated matching test through the nine comparisons."""

from collections import Counter
from random import Random

from verify_cube_identifications import prefix
from verify_positive_tree_branch_extension import (
    cycles,
    cyclic_word,
    invert_word,
    word_rows,
)
from verify_positive_tree_branch_extension import inverse as iv
from verify_positive_tree_branch_extension import product as mul
from verify_twisted_square_cycles import shorten


def components(*perms):
    names = {}
    for j in range(len(perms[0])):
        if j in names:
            continue
        names[j] = j
        queue = [j]
        for i in queue:
            for p in perms:
                if p[i] not in names:
                    names[p[i]] = j
                    queue.append(p[i])
    return [names[i] for i in range(len(names))]


def slots(m, d):
    k = 2 * d + 1
    n = k * m
    order = [
        k * i + r
        for i in range(m)
        for r in [*range(2 * d, -1, -2), *range(1, 2 * d, 2)]
    ]
    s = list(range(n))
    for a, b in zip(order, order[1:] + order[:1]):
        s[a] = b
    return tuple(s)


def action(pi, d, alpha):
    m = len(pi)
    k = 2 * d + 1
    n = k * m
    s = slots(m, d)
    assert prefix(alpha, iv(s))
    K, H, J = [list(range(2 * n)) for _ in range(3)]
    a, b, V = [list(range(n)) for _ in range(3)]
    w = [0] * (2 * n)
    inp, out = {}, {}
    for i, j in enumerate(pi):
        for r in range(k):
            u = k * i + r
            inp[u] = out[u] = 2 * i + r % 2
            if r == k - 1:
                inp[u] = 2 * ((i - 1) % m) + 1
            if r < k - 1:
                P = K if r % 2 == 0 else H
                for x, y in [(u, n + u + 1), (u + 1, n + u)]:
                    P[x], P[y] = y, x
            x = u + n * (r % 2)
            y = j * k + r + n * (1 - r % 2)
            J[x], J[y] = y, x
            w[x], w[y] = i + 1, -1 - i
            if r == k - 1:
                V[u] = ((j + 1) % m) * k + r
            elif r % 2 == 0:
                t = j * k + r + 1
                V[u], V[t] = t, u
    for u in range(n):
        a[u] = K[u] - n if K[u] != u else (u - k) % n
        b[u] = H[u] - n if H[u] != u else u
    assert mul(iv(a), b) == s
    l = mul(alpha, iv(a))
    L = [n + x for x in iv(l)] + list(l)
    parent = list(range(2 * m))
    for i, v in enumerate(alpha):
        x, y = parent[inp[i]], parent[out[v]]
        parent = [y if j == x else j for j in parent]
    assert len(set(parent)) == len(set(components(K, H, L)))
    if len(set(parent)) != 1:
        return None
    assert len(set(components(K, H))) == 2 * m
    count = 0
    I = tuple(range(2 * n))
    for P in (K, H, L, J):
        assert mul(P, P) == I
    for P in (K, H):
        assert mul(P, J) == mul(J, P)
        count += sum(1 for row in cycles(mul(L, P)) if all(i < n for i in row))
    assert count == n + 1 - 2 * m
    alphabet = [(i,) for i in w]
    for p in (J, mul(K, J), mul(H, J)):
        assert not word_rows(p, alphabet)
    f = mul(alpha, V)
    assert f == mul(L, J)[:n]
    rows = word_rows(f, alphabet[:n])
    assert word_rows(mul(L, J), alphabet) == rows + Counter(
        {cyclic_word(invert_word(r)): c for r, c in rows.items()}
    )
    return rows


def unequal(pi, d):
    m = len(pi)
    inv = iv(pi)
    E, a, b = 0, 1, 2
    entries = []
    for i in range(m):
        entries.append((E, i, 0))
        entries.extend((a, i, j) for j in range(d[i], 0, -1))
        entries.extend((b, i, j) for j in range(1, 1 + d[inv[i]]))
    n = len(entries)
    P = list(range(n))
    w = []
    for u, (r, i, j) in enumerate(entries):
        w.append((i + 1,) if r != b else (-1 - inv[i],))
        if r == E:
            P[u] = entries.index((E, (pi[i] + 1) % m, 0))
        if r == a:
            h = entries.index((b, pi[i], j))
            P[u], P[h] = h, u
    S = tuple(range(1, n)) + (0,)
    Q = mul(iv(S), P)
    g = [(i + 1,) for i in range(m)]
    assert word_rows(P, w) == word_rows([(x + 1) % m for x in pi], g)
    assert word_rows(Q, w) == word_rows(pi, g)
    return S, P, w


def rank_two(rows, w):
    basis = {}
    for r in rows:
        v = 0
        for i in r:
            v ^= 1 << (abs(w[i][0]) - 1)
        while v:
            k = v.bit_length()
            if k not in basis:
                basis[k] = v
                break
            v ^= basis[k]
    return len(basis)


def two_prefixes(pi, d, rng):
    S, P, w = unequal(pi, d)
    Q = mul(iv(S), P)
    rows = cycles(P) + cycles(Q)
    r = rank_two(rows, w)
    g = (len(pi) - r) // 2
    assert 2 * g == len(S) + 1 - len(rows)
    for _ in range(8):
        a = shorten(iv(S), rng)
        assert rank_two(rows + cycles(mul(a, P)), w) <= r + g


if __name__ == "__main__":
    rng = Random(93)
    for d in [1, 2, 3, 5]:
        for m in [1, 2, 4, 7, 12]:
            s = slots(m, d)
            p = list(range(len(s)))
            for i in range(m):
                for j in range(d):
                    u = i * (2 * d + 1) + 2 * j
                    p[u], p[u + 1] = u + 1, u
            pi = rng.sample(range(m), m)
            two_prefixes(pi, [rng.randrange(4) for _ in range(m)], rng)
            assert action(pi, d, tuple(p)) is not None
            for _ in range(18):
                a = shorten(iv(s), rng)
                action(pi, d, a)
    print(
        "Verified both orientations of the last return, the comparison labels and the coefficient graph."
    )
