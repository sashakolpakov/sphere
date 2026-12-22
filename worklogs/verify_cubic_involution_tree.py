"""Two cubic generators, one involution and a prescribed tree of cosets."""

from itertools import permutations, product
from random import Random

from verify_free_cubic_trees import labels
from verify_residue_complements import cycles, inv, mul
from verify_short_cut_cycles import direct, sample, transversal
from verify_three_letter_square_root import c, orbits
from verify_two_cut_doubling import first_return, swap


def returns(x, r, l):
    """Edge lists for free mother returns on right cosets, in traversal order."""
    size = len(x)
    moves = (r, x, l)
    paths = []
    for word in ((1,), (2,), (3,), (1, -2), (1, 3, -2, -3)):
        words = []
        for i in range(size):
            row = []
            for s in word:
                p = moves[abs(s) - 1]
                if s < 0:
                    i = inv(p)[i]
                row.append((abs(s) - 1) * size + i)
                if s > 0:
                    i = p[i]
            words.append((i, row))
        for orbit in cycles(tuple(j for j, _ in words)):
            paths.append([j for i in orbit for j in words[i][1]])
    return paths


def defect(cols, rows):
    pivots = {}
    for row in rows:
        a = 0
        for j in row:
            a ^= 1 << j
        while a:
            k = a.bit_length()
            if k not in pivots:
                pivots[k] = a
                break
            a ^= pivots[k]
    return cols - len(pivots)


def check(x, k, o, omitted, small=False):
    m = len(x)
    n = m // 3
    assert all(k[i] not in omitted for i in omitted)
    p = first_return(k, omitted)
    l = mul(k, inv(p))
    r = mul(p, x, inv(p))
    assert mul(l, l) == tuple(range(m))
    assert {l[i] for i in omitted} == {k[i] for i in omitted}
    assert c(l) == 2 * n + 1 and c(r) == c(x) == n + 1
    assert len(orbits(x, r)) == 1 and c(mul(r, inv(x))) == n + 1
    assert c(k) == n + 1 and mul(l, r, l) == mul(k, x, inv(k))
    h = labels(k)
    assert h[o] == h[p[o]]
    triples = []
    for s in omitted:
        a, b = x[s], x[x[s]]
        assert x[b] == s and r[s] == p[a] and r[p[a]] == p[b]
        assert h[s] == h[l[s]]
        triples.append((h[l[s]], h[a], h[b]))
    rank_gap = defect(n + 1, triples + [(h[o],)])
    d = labels(l)
    words = [[d[i] for i in row] for g in (x, r) for row in cycles(g)]
    assert rank_gap == defect(2 * n + 1, words)
    connected = len(orbits(x, mul(l, r, l))) == 1
    assert rank_gap or connected
    equal = c(mul(k, x, inv(k), inv(x))) == n + 1
    if not small:
        assert rank_gap == 0 and equal
    if m <= 37:
        # Raw cycle space has dimension 3m-(m-1).
        gap = defect(2 * m + 1, returns(x, r, l))
        if connected and equal:
            assert gap == rank_gap
        if connected and not equal:
            assert gap > 0
    if small:
        # All noncommutative assignments into S3, using independent L letters.
        identity = (0, 1, 2)
        group = list(permutations(identity))

        def same(z):
            return all(mul(identity, *(z[j] for j in row)) == identity for row in words)

        solutions = set()
        for z in product(group, repeat=c(l)):
            if same(z):
                assert all(z[d[i]] == z[d[p[i]]] for i in range(m))
                solutions.add(tuple(z[d[i]] for i in range(m)))
        expected = set()
        for z in product(group, repeat=n + 1):
            if z[h[o]] == identity and all(
                mul(z[w], z[u], z[v]) == identity for w, u, v in triples
            ):
                expected.add(tuple(z[h[i]] for i in range(m)))
        assert solutions == expected
    return connected, equal, rank_gap == 0


def balanced(q, rng):
    a, b, pi = sample(q, rng)
    n = 2 * q
    s = rng.randrange(n)
    m = 3 * n
    x = tuple((i + n) % m for i in range(m)) + (m,)
    k0 = mul(swap(m, s, n + s), direct(a, b, pi))
    selected = transversal(k0, pi, rng)
    tree = selected | {s}
    j = tuple((i + n) % (2 * n) if i % n in tree else i for i in range(2 * n))
    (order,) = cycles(mul(direct(a, inv(b)), j))
    slots = [i for i in order if i % n not in tree]
    skip = slots[int(k0[s] in slots[::2]) :: 2]
    omitted = {2 * n + i for i in selected} | {s} | set(skip)
    k = mul(swap(m + 1, m, s), k0 + (m,))
    check(x, k, m, omitted)
    # Recover the three original permutations after arbitrary renaming.
    u = tuple(rng.sample(range(m + 1), m + 1))
    x1 = mul(u, x, inv(u))
    k1 = mul(u, k, inv(u))
    (o,) = [i for i in range(m + 1) if x1[i] == i]
    raw = mul(swap(m + 1, u[s], u[n + s]), swap(m + 1, o, u[s]), k1)
    origin = {u[s]: s}
    queue = [u[s]]
    for i in queue:
        for step, action in ((raw, a), (mul(inv(x1), raw, x1), b)):
            if step[i] not in origin:
                origin[step[i]] = action[origin[i]]
                queue.append(step[i])
            assert origin[step[i]] == action[origin[i]]
    assert len(origin) == n
    assert all(origin[x1[raw[inv(x1)[i]]]] == pi[j] for i, j in origin.items())


def main():
    rng = Random(3745)
    for q in (1, 2, 3, 4, 5, 6, 7, 12, 24, 49):
        for _ in range(7):
            balanced(q, rng)
    print("70 inverse checks, including raw Schreier rank through 37 cosets")
    flags = set()
    for direction in product((0, 1), repeat=2):
        x = list(range(7))
        for e, (a, b) in enumerate(((2, 3), (4, 5))):
            if direction[e]:
                a, b = b, a
            x[e], x[a], x[b] = a, b, e
        x = tuple(x)
        p = (0, 1, 6, 4, 3, 5, 2)
        for i, j in ((2, 4), (3, 2), (4, 5), (6, 5), (2, 6)):
            k = mul(swap(7, 0, i), swap(7, 1, j), p)
            flags.add(check(x, k, 6, {0, 1}, True))
    assert (True, True, True) in flags
    print(
        "20 S3 comparisons, observed (connected, cycle equality, binary pass)",
        sorted(flags),
    )


if __name__ == "__main__":
    main()
