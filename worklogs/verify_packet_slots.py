"""Check full packet estimates, including before the spanning tree is pinned.

The examples are built directly as A4 orbits on ordered quadruples.
Coarsenings need not have independent columns. We keep the actual
rank in those tests, so they also exercise the estimates with many
surviving packets and a nonzero space of potentials.
"""

from collections import Counter, defaultdict
from itertools import combinations, permutations
from random import Random

from verify_quarter_returns import ranks
from verify_ternary_cubic import cycles, inv, mul


def sign(t):
    return (-1) ** sum(a > b for a, b in combinations(t, 2))


def labels(n, edges):
    c = list(range(n))
    for a, b in edges:
        x, y = c[a], c[b]
        if x != y:
            c = [x if i == y else i for i in c]
    return c


def make(blocks):
    flags = [p for b in blocks for p in permutations(b) if sign(p) == sign(b)]
    idx = {tuple(p[:3]): i for i, p in enumerate(flags)}
    assert len(idx) == len(flags)
    a = tuple(idx[j, k, i] for i, j, k, l in flags)
    u = tuple(idx[j, i, l] for i, j, k, l in flags)
    v = tuple(idx[j, i, k] for i, j, k, l in flags)
    b, t = mul(inv(a), u), mul(inv(a), v)
    z = tuple(range(len(flags)))
    assert mul(a, a, a) == mul(b, b, b) == mul(t, t) == mul(v, v) == mul(u, u) == z
    sigma, kappa = mul(u, v), mul(a, v)
    assert mul(kappa, kappa) == z and mul(kappa, v) == a
    assert len(list(cycles(mul(sigma, kappa)))) == 4 * len(blocks)
    assert all(flags[kappa[i]][0] == f[0] for i, f in enumerate(flags))
    assert all(flags[sigma[i]][:2] == f[:2] for i, f in enumerate(flags))
    pairs = {tuple(sorted(b[:2])) for b in flags}
    assert len(list(cycles(sigma))) == 2 * len(pairs)
    first = [i for i, (x, y, z, w) in enumerate(flags) if x < y < z]
    row_ids = [-1] * len(flags)
    for j, i in enumerate(first):
        for k in (i, a[i], a[a[i]]):
            row_ids[k] = row_ids[v[k]] = j
    assert min(row_ids) >= 0 and len(first) == 2 * len(blocks)
    return flags, a, u, v, row_ids, first


def signed_slot(i, j, n):
    return (1 if i < j else -1) * (1 + min(i, j) * n + max(i, j))


def faces(f, n):
    a, b, c = f
    return (signed_slot(a, b, n), signed_slot(b, c, n), signed_slot(c, a, n))


