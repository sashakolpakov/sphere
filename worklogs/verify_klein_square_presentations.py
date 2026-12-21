"""Three rotations, partial duals, and the splice from a flag action."""

from collections import Counter
from itertools import permutations, product

from verify_cubic_extension_cube import orbits
from verify_residue_complements import cycles, inv, mul
from verify_six_crossing_equations import cycle_ids
from verify_square_parallel_duals import defect, rank, rows
from verify_universal_order_three_pin import connect, flag_matchings, regina

stats = Counter()
I = tuple(range(4))
A4 = [p for p in permutations(I) if len(cycles(p)) % 2 == 0]


def spliced(a, d, c, j):
    n = len(a)
    r = c + tuple(n + t for t in c)
    b = tuple(range(n, 2 * n)) + tuple(range(n))
    p = list(a + tuple(n + t for t in inv(d)))
    k = n + d[j]
    p[j], p[k] = p[k], p[j]
    p = tuple(p)
    q = n // 2
    assert all(len(cycles(g)) == q + 1 for g in (p, mul(p, r), mul(p, b)))
    assert all(len(list(orbits(p, g))) == 1 for g in (r, b))
    assert {p[j], p[k]} == {j + n, a[j]}
    # Recover both rotations, and check the pinned group letters.
    restored = list(p)
    restored[j], restored[k] = p[k], p[j]
    assert tuple(restored[:n]) == a and inv(tuple(i - n for i in restored[n:])) == d
    h = cycle_ids(p)
    assert h[j] == h[j + n]
    for t, g in enumerate((a, d)):
        assert all(len({h[n * t + i] for i in cyc}) == 1 for cyc in cycles(g))
    assert {h[i] for i in range(n)} & {h[i + n] for i in range(n)} == {h[j]}
    for i in range(n):
        assert [h[i], h[r[i]], h[b[i]], h[b[r[i]]]] == [
            h[i],
            h[c[i]],
            h[n + i],
            h[n + c[i]],
        ]
    stats["splices"] += 1


def solutions(p, r, b):
    n = len(p)
    labels = cycle_ids(p)
    assert labels[0] == 0
    reps = [i for i in range(n) if i == min(i, r[i], b[i], r[b[i]])]
    assert len(reps) == n // 4
    for assignment in product(A4, repeat=len(set(labels.values())) - 1):
        vals = (I,) + assignment
        if all(
            mul(inv(vals[labels[s]]), vals[labels[r[s]]])
            == mul(inv(vals[labels[b[s]]]), vals[labels[r[b[s]]]])
            for s in reps
        ):
            yield tuple(vals[labels[i]] for i in range(n))


def integrate(u, v, w, b):
    d, e = mul(inv(u), v), mul(inv(u), w)
    x = [mul(inv(b[s]), b[d[s]]) for s in range(len(u))]
    c = {0: I}
    queue = [0]
    for i in queue:
        for j, label in ((w[i], c[i]), (e[i], mul(inv(x[i]), c[i]))):
            if j not in c:
                queue.append(j)
                c[j] = label
            assert c[j] == label
    assert len(c) == len(b)
    a = [inv(mul(b[i], c[i])) for i in range(len(b))]
    assert all(a[i] == a[u[i]] and b[i] == b[v[i]] and c[i] == c[w[i]] for i in u)
    assert a[0] == b[0] == c[0] == I
    return (tuple(a), b, tuple(c[i] for i in range(len(b))))


def verify(p):
    n = len(p)
    q = n // 4
    r = tuple(i ^ 1 for i in range(n))
    b = tuple(i ^ 2 for i in range(n))
    assert rank(rows(p, r, b), 2) == q
    rotations = (p, mul(p, r), mul(p, b))
    assert all(len(cycles(g)) == q + 1 for g in rotations)
    counts = []
    for u, v, w in permutations(rotations):
        d, e = mul(inv(u), v), mul(inv(u), w)
        sols = list(solutions(v, d, mul(d, e)))
        triples = [integrate(u, v, w, vals) for vals in sols]
        assert len(set(triples)) == len(sols)
        for aa, bb, cc in triples:
            assert all(mul(aa[i], bb[i], cc[i]) == I for i in u)
            if any(mul(j, k) != mul(k, j) for j, k in product(set(bb), repeat=2)):
                stats["noncommuting"] += 1
        counts.append(len(sols))
    assert len(set(counts)) == 1
    stats["orderings"] += 6
    for mask in range(1 << q):
        switch = tuple(r[i] if mask >> (i // 4) & 1 else i for i in range(n))
        ps, bs = mul(p, switch), mul(switch, b)
        assert defect(ps, bs) == (q + 1 - len(cycles(ps))) // 2
        for h in solutions(ps, r, bs):
            x = [mul(inv(h[i]), h[p[i]]) for i in range(n)]
            g = {0: I}
            queue = [0]
            for i in queue:
                for t, lab in ((r[i], mul(g[i], x[i])), (p[r[i]], g[i])):
                    if t not in g:
                        queue.append(t)
                        g[t] = lab
                    assert g[t] == lab
            assert len(g) == n and all(x[i] == x[r[b[i]]] for i in p)
            if all(a == I for a in x):
                assert all(
                    mul(inv(h[i]), h[r[i]]) == mul(inv(h[b[i]]), h[r[b[i]]]) for i in p
                )
            if counts[0] == 1:
                assert all(a == I for a in h)
            stats["switch solutions"] += 1
        stats["switches"] += 1
    return counts[0]


if __name__ == "__main__":
    for model in (
        regina.Example3.threeSphere(),
        regina.Example3.bingsHouse(),
        regina.Example3.lens(5, 2),
    ):
        a, d, c = connect(*flag_matchings(model))
        for j in range(len(a)):
            spliced(a, d, c, j)
    old = (3, 4, 5, 7, 1, 6, 2, 0)
    both = list(old + tuple(t + 8 for t in old))
    both[0], both[8] = both[8], both[0]
    assert verify(old) == 9
    assert verify(tuple(both)) == 81
    p0 = (8, 5, 9, 2, 7, 3, 11, 0, 4, 1, 10, 6)
    perm = tuple(i ^ ((i >> 1) & 1) for i in range(12))
    assert verify(mul(perm, p0, perm)) == 1
    assert stats["noncommuting"]
    print(dict(stats))
