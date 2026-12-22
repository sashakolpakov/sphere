"""Check prism product rank, direct four matchings and reduction to four layers."""

from collections import Counter
from itertools import combinations, product
from random import Random

from verify_matching_layers_in_the_prism import combine, layer_test, local, prefix
from verify_prism_windows import indices, nullity
from verify_three_letter_square_root import c, inv, mul, orbits


def product_test(s):
    b, h = len(s), len(s[0])
    assert len(orbits(*s)) == 1
    lam = [tuple(range(h))]
    words = [[] for _ in range(h)]
    layers, cycles = [], []
    for i, f in enumerate(s):
        g = s[(i + 1) % b]
        o = len(orbits(f, g))
        assert c(f) + c(g) + c(mul(f, g)) == h + 2 * o
        layers.append(o)
        for block in orbits(f):
            for j in block:
                words[j].append(len(cycles))
            cycles.append(block)
        lam.append(mul(lam[-1], f))
    phi = lam[-1]
    second = [
        [words[inv(lam[i])[y]][i] for y in w for i in range(b)]
        for w in orbits(inv(phi))
    ]
    E, O = len(cycles), sum(layers)
    dim = nullity(E, words + second) - O + 1
    j = nullity(h, cycles)
    U = [mul(s[i], s[i + 1]) for i in range(0, b, 2)]
    V = [mul(s[0], s[i], s[(i + 1) % b], inv(s[0])) for i in range(1, b, 2)]
    assert mul(*U) == mul(*V) == phi
    a, z, r = (len(orbits(*w)) for w in (U, V, U + V))
    for block in orbits(*(U + V)):
        f = [int(i in block) for i in range(h)]
        d = [f[s[0][i]] - f[i] for i in range(h)]
        assert all(sum(d[i] for i in cycle) == 0 for cycle in cycles)
    excess = (
        E - 2 * sum(layers[::2]) - h + 2 * a - c(phi),
        E - 2 * sum(layers[1::2]) - h + 2 * z - c(phi),
    )
    assert all(x >= 0 and x % 2 == 0 for x in excess)
    assert dim >= j + 1 - r + sum(excess) // 2 >= sum(excess) // 2
    if not dim:
        assert j + 1 == r and excess == (0, 0)
    return dim, E, sum(layers[::2]), sum(layers[1::2]), a, z, c(phi), r


def direct(s, rng):
    b, h = len(s), len(s[0])
    tags = list(product(range(2), range(b), range(h)))
    rng.shuffle(tags)
    pos = {t: i for i, t in enumerate(tags)}
    t = [None] * len(tags)
    p, q = [None] * len(tags), [None] * len(tags)
    back = [inv(f) for f in s]
    for k, (second, i, j) in enumerate(tags):
        t[k] = pos[1 - second, i, j if second else s[i][j]]
        pair = q if i % 2 else p
        x = pos[second, (i + 1) % b, back[i][j] if second else j]
        pair[k], pair[x] = x, k
    # Only the three site marks survive the independent relabelling.
    marks = ["S" if y else "F" if i else "root" for y, i, _ in tags]
    roots = [k for k, x in enumerate(marks) if x == "root"]
    order = tuple(tags[i][2] for i in roots)
    level = roots
    for i in range(b):
        assert all(marks[k] == ("F" if i else "root") for k in level)
        idx = {x: j for j, x in enumerate(level)}
        assert tuple(idx[t[t[x]]] for x in level) == mul(inv(order), s[i], order)
        step = q if i % 2 else p
        level = [step[x] for x in level]
    assert level == roots
    return tuple(range(len(tags))), inv(t), tuple(p), tuple(q)


def triple(table, skip):
    f, g, h = [p for i, p in enumerate(table) if i != skip]
    x, y = mul(inv(f), g), mul(inv(f), h)
    blocks = orbits(x, y)
    assert c(x) + c(y) + c(mul(inv(x), y)) == len(x) + 2 * len(blocks)
    return indices(blocks)


def dim4(table):
    """Based binary rank on actual alternating two-colour return words."""
    n = len(table[0])
    rows = []
    for i, j in combinations(range(4), 2):
        for w in orbits(mul(inv(table[j]), table[i])):
            rows.append([k * n + x for x in w for k in (i, j)])
    return nullity(4 * n, rows) - (2 * n - 1)


def contract(table, counts):
    """Delete one edge crossing two different complementary components."""
    while max(counts) > 1:
        n = len(table[0])
        skip = counts.index(max(counts))
        block = triple(table, skip)
        ref = inv(table[(skip + 1) % 4])
        i = next(k for k, j in enumerate(table[skip]) if block[k] != block[ref[j]])
        j = table[skip][i]
        left = [k for k in range(n) if k != i]
        right = {k: k - int(k > j) for k in range(n) if k != j}
        table = tuple(
            tuple(right[f[i] if f[k] == j else f[k]] for k in left) for f in table
        )
        counts[skip] -= 1
        assert all(len(set(triple(table, k).values())) == counts[k] for k in range(4))
    return table


def check(s, rng, stats):
    dim, E, e, o, a, z, f, r = product_test(s)
    stats["rank checks"] += 1
    if dim:
        stats["obstructed"] += 1
        return
    table = direct(s, rng)
    d = 2 * len(s) * len(s[0]) + 4 - E - 2 * (a + z)
    counts = [a + z, len(s[0]) + f, o, e]
    assert counts == [len(set(triple(table, k).values())) for k in range(4)]
    assert dim4(table) == 0
    final = contract(table, counts)
    assert dim4(final) == 0 and len(final[0]) == d
    X, Y, Z = [mul(inv(final[0]), p) for p in final[1:]]
    assert c(X) + c(Y) + c(Z) == d + 2
    U, V, Q = inv(X), mul(X, inv(Z)), mul(X, inv(Y))
    assert local(U, V, Q)
    P, G = prefix(U, Q), prefix(V, inv(Q))
    M = tuple((x + d) % (2 * d) for x in range(2 * d))
    N = mul(combine(Q, inv(Q)), M)
    A = mul(M, combine(U, P))
    B = mul(N, combine(V, mul(inv(Q), G, Q)))
    assert layer_test([M, N], [A, B], stats)
    assert not product_test([M, A, N, B])[0]
    stats["unequal orbit counts"] += a != z
    stats["nontrivial common kernel"] += r > 1


def main():
    rng = Random(28188)
    stats = Counter()
    # These include intransitive adjacent layers and both kinds of product deficit.
    for h, b in ((2, 4), (2, 6), (3, 4)):
        identity = tuple(range(h))
        options = [identity]
        for i, j in combinations(range(h), 2):
            x = list(identity)
            x[i], x[j] = j, i
            options.append(tuple(x))
        for s in product(options, repeat=b):
            if len(orbits(*s)) == 1:
                check(s, rng, stats)
    for h in (3, 4, 6):
        f = tuple(range(1, h)) + (0,)
        check([f, inv(f)] * 3, rng, stats)
    assert all(
        stats[k]
        for k in ("obstructed", "nontrivial common kernel", "unequal orbit counts")
    )
    print(dict(stats))


if __name__ == "__main__":
    main()
