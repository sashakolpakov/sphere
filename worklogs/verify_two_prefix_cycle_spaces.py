"""Check the radical identity and the two cycle-space replacement."""

from random import Random

from verify_alternating_transport_products import many
from verify_batched_rotation_faces import UnionFind, invert_word
from verify_one_hex_centralizer import raw, split
from verify_residue_complements import clock, cycles, inv, length
from verify_schreier_fibre_forests import ct
from verify_six_tree_batches import summary


def mask(w):
    a = 0
    for j in w:
        a ^= 1 << (abs(j) - 1)
    return a


def rank(vectors):
    seen = {}
    for v in vectors:
        while v:
            j = v.bit_length()
            if j not in seen:
                seen[j] = v
                break
            v ^= seen[j]
    return len(seen)


def pairing(a, b, k):
    return sum((row & b).bit_count() for i, row in enumerate(k) if a >> i & 1) % 2


def read(c, x, pairs, sign, k):
    parts = cycles(c)
    group = {i: j for j, row in enumerate(parts) for i in row}
    uf = UnionFind(len(parts))
    edges = []
    adj = [[] for _ in parts]
    for j, (a, b) in enumerate(pairs, 1):
        u, v = group[a], group[b]
        if uf.join(u, v):
            adj[u].append((v, j))
            adj[v].append((u, -j))
        else:
            edges.append((u, j, v))
    pot = {}
    for h in range(len(parts)):
        if h in pot:
            continue
        pot[h] = ()
        queue = [h]
        for u in queue:
            for v, z in adj[u]:
                if v not in pot:
                    pot[v] = pot[u] + (z,)
                    queue.append(v)
    basis = [pot[u] + (z,) + invert_word(pot[v]) for u, z, v in edges]
    rows = [tuple(sign[t] for t in q if sign[t]) for q in cycles(many([x, c]))]
    z = list(map(mask, basis))
    r = list(map(mask, rows))
    defect = len(pairs) + 2 * ct(x, c) - len(parts) - len(rows)
    assert rank(z + r) == len(z) == rank(r) + defect
    assert all(not pairing(a, b, k) for a in z for b in r)
    assert (
        rank(sum(pairing(a, b, k) << j for j, b in enumerate(z)) for a in z) == defect
    )
    return rows, basis, defect


def check(x, v, j):
    s = clock(len(x))
    pairs = [(a, b) for a, b in enumerate(x) if a < b]
    m = len(pairs)
    sign = [0] * len(x)
    for i, (u, w) in enumerate(pairs, 1):
        sign[u], sign[w] = i, -i
    k = [
        sum(int((a < u < b) ^ (a < w < b)) << i for i, (u, w) in enumerate(pairs))
        for a, b in pairs
    ]
    l, r = inv(v), many([inv(j), s])
    p = inv(many([l, s]))
    assert length(l) + length(p) == length(j) + length(r) == len(s) - 1
    a, az, ad = read(v, x, pairs, sign, k)
    b, bz, bd = read(j, x, pairs, sign, k)
    f, _, fd = read(s, x, pairs, sign, k)
    assert fd == rank(k)
    beta = m - rank(map(mask, a + b + f))
    assert 2 * beta >= ad + bd
    assert (beta == 0) == (ad + bd == 0 and rank(map(mask, az + bz + f)) == m)
    if not beta:
        assert fd <= 2 * min(len(az), len(bz))
        if (
            len(x) == 2 * m
            and ct(v, j) == 1
            and len(cycles(v)) + len(cycles(j)) == 2 * m + 1
        ):
            assert fd <= ct(x, v) + ct(x, j) - 1
    if len(s) <= 9:
        ans = summary(m, a + b + f)
        if not ad + bd:
            assert summary(m, az + bz + f) == ans
        assert raw([many([l, x]), x, j, *split(r), p]) == ans


def main():
    rng = Random(724)
    for d in (4, 6, 7, 8, 9, 14, 23, 32):

        def pref(n=d):
            y = list(clock(n))
            for _ in range(rng.randrange(n)):
                c = rng.choice(cycles(y))
                if len(c) > 1:
                    a, b = rng.sample(c, 2)
                    y[a], y[b] = y[b], y[a]
            return tuple(y)

        for _ in range(28):
            y = list(range(d))
            ix = rng.sample(y, d)
            for u, w in zip(ix[::2], ix[1::2], strict=False):
                if rng.randrange(4):
                    y[u], y[w] = w, u
            v = pref()
            j = pref() if rng.randrange(2) else many([inv(v), clock(d)])
            check(tuple(y), v, j)
    print("Cycle-space, form, rank and group substitutions passed.")


if __name__ == "__main__":
    main()