def slots(table, colour, field, rng, stats):
    flags, a, u, v, rid, first = table
    N = len(first) // 2
    n = len(colour)
    image = [tuple(colour[j] for j in f) for f in flags]
    raw = [faces(flags[i][:3], n) for i in first]
    assert ranks(raw, field) == N + 1
    ends = [(i // 12, v[i] // 12) for i in first]
    assert len(set(labels(N, ends))) == 1
    known = {j for j, (x, y, _, _) in enumerate(image) if x == y}
    omitted = [
        int(i in known) + int(a[i] in known) + int(a[a[i]] in known) for i in first
    ]
    assert 2 not in omitted
    active = {i for i, k in enumerate(omitted) if k == 0}
    if not active:
        return
    bytype = Counter(tuple(sorted(Counter(image[12 * i]).values())) for i in range(N))
    A, B, C22, C31, D = (
        bytype[x] for x in ((1, 1, 1, 1), (1, 1, 2), (2, 2), (1, 3), (4,))
    )
    assert A + B + C22 + C31 + D == N
    assert omitted.count(3) == 2 * D + C31 // 2
    unpinned = {
        abs(x)
        for i, w in enumerate(raw)
        for x in w
        if colour[(abs(x) - 1) // n] != colour[(abs(x) - 1) % n]
    }
    m = len(unpinned)
    parts = labels(N, [ends[i] for i in active])
    comp = {parts[x] for i in active for x in ends[i]}
    c = len(comp)
    assert len(active) == 2 * A + B
    w = list(v)
    for j, i in enumerate(first):
        if omitted[j] == 1:
            for k in (i, v[i]):
                x, y = [h for h in (k, a[k], a[a[k]]) if h not in known]
                w[x], w[y] = y, x
    ll = [[abs(x) for x in row if abs(x) in unpinned] for row in raw]
    binary = [row for row in ll if len(row) == 2]
    cl = labels(n * n + 1, binary)
    d0 = len({cl[x] for x in unpinned})
    assert len(binary) == B + 2 * C22 + 3 * C31 // 2
    t0 = labels(
        len(flags),
        [(i, y) for i in range(len(flags)) if i not in known for y in (u[i], w[i])],
    )
    used = {t0[i] for i in range(len(flags)) if rid[i] in active}
    h = len(used)
    assert len({t0[i] for i in range(len(flags)) if i not in known}) == h + C22 + C31
    assert 3 * c <= h <= 2 * d0 + B + C22 + C31 // 2 - m

    # Unrestricted orientations and repetitions of the same support.
    supports = sorted({tuple(sorted(image[first[i]][:3])) for i in active})
    T = len(supports)
    R = [faces(s, n) for s in supports]
    d = len({abs(x) for row in R for x in row})
    r = ranks(R, field)
    assert r <= d <= d0
    dependencies = []
    for i in range(N):
        p = image[12 * i]
        if len(set(p)) < 4:
            continue
        rel = []
        for k in range(4):
            f = p[:k] + p[k + 1 :]
            rel.append((-1) ** k * sign(f) * (1 + supports.index(tuple(sorted(f)))))
        assert len({abs(x) for x in rel}) == 4
        expanded = [(1 if y > 0 else -1) * x for y in rel for x in R[abs(y) - 1]]
        assert len(set(map(abs, expanded))) == 6 and Counter(expanded) == Counter(
            -x for x in expanded
        )
        dependencies.append(rel)
    rng.shuffle(dependencies)
    basis = []
    for w in dependencies:
        if ranks(basis + [w], field) > len(basis):
            basis.append(w)
    assert len(basis) <= T - r

    def joins(rel):
        loc = defaultdict(list)
        for y in rel:
            i = abs(y) - 1
            for k, x in enumerate(R[i]):
                loc[abs(x)].append(3 * i + k)
        return loc.values()

    roots = labels(3 * T, [edge for w in basis for edge in joins(w)])
    for w in dependencies:
        assert all(roots[x] == roots[y] for x, y in joins(w))
    assert h >= len(set(roots)) >= 3 * T - 6 * len(basis) >= 6 * r - 3 * T
    stats["coarsenings"] += 1
    stats["dependent packets"] += A - len(basis)
    stats["binary"] += len(binary)
    stats["pure"] += c - len(
        {parts[i] for i in range(N) if len(set(image[12 * i])) == 4}
    )


def main():
    rng = Random(747)
    examples = [[tuple((i + j) % 5 for j in range(1, 5)) for i in range(5)]]
    for a, b in [(3, 4), (4, 5), (5, 5)]:
        examples.append(
            [
                (i, (i + 1) % a, a + j, a + (j + 1) % b)
                for i in range(a)
                for j in range(b)
            ]
        )
    stats = Counter()
    for blocks in examples:
        table = make(blocks)
        n = 1 + max(max(block) for block in blocks)
        for field in (2, 0):
            slots(table, list(range(n)), field, rng, stats)
            for _ in range(28):
                k = rng.randrange(3, n)
                slots(table, [rng.randrange(k) for _ in range(n)], field, rng, stats)
    assert min(stats[x] for x in ("pure", "binary", "dependent packets")) > 0
    print(dict(stats))


if __name__ == "__main__":
    main()
