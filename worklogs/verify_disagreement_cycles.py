"""Test the disagreement theorem directly in Gamma=<a,b,t>."""

from collections import Counter
from functools import reduce
from operator import xor

from verify_flag_origami_realization import flag_matchings
from verify_residual_flag_actions import forest, inverse, orbits, product, regina


def rank(values):
    base = {}
    for v in values:
        while v:
            bit = v.bit_length()
            if bit not in base:
                base[bit] = v
                break
            v ^= base[bit]
    return len(base)


def kernel(vectors, indices):
    base = {}
    for i in indices:
        w, v = 1 << i, vectors[i]
        while v:
            bit = v.bit_length()
            if bit not in base:
                base[bit] = (v, w)
                break
            a, b = base[bit]
            v ^= a
            w ^= b
        if not v:
            yield w


def pairing(mat, pp, qq):
    # Choose one preimage per binary cycle by elimination on the columns.
    basis = {}
    for e in range(len(pp)):
        z = 1 << e
        v = sum(1 << j for j, row in enumerate(mat) if row & z)
        while v:
            bit = v.bit_length()
            if bit not in basis:
                basis[bit] = (v, z)
                break
            a, b = basis[bit]
            v ^= a
            z ^= b
    bd_p = [(1 << a) ^ (1 << b) for a, b in pp]
    bd_q = [(1 << a) ^ (1 << b) for a, b in qq]

    def restricted(selected, missed):
        xs = list(kernel(bd_p, selected))
        values = []
        for y in kernel(bd_q, missed):
            z = 0
            while y:
                a, b = basis[y.bit_length()]
                y ^= a
                z ^= b
            values.append(sum(((x & z).bit_count() % 2) << i for i, x in enumerate(xs)))
        return rank(values)

    assert restricted(range(len(pp)), range(len(qq))) == len(basis)
    return restricted


def same_restriction(b, t, u):
    """Produce other actions by transporting one b,t orbit at a time."""
    result = set()
    for part in orbits(b, t)[1]:
        for root in part[1:]:
            ids = {part[0]: root}
            todo = [part[0]]
            for i in todo:
                for s in (b, t):
                    if s[i] not in ids:
                        todo.append(s[i])
                        ids[s[i]] = s[ids[i]]
            if not all(ids[s[i]] == s[ids[i]] for i in part for s in (b, t)):
                continue
            h = [ids.get(i, i) for i in range(len(u))]
            other = tuple(product(h, u, inverse(h)))
            if other != tuple(u):
                result.add(other)
    return result


def check(tri):
    a, u, v = flag_matchings(tri)
    b = product(inverse(a), u)
    t = product(inverse(a), v)
    p = product(inverse(b), t)
    assert p == product(u, v)
    n = tri.size()
    ps, psets = orbits(b, t)
    qs, qsets = orbits(a, b)
    pe, edges = orbits(u, v)
    qe, rows = orbits(a, t)
    assert len(qsets) == n and len(rows) == 2 * n
    ne, nv = len(edges), len(psets)
    assert ne == n + nv
    assert len(orbits(p)[1]) == 2 * ne
    pp = [(ps[e[0]], ps[u[e[0]]]) for e in edges]
    qq = [(qs[f[0]], qs[v[f[0]]]) for f in rows]
    labels = [sorted([pe[i], pe[a[i]], pe[a[a[i]]]]) for i in range(len(a))]
    assert all(labels[i] == labels[rows[qe[i]][0]] for i in range(len(a)))
    raw = [labels[f[0]] for f in rows]
    mat = [reduce(xor, (1 << e for e in row)) for row in raw]
    assert rank(mat) == n + 1
    for i in range(n):
        assert not reduce(
            xor, (row for row, (j, k) in zip(mat, qq) if (j == i) != (k == i)), 0
        )
    for i in range(nv):
        cut = sum(1 << e for e, (j, k) in enumerate(pp) if (i == j) != (i == k))
        assert not any((cut & row).bit_count() % 2 for row in mat)
    disagreements = set()
    for other in same_restriction(b, t, u):
        assert product(other, p, other) == inverse(p)
        aa = product(other, inverse(b))
        assert product(aa, aa, aa) == list(range(12 * n))
        change = [u[i] != other[i] for i in range(len(u))]
        assert all(change[i] == change[u[i]] == change[v[i]] for i in range(len(u)))
        z = sum(1 << e for e, part in enumerate(edges) if change[part[0]])
        triple = [sum(change[i] for i in [f[0], a[f[0]], a[a[f[0]]]]) for f in rows]
        assert 1 not in triple and any(triple)
        assert [(z & row).bit_count() % 2 for row in mat] == [k == 3 for k in triple]
        disagreements.add(z)
    restricted = pairing(mat, pp, qq)
    counts = Counter()
    for mask in range(1 << ne):
        selected = [i for i in range(ne) if mask >> i & 1]
        touched = {i for i, row in enumerate(raw) if any(mask >> e & 1 for e in row)}
        missed = [i for i in range(len(rows)) if i not in touched]
        d = ne - rank([1 << i for i in selected] + [mat[i] for i in touched])
        forest_p = forest(nv, pp, selected)[0]
        forest_q = forest(n, qq, missed)[0]
        bound = nv - 1 - len(forest_p) + len(missed) - len(forest_q)
        assert d == bound - restricted(selected, missed)
        if len(forest_p) == len(selected):
            assert d == bound
        if d == 0:
            assert all(mask & z for z in disagreements)
        if len(forest_p) == nv - 1 and missed and len(missed) == len(forest_q):
            counts["untouched forest"] += 1
        counts["records"] += 1
        counts["strict"] += d < bound
        counts["unique despite cycles"] += d == 0 and len(forest_q) < len(missed)
    counts["disagreements"] = len(disagreements)
    return counts


if __name__ == "__main__":
    total = Counter()
    for tri in (
        regina.Example3.threeSphere(),
        regina.Example3.bingsHouse(),
        regina.Example3.simplicialSphere(),
        regina.Example3.poincare(),
        regina.Triangulation3.fromIsoSig("hLLMMkbdedffggabafhjmg"),
    ):
        total.update(check(tri))
    assert total["disagreements"] and total["strict"] and total["untouched forest"]
    assert total["unique despite cycles"]
    print(dict(total))
