"""Compare the two graphs, all tree erasures and cyclic kernel lifts."""

from collections import Counter
from itertools import combinations, permutations, product
from random import Random

from verify_extra_word_ranks import c, inv, mul, orbits, rank
from verify_three_bank_positive_conjugator import MUL, pure

# For n <= 4 each column has 1-norm at most 8 and there are at most
# four columns. This prime is larger than every minor by Hadamard.
PRIME = 1000003


def ids(parts):
    return {i: j for j, part in enumerate(parts) for i in part}


def forest(vertices, edges):
    comp = list(range(vertices))
    tree = []
    for i, (x, y) in enumerate(edges):
        a, b = comp[x], comp[y]
        if a != b:
            tree.append(i)
            comp = [a if v == b else v for v in comp]
    return tree


def directed(p, q, e):
    left = orbits(p, q)
    right = orbits(p, mul(e, q, inv(e)))
    ell, r = ids(left), ids(right)
    l = len(left)
    edges = [(l + r[i], ell[i]) for i in range(len(p))]
    edges += [(ell[i], l + r[e[i]]) for i in range(len(p))]
    rows = orbits(p) + orbits(q)
    for j, w in enumerate(rows):
        k = 0 if j < c(p) else len(p)
        assert len({edges[k + i] for i in w}) == 1
    es = [edges[(0 if j < c(p) else len(p)) + w[0]] for j, w in enumerate(rows)]
    tree = forest(l + len(right), es)
    assert len(tree) == l + len(right) - 1
    return tree, l, len(right)


def compare_words(p, q, e, tree, rows, cycles, s, stats):
    pos, neg = ids(orbits(q)), ids(orbits(p))
    n = len(p)
    directed_count = 0
    for vals in product(range(6), repeat=s):
        it = iter(vals)
        g = [0 if i in tree else next(it) for i in range(len(rows))]
        t = tuple(MUL[g[c(p) + pos[i]]][g[neg[e[i]]]] for i in range(n))
        if pure(t, cycles):
            directed_count += 1
    colors = ids(cycles)
    sol = []
    for w in product(range(6), repeat=len(cycles)):
        if pure([w[colors[i]] for i in range(n)], rows):
            sol.append(w)
            if any(MUL[i][j] != MUL[j][i] for i in w for j in w):
                stats["noncommuting"] += 1
    assert len(sol) == directed_count * 6 ** (len(cycles) - s)
    stats["S3"] += 1
    return directed_count, sol


def check(p, q, e, stats, rng):
    if len(orbits(p, q, e)) != 1:
        return
    n = len(p)
    tree, l, r = directed(p, q, e)
    rows = orbits(p) + orbits(q)
    cycles = orbits(e)
    v = len(rows)
    s = v - l - r + 1
    b = len(cycles)
    mat = [[len(set(w) & set(z)) for z in cycles] for w in rows]
    rational = rank(mat, PRIME)
    assert rational <= s
    u = mul(p, inv(q))
    z = mul(p, e, inv(q), inv(e))
    plane = c(u) + v == n + 2 * l and c(z) + v == n + 2 * r
    if rational == b:
        assert 2 * b + c(u) + c(z) <= 2 * n + 2
        assert (2 * b + c(u) + c(z) == 2 * n + 2) == (plane and b == s)
    if not plane:
        return
    I = range(n)
    J = p + tuple(n + i for i in inv(q))
    A = tuple(range(n, 2 * n)) + tuple(I)
    D = tuple(n + i for i in inv(e)) + e
    U, W = mul(J, A), mul(J, D)
    parts = orbits(U, W)
    a = len(parts)
    assert c(U) == c(u) and c(W) == c(z) and c(mul(inv(U), W)) == 2 * b
    assert a >= b - s + 1 and b - rational >= a - 1
    idx = ids(parts)
    colors = ids(cycles)
    links = [(idx[w[0]], idx[n + w[0]]) for w in cycles]
    assert all(links[colors[i]] == (idx[i], idx[n + i]) for i in I)
    assert len(forest(a, links)) == a - 1
    if rational != s:
        return
    assert a == b - s + 1
    stats["full"] += 1
    stats["disconnected"] += int(l + r > 2)
    stats["even torsion"] += int(rank(mat, 2) < s)
    sample = n <= 3 or rng.randrange(25) == 0
    if sample:
        count, values = compare_words(p, q, e, tree, rows, cycles, s, stats)
    for t in combinations(range(b), a - 1):
        is_tree = len(forest(a, [links[i] for i in t])) == a - 1
        retained = [[w[i] for i in range(b) if i not in t] for w in mat]
        assert is_tree == (rank(retained, PRIME) == s)
        if is_tree:
            stats["trees"] += 1
            stats["proper"] += bool(t)
            if sample:
                assert sum(all(w[i] == 0 for i in t) for w in values) == count


def shifts(k, h):
    p = tuple(((i + 1) % k) * h + j for i in range(k) for j in range(h))
    e = tuple(((i + 1) % k) * h + (j + 1) % h for i in range(k) for j in range(h))
    return p, e


def walks(p, e):
    return p, p, e, mul(inv(p), p), mul(inv(e), inv(p), e, p)


def lift(k, h, stats):
    p, e = shifts(k, h)
    t, l, r = directed(p, p, e)
    assert l == r == h and len(t) == 2 * h - 1
    assert c(e) == h and len(orbits(p, e)) == 1
    assert all(len(set(x) & set(y)) == k // h for x in orbits(p) for y in orbits(e))
    P, E = shifts(k, k)
    proj = [i * h + j % h for i in range(k) for j in range(k)]
    assert len(orbits(P, E)) == 1
    for f, F in zip(walks(p, e), walks(P, E), strict=True):
        assert all(proj[F[i]] == f[proj[i]] for i in range(k * k))
        assert c(F) == c(f) * (k // h)
    stats["cyclic lifts"] += 1


def main():
    rng, stats = Random(523), Counter()
    for n in range(1, 5):
        for p, q, e in product(permutations(range(n)), repeat=3):
            check(p, q, e, stats, rng)
    for k in range(1, 17):
        for h in range(1, k + 1):
            if k % h == 0:
                lift(k, h, stats)
    assert stats["disconnected"] and stats["even torsion"] and stats["proper"]
    print(dict(stats))


if __name__ == "__main__":
    main()
