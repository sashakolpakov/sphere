"""Check separated row joiners, their inverse and the general doubled rotation."""

from itertools import permutations, product
from random import Random


def perm(n, rows):
    p = list(range(n))
    for r in rows:
        for i, j in zip(r, r[1:] + r[:1]):
            p[i] = j
    assert len(set(p)) == n
    return tuple(p)


def mul(*args):
    p = args[-1]
    for q in args[-2::-1]:
        p = tuple(q[i] for i in p)
    return p


def inv(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def cycles(p):
    left = set(range(len(p)))
    result = []
    while left:
        row = [min(left)]
        left.remove(row[0])
        while p[row[-1]] != row[0]:
            row.append(p[row[-1]])
            left.remove(row[-1])
        result.append(tuple(row))
    return result


def connected(*ps):
    seen = {0}
    queue = [0]
    for i in queue:
        for p in ps:
            if p[i] not in seen:
                seen.add(p[i])
                queue.append(p[i])
    return len(queue) == len(ps[0])


def binary_rank(rows):
    pivots = {}
    for r in rows:
        val = 0
        for i in r:
            val ^= 1 << i
        while val:
            h = val.bit_length()
            if h not in pivots:
                pivots[h] = val
                break
            val ^= pivots[h]
    return len(pivots)


def general(r, s, v):
    n = len(r)
    assert inv(v) == v
    h = mul(v, s)
    k = mul(v, s, v)
    y = mul(h, h, s, inv(h), inv(h))
    assert k == mul(h, h, inv(s)) and y == mul(k, s, inv(k))
    p = mul(r, s)
    a = mul(inv(s), v, s)
    b = mul(k, v, inv(k))
    assert y == mul(s, a, b)
    assert connected(r, s)
    assert len(cycles(p)) + len(cycles(s)) + len(cycles(r)) == n + 2
    pairs = [(i, j) for i, j in enumerate(v) if i < j]
    assert len(pairs) + 1 == len(cycles(p))
    rows = cycles(r) + cycles(inv(s)) + [(h[i], i, h[j], j) for i, j in pairs]
    full = binary_rank(rows) == n
    flow = {i: j for j, row in enumerate(cycles(p)) for i in row}
    si = inv(s)
    factors = []
    for i, j in pairs:
        lhs = [flow[t] for u in (i, j, k[i], k[j]) for t in (u, si[u])]
        rhs = [flow[t] for t in (si[i], si[j], k[i], k[j], i, a[i], j, a[j])]
        assert binary_rank([lhs + rhs]) == 0
        factors.append(lhs)
    assert full == (binary_rank(factors) == len(pairs))
    # A rotation after the edge permutation, even positions are B.
    rot = tuple(t for i in range(n) for t in (2 * i + 1, 2 * p[i]))
    edge = tuple(t for i in range(n) for t in (2 * b[i], 2 * a[i] + 1))
    faces = mul(rot, edge)
    assert tuple(faces[faces[2 * i]] // 2 for i in range(n)) == mul(r, y)
    assert len(cycles(faces)) == len(cycles(mul(r, y)))
    if full:
        assert connected(p, a, b) and connected(rot, edge)
        if len(cycles(faces)) == len(cycles(p)):
            assert (
                len(cycles(rot)) + len(cycles(edge)) + len(cycles(faces)) == 2 * n + 2
            )
    return h, y, full


def wheel(m):
    root = list(range(m))
    vertices = [root[::-1]] + [[m + i, 2 * m + i, 3 * m + (i - 1) % m] for i in root]
    edges = [(i, m + i) for i in root] + [(2 * m + i, 3 * m + i) for i in root]
    return vertices, edges


def check(vertices, edges, pi, finite):
    m = len(vertices) - 1
    r = perm(6 * m, vertices)
    triples = [(a, 4 * m + i, b) for i, (a, b) in enumerate(edges)]
    s = perm(6 * m, triples)
    v = tuple(range(4 * m)) + tuple(4 * m + i for i in pi)
    h, y, full = general(r, s, v)
    assert all(len(row) == 6 for row in cycles(h))
    for i, row in enumerate(triples):
        assert tuple(mul(h, h, h)[j] for j in row) == triples[pi[i]]
    # Recover all directed ends from the designated set and the two permutations.
    recovered = [(inv(s)[i], s[i]) for i in range(4 * m, 6 * m)]
    assert edges == recovered
    assert tuple(v[i] - 4 * m for i in range(4 * m, 6 * m)) == pi
    g = perm(4 * m, vertices)
    switched = [(a, edges[pi[i]][1]) for i, (a, b) in enumerate(edges)]
    for q, pairs in [(s, edges), (y, switched)]:
        graph = perm(4 * m, pairs)
        z = mul(r, q)
        first = tuple(z[j] if j >= 4 * m else j for j in z[: 4 * m])
        assert first == mul(g, graph)
        assert len(cycles(z)) == len(cycles(first))
        assert connected(g, graph) == connected(q, r)
    if full:
        assert connected(y, r)
    # Symbolic substitutions, signed words on the arrow pairs.
    letter = {i: t + 1 for t, pair in enumerate(cycles(pi)) for i in pair}
    labels = [0] * (6 * m)
    for i, (a, b) in enumerate(edges):
        labels[a], labels[b] = letter[i], -letter[i]
    assert all(not labels[i] for i in range(4 * m, 6 * m))
    for row in cycles(inv(s)):
        nonzero = [labels[i] for i in row if labels[i]]
        assert len(nonzero) == 2 and nonzero[0] == -nonzero[1]
    for i, j in enumerate(v):
        if i < j:
            assert not labels[i] and not labels[j]
            assert labels[h[i]] == labels[h[j]] != 0
    assert full == (
        binary_rank([[abs(labels[i]) for i in row] for row in vertices[1:]]) == m
    )
    if finite:
        # Test the omitted cyclic word and the inverse on all S3 assignments
        # after imposing the singleton and inverse-triple relations.
        unit = (0, 1, 2)
        gs = tuple(permutations(unit))
        count = 0
        for val in product(gs, repeat=2 * m):
            hs = [unit] * (6 * m)
            for (a, b), z in zip(edges, val, strict=True):
                hs[a], hs[b] = z, inv(z)
            main = all(mul(*(hs[j] for j in row)) == unit for row in vertices[1:])
            paired = all(val[i] == val[pi[i]] for i in range(2 * m))
            raw = all(
                mul(*(hs[j] for j in row)) == unit for row in cycles(r) + cycles(inv(s))
            )
            raw &= all(
                mul(hs[h[i]], hs[i]) == mul(hs[h[j]], hs[j]) for i, j in enumerate(v)
            )
            assert raw == (paired and main)
            count += raw
        assert count
    return full and len(cycles(mul(r, y))) == m + 1


def generic(rng):
    # Full sigma, rho with small disjoint interval cycles. This also tests
    # overlaps of the two matching supports in the doubled rotation.
    passed = overlap = 0
    for n in range(3, 15):
        s = tuple(range(1, n)) + (0,)
        for _ in range(100):
            t = rng.randrange(1, n // 2 + 1)
            r = perm(n, [tuple(reversed(range(t + 1)))])
            chosen = rng.sample(range(n), 2 * t)
            v = perm(n, [tuple(chosen[i : i + 2]) for i in range(0, len(chosen), 2)])
            _, y, full = general(r, s, v)
            if full and len(cycles(mul(r, y))) == t + 1:
                passed += 1
                a = mul(inv(s), v, s)
                k = mul(v, s, v)
                b = mul(k, v, inv(k))
                overlap += any(a[i] != i != b[i] for i in range(n))
    assert passed and overlap
    return passed, overlap


def main():
    rng = Random(6179)
    good = bad = 0
    for m in (1, 2, 3, 4, 6, 11):
        vertices, edges = wheel(m)
        pi = tuple((i + m) % (2 * m) for i in range(2 * m))
        assert check(vertices, edges, pi, m <= 3)
        for j in range(30):
            order = rng.sample(range(2 * m), 2 * m)
            pi = perm(2 * m, list(zip(order[::2], order[1::2], strict=True)))
            arrows = [edge if rng.randrange(2) else edge[::-1] for edge in edges]
            if check(vertices, arrows, pi, m <= 2 and j < 3):
                good += 1
            else:
                bad += 1
    assert good and bad
    print("Separated examples, binary pass/fail", good + 6, bad)
    print("General binary passes, including overlaps", generic(rng))


if __name__ == "__main__":
    main()
