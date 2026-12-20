"""Check the four-column presentations against the six matching involutions."""

from itertools import combinations, permutations
from random import Random

C = tuple(combinations(range(4), 2))


def linear(n):
    if n == 4:
        return [(x, y, x ^ y, x ^ (0, 2, 3, 1)[y]) for x in range(n) for y in range(n)]
    return [(x, y, (x + y) % n, (x + 2 * y) % n) for x in range(n) for y in range(n)]


def intersections(A, B):
    m = len(A)
    for rows in (A, B):
        for i, j in C:
            assert len({(x[i], x[j]) for x in rows}) == m
    return tuple(
        tuple(tab[x[i], x[j]] for x in A)
        for i, j in C
        for tab in [{(x[i], x[j]): a for a, x in enumerate(B)}]
    )


def orbits(gens, n):
    out = []
    seen = set()
    for i in range(n):
        if i in seen:
            continue
        q = [i]
        seen.add(i)
        for j in q:
            for g in gens:
                x = g[j]
                if x not in seen:
                    seen.add(x)
                    q.append(x)
        out.append(q)
    return out


def alt(p, q):
    inv = [0] * len(p)
    for i, x in enumerate(p):
        inv[x] = i
    return tuple(inv[x] for x in q)


def binary(rows, size):
    """Return the binary rank and a null vector when possible."""
    pivots = {}
    for mask in rows:
        while mask:
            x = mask.bit_length() - 1
            if x not in pivots:
                pivots[x] = mask
                break
            mask ^= pivots[x]
    null = 0
    for j in range(size):
        if j not in pivots or (null & pivots[j]).bit_count() % 2:
            null |= 1 << j
    assert all((null & r).bit_count() % 2 == 0 for r in rows)
    return len(pivots), null


def returns(T, n):
    m = n * n
    ranks = []
    dual_count = 0
    line_counts = []
    genera = []
    for k in range(4):
        u, v, w = [g for g, c in zip(T, C) if k not in c]
        dual_count += len(orbits([alt(u, v), alt(u, w)], m))
        inds = [l for l, c in enumerate(C) if k in c]
        p, q, r = [T[l] for l in inds]
        line_counts.append(len(orbits([alt(p, q), alt(p, r)], m)))
        t = 0
        for i, j in combinations(inds, 2):
            step = alt(T[j], T[i])
            for orbit in orbits([step], m):
                ranks.append(
                    sum((1 << (i * m + x)) + (1 << (j * m + x)) for x in orbit)
                )
                t += 1
        genera.append(m + 2 * line_counts[-1] - t)
    assert all(g >= 0 and g % 2 == 0 for g in genera)
    assert len(ranks) <= 12 * m
    assert 4 * m + 1 - binary(ranks, 6 * m)[0] >= abs(sum(line_counts) - dual_count)
    return 4 * m + 1 - binary(ranks, 6 * m)[0], sum(line_counts) - 4 * n, sum(genera)


def symbol(A, B):
    edge = {}
    masks = []
    for row in A + B:
        idx = {}
        for i, j in C:
            key = (i, row[i], j, row[j])
            idx[i, j] = edge.setdefault(key, len(edge))
        for j, k in combinations(range(1, 4), 2):
            masks.append(sum(1 << idx[a, b] for a, b in ((0, j), (0, k), (j, k))))
    rank, vec = binary(masks, len(edge))
    vertices = sum(len(set(col)) for col in zip(*A))
    return len(edge) - vertices + 1 - rank, {
        key: (vec >> v) & 1 for key, v in edge.items()
    }


def project(rows, R, S):
    return [(x, y, R[z], S[w]) for x, y, z, w in rows]


def check_bound(A, B, n, dim, R, S):
    P, Q = project(A, R, S), project(B, R, S)
    r, s = len(set(R)), len(set(S))
    mismatch = 0
    for x, y in zip(sorted(P), sorted(Q)):
        assert x[:2] == y[:2]
        mismatch += (x[2] != y[2]) + (x[3] != y[3]) + (x != y)
    lower = n * n + 2 * n * (r + s) + r * s - (2 * n + r + s) + 1 - 3 * n * n - mismatch
    assert lower <= symbol(P, Q)[0] <= dim


S3 = tuple(permutations(range(3)))


