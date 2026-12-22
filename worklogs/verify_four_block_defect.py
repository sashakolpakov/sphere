"""Verify both projections used for the four-block commutation defect."""

from itertools import pairwise
from random import Random

from verify_cubic_involution_tree import defect
from verify_residue_complements import clock, cycles, inv, mul
from verify_three_letter_square_root import c, orbits


def labels(rows):
    lab = [None] * sum(map(len, rows))
    for i, row in enumerate(rows):
        for j in row:
            lab[j] = i
    return lab


def relation_rows(s, h):
    v = mul(s, inv(h))
    return list(cycles(s)) + [
        [i, h[i], j, h[j]] for row in cycles(v) for i, j in pairwise(row)
    ]


def qualified(s, h):
    v = mul(s, inv(h))
    return defect(len(s), relation_rows(s, h)) == c(v) - c(s)


def square_code(s, D, bad, delta):
    blocks = cycles(s)
    lab = labels(blocks)
    whole = {i: lab[D[row[0]]] for i, row in enumerate(blocks) if bad.isdisjoint(row)}
    shifts = {i: blocks[j].index(D[blocks[i][0]]) for i, j in whole.items()}
    kept = whole.copy()
    erased = set()
    visited = set()
    for start in whole:
        i = start
        local = set()
        while i in whole and i not in visited:
            local.add(i)
            visited.add(i)
            i = whole[i]
        if i in local:
            erased.add(i)
            del kept[i]
    assert len(kept) <= delta
    anchors = {s[i]: D[s[i]] for i in bad}

    restored = [None] * len(D)
    for i, y in anchors.items():
        while True:
            restored[i] = y
            if i in bad:
                break
            i, y = s[i], s[y]
    prev = {y: x for x, y in kept.items()}
    for i in erased:
        j = i
        while j in prev:
            j = prev[j]
        kept[i] = j
    for i, j in kept.items():
        row = blocks[j]
        for a, x in enumerate(blocks[i]):
            restored[x] = row[(a + shifts[i]) % len(row)]
    assert tuple(restored) == D


def components(n, edges):
    p = list(range(n))
    for x, y in edges:
        a, b = p[x], p[y]
        if a != b:
            p = [a if i == b else i for i in p]
    return len(set(p))


def projection(s, h, D, bad, rng):
    blocks = cycles(D)
    lab = labels(blocks)
    n = len(blocks)
    H = tuple(lab[h[row[0]]] for row in blocks)
    assert all(lab[h[i]] == H[lab[i]] for i in range(len(h)))
    assert mul(H, H) == tuple(range(n))
    assert c(H) == c(h)
    shifts = [blocks[H[i]].index(h[row[0]]) for i, row in enumerate(blocks)]
    restored = [None] * len(h)
    for i, row in enumerate(blocks):
        other = blocks[H[i]]
        for j, x in enumerate(row):
            restored[x] = other[(j + shifts[i]) % len(row)]
    assert tuple(restored) == h
    partial = {i: lab[s[row[0]]] for i, row in enumerate(blocks) if bad.isdisjoint(row)}
    assert all({lab[s[i]] for i in blocks[j]} == {x} for j, x in partial.items())
    j = n - len(partial)
    q = len(bad)
    missing = sorted(set(range(n)) - set(partial.values()))
    rng.shuffle(missing)
    S = tuple(partial[i] if i in partial else missing.pop() for i in range(n))
    V = mul(S, H)
    v = mul(s, inv(h))
    exceptional = set()
    for row in orbits(S, H):
        if any(i not in partial for i in row):
            exceptional.update(row)
            continue
        assert len({labels(cycles(S))[i] for i in row}) == 1
        a = sum(i in row for i, *_ in cycles(H))
        b = sum(i in row for i, *_ in cycles(V))
        assert a <= b and a + b == len(row) + 1
    N = len(exceptional)
    E = {i for i, x in enumerate(lab) if x in exceptional}
    assert {s[i] for i in E} == {h[i] for i in E} == E
    edges = sorted({(lab[i], lab[v[i]]) for i in E})
    assert len(edges) <= N - j + q
    assert len({(i, V[i]) for i in exceptional} - set(edges)) <= j
    positions = {edge: i for i, edge in enumerate(edges)}
    t = components(n, edges) - (n - N)
    cv = sum(i in exceptional for i, *_ in cycles(V))
    ch = sum(i in exceptional for i, *_ in cycles(H))
    assert t <= cv + j
    traversal = []
    idx = labels(cycles(H))
    columns = []
    for row in cycles(v):
        if row[0] in E:
            steps = [positions[lab[i], lab[v[i]]] for i in row]
            traversal.append(steps)
            columns.append([idx[edges[e][0]] for e in steps])
    assert c(H) - defect(c(H), columns) == ch
    rank = len(edges) - defect(len(edges), traversal)
    assert ch <= rank <= len(edges) - N + t <= cv + q
    return j, len(edges), N


def check(s, h, rng, r=None):
    d = len(s)
    D = mul(h, h)
    v = mul(s, inv(h))
    z = mul(D, v, inv(D))
    Q = mul(z, inv(v))
    bad = {i for i in range(d) if D[s[i]] != s[D[i]]}
    q = len(bad)
    assert q == sum(i != x for i, x in enumerate(Q))
    assert qualified(s, h)
    t = len(orbits(v, z))
    delta = c(v) - t
    for row in orbits(s, h):
        ns, nv, nt = [
            sum(w[0] in row for w in rows)
            for rows in (cycles(s), cycles(v), orbits(v, z))
        ]
        assert ns - 1 <= nv - nt
        if bad.isdisjoint(row):
            assert ns == 1
    if r is not None:
        a, b = mul(s, r), mul(D, s, inv(D), r)
        assert c(a) == c(b) == d + 1 - c(v)
        assert defect(d, relation_rows(s, h) + list(cycles(r))) == 0
        assert len(orbits(s, r)) == 1
        e = len(orbits(a, b))
        assert c(Q) >= e + t - 1
        assert q <= 2 * (d - c(Q)) <= 4 * delta
    square_code(s, D, bad, delta)
    j, ne, N = projection(s, h, D, bad, rng)
    return (q, j, ne, N)


def main():
    rng = Random(38073)
    r = (2, 0, 3, 1, 4)
    s = (1, 4, 3, 2, 0)
    h = (4, 1, 3, 0, 2)
    assert check(s, h, rng, r)[0] > 0
    for d in range(1, 65, 2):
        check(clock(d), clock(d), rng)
    count = 0
    flags = set()
    for d in range(2, 19):
        for _ in range(180):
            s, h, r = (tuple(rng.sample(range(d), d)) for _ in range(3))
            if not qualified(s, h):
                continue
            v = mul(s, inv(h))
            if not (
                len(orbits(s, r)) == 1
                and c(r) + c(s) == c(v) + 1
                and c(mul(s, r)) == c(mul(h, h, s, inv(h), inv(h), r)) == d + 1 - c(v)
                and defect(d, relation_rows(s, h) + list(cycles(r))) == 0
            ):
                r = None
            else:
                count += 1
            q, j, ne, N = check(s, h, rng, r)
            flags.add((q > j, ne > N))
    assert count > 0 and (True, True) in flags
    print(
        "Verified quotient rank with arbitrary completions and the commutator bound on",
        count,
        "full binary passes",
    )


if __name__ == "__main__":
    main()
