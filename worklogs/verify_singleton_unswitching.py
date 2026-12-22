"""Reverse switches one at a time, checking the projected binary return spaces."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_binary_four_return_rank import rank
from verify_residue_complements import cycles
from verify_switched_power_tree import component_count, prefix
from verify_two_hub_rotations import c, inv, mul, orbs


def graph(t, q, p, r):
    E = cycles(p)
    m = len(E)
    idx = {i: j for j, z in enumerate(E) for i in z}
    a, b = orbs(t, p), orbs(q, p)
    x = {i: j for j, z in enumerate(a) for i in z}
    y = {i: j for j, z in enumerate(b, len(a)) for i in z}
    assert len(a) + len(b) == m + 1
    H = [(x[z[0]], y[r[z[0]]]) for z in E]
    h = component_count(m + 1, H)
    u = mul(inv(r), q, r)
    K = mul(inv(t), u)
    rows = []
    for walk in cycles(K):
        row = 0
        for i in walk:
            row ^= (1 << idx[i]) ^ (1 << idx[u[i]])
        rows.append(row)
    return h, K, rows, idx


def check(q, r, p, stats):
    n = len(q)
    S = tuple(range(1, n)) + (0,)
    if not prefix(mul(q, inv(p)), S):
        return
    t = mul(inv(S), q)
    h, K, rows, idx = graph(t, q, p, r)
    if rank(rows) != c(p) - c(r):
        return
    assert h == 1 + rank(rows)
    s = tuple(i if p[i] != i else r[i] for i in range(n))
    a = tuple(i if p[i] == i else r[i] for i in range(n))
    assert mul(a, s) == r
    initial = c(K)
    if n == c(s):
        return
    stats["passes"] += 1
    stats["mixed"] += c(p) < n
    stats["multi"] += c(s) < n - 1
    for i in range(n):
        if r[i] == i or p[i] != i:
            continue
        j = inv(r)[i]
        mask = (1 << idx[i]) | (1 << idx[j])
        v = list(r)
        v[i], v[j] = v[j], v[i]
        r = tuple(v)
        g, L, new, _ = graph(t, q, p, r)
        assert g == h - 1 and c(L) == c(K) - 2
        assert rank(new) == g - 1
        assert rank(rows + new) == rank(rows)
        assert all((x & mask).bit_count() != 1 for x in new)
        h, K, rows = g, L, new
        stats["steps"] += 1
    assert r == a and initial == c(K) + 2 * (n - c(s))
    assert n - c(K) == 2 * n - c(s) - c(mul(s, K))
    stats["several_cycles"] += c(K) > 1


def main():
    rng = Random(30066000)
    stats = Counter()
    for n in range(3, 8):
        S = tuple(range(1, n)) + (0,)
        choices = [q for q in permutations(range(n)) if prefix(q, S)]
        for _ in range(5500):
            q = rng.choice(choices)
            r = tuple(rng.sample(range(n), n))
            p = list(range(n))
            for z in cycles(r):
                k = rng.choice(
                    [1, len(z), *[d for d in range(1, len(z) + 1) if len(z) % d == 0]]
                )
                for j, i in enumerate(z):
                    p[i] = z[(j + k) % len(z)]
            check(q, r, tuple(p), stats)
    print("Singleton switches", stats)
    assert stats["mixed"] and stats["multi"] and stats["several_cycles"]


if __name__ == "__main__":
    main()
