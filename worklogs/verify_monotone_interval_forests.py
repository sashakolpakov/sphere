"""Interval cuts, first returns, free potentials and fixed sites of the monotone test."""

from bisect import bisect_left
from collections import defaultdict
from itertools import product
from random import Random

from verify_commuting_tree_slope import ONE, S3, compose, word
from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def lift(a, i, n):
    t, j = divmod(i, len(a))
    return t * n + a[j]


def lower(cuts, x, n):
    k, i = divmod(x, n)
    return len(cuts) * k + bisect_left(cuts, i)


def minimum(s):
    return min(i - v for i, v in enumerate(s))


def marker(g, s):
    n = len(g)
    assert minimum(s) >= 0 and sorted(s) == s and s[-1] <= s[0] + n
    h = mul(g, tuple((i - 1) % n for i in range(n)))
    at = defaultdict(list)
    for i, x in enumerate(s):
        t, j = divmod(x, n)
        at[j].append(i - t * n)
    blocks = [
        [a % n for j in seq for a in sorted(at[j], reverse=True)] for seq in parts(h)
    ]
    if not all(blocks):
        return h, None
    return h, perm(n, *blocks)


def test(g, s):
    h, t = marker(g, s)
    return (
        t is not None
        and transitive(g, t)
        and cycles(g) + cycles(h) + cycles(mul(g, t)) == len(g) + 2
    )


def full_rank(g, s):
    n = len(g)
    w = []
    for i, x in enumerate(s):
        z = 0
        for j in range(x, i):
            z ^= 1 << (j % n)
        w.append(z)
    pivots = {}
    for i in range(n):
        z = w[i] ^ (1 << i) ^ w[g[i]]
        while z:
            k = z.bit_length()
            if k not in pivots:
                pivots[k] = z
                break
            z ^= pivots[k]
    return len(pivots) == n


def intervals(y, s):
    return [word(y[j % len(y)] for j in range(x, i)) for i, x in enumerate(s)]


def solutions(g, s):
    blocks = parts(g)
    n = len(g)
    for row in product(S3, repeat=n - len(blocks)):
        it = iter(row)
        y = [ONE] * n
        for seq in blocks:
            for i in seq[:-1]:
                y[i] = next(it)
            y[seq[-1]] = inv(word(y[i] for i in seq[:-1]))
        w = intervals(y, s)
        if all(compose(w[i], y[i]) == w[j] for i, j in enumerate(g)):
            yield tuple(y)


def returns(g, cuts):
    out = []
    seen = set()
    for i in cuts:
        j = i
        while True:
            assert j not in seen
            seen.add(j)
            j = g[j]
            if j in cuts:
                out.append(cuts.index(j))
                break
    assert len(seen) == len(g)
    return tuple(out)


def extended(g, cuts, m):
    a = list(range(m))
    for i, j in enumerate(g):
        a[cuts[i]] = cuts[j]
    return tuple(a)


def paths(r, s, cuts, groups=False):
    m, b = len(r), len(cuts)
    atoms = [
        [i % m for i in range(x, lift(cuts, a + 1, m))] for a, x in enumerate(cuts)
    ]
    t = perm(m, *atoms)
    f = mul(r, inv(t))
    g = returns(f, cuts)
    tau = [lower(cuts, s[x], m) for x in cuts]
    assert all(lift(cuts, tau[a], m) == s[x] for a, x in enumerate(cuts))
    for a, seq in enumerate(atoms):
        assert all(lift(s, cuts[a] + j, m) == s[cuts[a]] for j in range(len(seq)))
    h, k = marker(r, s)
    d, beta = marker(g, tau)
    assert returns(h, cuts) == d
    assert (k is None) == (beta is None)
    if k is not None:
        assert k == mul(inv(t), extended(beta, cuts, m))
        assert returns(mul(r, k), cuts) == mul(g, beta)
    if groups:
        original = set(solutions(r, s))
        short = set(solutions(g, tau))
        images = {tuple(word(y[i] for i in seq) for seq in atoms) for y in original}
        assert images == short and len(images) == len(original)
        for z in short:
            w = intervals(z, tau)
            before = [None] * m
            for a, i in enumerate(cuts):
                value = compose(w[a], z[a])
                j = i
                while True:
                    j = f[j]
                    assert before[j] is None
                    before[j] = value
                    if j in cuts:
                        assert value == w[cuts.index(j)]
                        break
            y = tuple(compose(inv(before[i]), before[r[i]]) for i in range(m))
            assert y in original
            assert [word(y[i] for i in seq) for seq in atoms] == list(z)
    if full_rank(r, s):
        assert k and transitive(g, beta)
        assert full_rank(g, tau)
        if test(r, s):
            assert test(g, tau)
            assert cycles(g) == b - m // 2
            assert len(parts(r, t)) == b - m // 2
    return g, tau


def expand(g, tau):
    n = len(g)
    seqs = parts(g)
    assert all(len(seq) > 1 for seq in seqs)
    first = {seq[0] for seq in seqs}
    last = {seq[-1] for seq in seqs}
    cuts = []
    m = 0
    for i in range(n):
        cuts.append(m)
        m += int(i not in first) + int(i not in last)
    edges = [
        (cuts[i] + int(i not in first), cuts[g[i]]) for i in range(n) if i not in last
    ]
    r = perm(m, *edges)
    s = [
        lift(cuts, tau[a], m)
        for a, x in enumerate(cuts)
        for _ in range(x, lift(cuts, a + 1, m))
    ]
    assert minimum(s) <= 2 * minimum(tau)
    assert paths(r, s, cuts, m <= 4) == (g, tau)
    assert test(g, tau) == test(r, s)
    assert full_rank(g, tau) == full_rank(r, s)


def suppress(g, s):
    n = len(g)
    j = [i for i in range(n) if g[i] != i]
    if not j:
        return
    h = tuple(j.index(g[i]) for i in j)
    t = [lower(j, s[i], n) for i in j]
    assert minimum(t) <= minimum(s) + n
    assert full_rank(h, t) == full_rank(g, s)
    if test(g, s):
        assert test(h, t)
        assert returns(marker(g, s)[1], j) == marker(h, t)[1]
    if n <= 5:
        assert {tuple(y[i] for i in j) for y in solutions(g, s)} == set(solutions(h, t))
    expand(h, t)


def main():
    rng = Random(4074)
    for n in range(2, 10):
        for _ in range(20):
            s = sorted(rng.choices(range(n), k=n))
            d = rng.choice([0, 1, 2 * n + 1])
            s = [v + minimum(s) - d for v in s]
            g = tuple(rng.sample(range(n), n))
            suppress(g, s)
            if n % 2:
                continue
            a = rng.sample(range(n), n)
            r = perm(n, *zip(a[::2], a[1::2], strict=True))
            changes = {i for i, x in enumerate(s) if x > lift(s, i - 1, n)}
            cuts = sorted(changes | {x % n for x in s})
            if marker(r, s)[1] is not None:
                paths(r, s, cuts, n <= 4)
                if cycles(marker(r, s)[0]) == 1 and test(r, s):
                    assert len(changes) >= n // 2 + 1
    suppress((0, 2, 1, 3), [0, 0, 2, 3])
    paths((2, 3, 0, 1), [0, 0, 2, 3], [0, 2, 3], True)
    print(
        "Atoms, lifted origins, noncommuting potentials, path expansion and suppression verified."
    )


if __name__ == "__main__":
    main()