def mul(a, b):
    return tuple(a[i] for i in b)


def inv(a):
    return tuple(a.index(i) for i in range(3))


def round_trip(A, B, T, vec, rng):
    # Use a binary solution, then independent changes of coordinates in S3.
    controls = {(i, x): rng.choice(S3) for i, col in enumerate(zip(*A)) for x in col}
    original = {}
    for (i, x, j, y), u in vec.items():
        g = mul(mul(controls[i, x], S3[u]), inv(controls[j, y]))
        original[i, x, j, y] = g

    def potentials(row):
        c = rng.choice(S3)
        return [c] + [mul(inv(original[0, row[0], i, row[i]]), c) for i in range(1, 4)]

    F = [potentials(row) for row in A + B]
    m = len(A)
    adj = [[] for row in A + B]
    for (i, j), matching in zip(C, T):
        for a, b in enumerate(matching):
            b += m
            g = mul(inv(F[a][i]), F[b][i])
            assert g == mul(inv(F[a][j]), F[b][j])
            adj[a].append(((i, j), b, g))
            adj[b].append(((i, j), a, inv(g)))
    # Integrate the coset labels on each line, starting at an original value.
    for k in range(4):
        vals = {}
        for a in range(m):
            if a in vals:
                continue
            vals[a] = F[a][k]
            queue = [a]
            for v in queue:
                for pair, w, g in adj[v]:
                    if k not in pair:
                        continue
                    z = mul(vals[v], g)
                    if w not in vals:
                        vals[w] = z
                        queue.append(w)
                    assert vals[w] == z
        assert [vals[a] for a in range(2 * m)] == [u[k] for u in F]
    for row, p in zip(A + B, F):
        for i, j in C:
            assert mul(p[i], inv(p[j])) == original[i, row[i], j, row[j]]


def check():
    rng = Random(492)
    totals = [0, 0, 0]
    for n, trials in ((1, 1), (3, 12), (4, 12), (5, 8), (7, 6), (17, 1)):
        A = linear(n)
        for t in range(trials):
            f = [rng.sample(range(n), n) for _ in range(4)]
            o = rng.sample(range(4), 4)
            if t == 0:
                base = list(range(n))
                if n == 3:
                    f = [base, base, [0, 2, 1], [1, 2, 0]]
                else:
                    f = [base, base, base[::-1], base[1:] + base[:1]]
                o = range(4)
            B = [tuple(f[j][a[k]] for j, k in enumerate(o)) for a in A]
            T = intersections(A, B)
            if len(orbits([alt(T[0], p) for p in T[1:]], n * n)) != 1:
                continue
            dim, split, defect = returns(T, n)
            small, vec = symbol(A, B)
            assert 0 <= small - split <= dim <= small - split + defect
            if not defect:
                assert small - split == dim
            if n == 3 and t == 0:
                assert (dim, split, defect) == (1, 0, 0)
            totals[0] += 1
            totals[1] += not split
            totals[2] += not (split or defect)
            round_trip(A, B, T, vec, rng)
            for R, S in (
                ([min(i, n - 1 - i) for i in range(n)], [i // 2 for i in range(n)]),
                (
                    [rng.randrange(n) for _ in range(n)],
                    [rng.randrange(n) for _ in range(n)],
                ),
                (list(range(n)), list(range(n))),
            ):
                check_bound(A, B, n, small, R, S)
    for n, u in ((5, 2), (13, 5), (17, 4)):
        a = [pow(u, j, n) for j in range(4)]
        A = [tuple((x + h * y) % n for h in a) for x in range(n) for y in range(n)]
        B = [
            tuple((x + pow(h, -1, n) * y + h * h) % n for h in a)
            for x in range(n)
            for y in range(n)
        ]
        for cols in combinations(range(4), 3):
            first = {tuple(x[j] for j in cols) for x in A}
            second = {tuple(x[j] for j in cols) for x in B}
            assert len(first & second) == n
        assert returns(intersections(A, B), n) == (2 * (n - 1), 0, 0)
        assert symbol(A, B)[0] == 2 * (n - 1)
    assert totals[2] >= 2
    print("Connected coset actions, unsplit, unsplit plane:", totals)


if __name__ == "__main__":
    check()
