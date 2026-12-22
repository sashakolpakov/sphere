"""Check phase propagation for cubic twists, including both binary orientations."""

from collections import Counter
from itertools import pairwise

from verify_both_cubic_twists import extend, local_check, marks
from verify_cross_cycle_label_exchanges import reduced_group, smith
from verify_one_extra_return import base
from verify_positive_to_three import check_positive, labels, universal
from verify_residue_complements import cycles


def example(size, mixed):
    p, t = universal(size)
    if not mixed:
        return p, t
    assert size == 3
    # Nielsen permutation in the order u0,w0,u1,w1,u2,w2. Move only the
    # partners of g_k in the P doublets to Z_{rho k}.
    rho = (1, 2, 0, 4, 5, 3)
    p = list(p)
    for k, a in enumerate(rho):
        u, v = 3 * size + k, 7 * size + a
        p[u], p[v] = v, u
    p = tuple(p)
    check_positive(p, t)
    lab = labels(p)
    ids = {i: j for j, i in enumerate(sorted(set(lab)), 1)}
    assert reduced_group(
        4 * size, [tuple(ids[lab[i]] for i in row) for row in cycles(t)]
    ) == ([], [])
    return p, t


def insertions(n, types, ternary, special):
    # This part must not depend on T or a matching of representatives to addresses.
    first = sorted(a for a in types if types[a] != 1)
    second = sorted(a for a in types if types[a] == 1)
    assert first
    b = dict(pairwise(first))
    b.update(pairwise(second))
    ins = {}
    pure = []
    if second:
        assert special is None
        b[first[-1]] = n
        b[second[-1]] = n + 1
        x, y, u, v = [3 * i + 1 for i in (first[0], second[0], n, n + 1)]
        pure.extend(((x, y, v), (y, u, x)))
    else:
        assert special in ternary
        b[first[-1]] = first[0]

    def put(a, letter, ports):
        for p in ports:
            site = p * n + a
            assert site not in ins
            ins[site] = letter

    for a, kind in sorted(types.items()):
        if kind == 0:
            put(a, 3 * a, (0, 1, 2))
            put(a, 3 * a + 1, (3,))
            put(a, 3 * b[a] + 1, (4, 5))
        elif kind == 1:
            put(a, 3 * a, (0, 1, 4))
            put(a, 3 * a + 1, (5,))
            put(a, 3 * b[a] + 1, (2, 3))
        else:
            put(a, 3 * a + 1, (3,))
            put(a, 3 * b[a] + 1, (4, 5))
    for i in sorted(ternary):
        put(i, 3 * i, (4,))
        if i == special:
            put(i, 3 * i, (2, 3))
        else:
            put(i, 3 * i + 2, (2, 3))
            pure.append((3 * i, 3 * i, 3 * i + 2))
    counts = Counter(ins.values()) + Counter(x for row in pure for x in row)
    assert set(counts.values()) == {3}
    return b, ins, pure


def build(size, mixed=False):
    p, t = example(size, mixed)
    n = len(p)
    reps, col, (types, ternary, special) = marks(size, p, t)
    assert (1 in types.values()) == mixed
    if mixed:
        special = None
    b, ins, pure = insertions(n, types, ternary, special)
    j, k, r, _ = base(p, t)
    J, K, R = extend(j, k, r, ins, pure)
    m = 27 * size + (2 if mixed else -1)
    assert len(R) == 3 * m

    site_colors = [None] * len(R)
    negative = []

    def put(index, digits):
        for port, c in enumerate(digits):
            x = port * n + index
            assert site_colors[x] is None
            site_colors[x] = int(c)

    for i in sorted(reps):
        local_check(i, p, t, ins, b, col, special)
        h = t[i]
        w = t[h]
        if w != i:
            put(i, "010002")
            put(h, "102021")
            put(w, "221022")
            start = 2 * n + i
            last = 4 * n + w
        elif h in types:
            put(i, "221022")
            put(h, "000021")
            start = 2 * n + h
            last = 4 * n + i
        else:
            put(i, "112011")
            put(h, "000012")
            start = 4 * n + i
            last = 2 * n + h
        assert start in ins and R[R[start]] == last and R[last] == start
        negative.append((R[start], last, start))

    for site in ins:
        site_colors[R[site]] = (site_colors[site] + 1) % 3
    cut = 6 * n + len(ins)
    for j0, word in enumerate(pure):
        phase = (2, 0, 1) if word[0] == word[1] else (0, 1, 2)
        for d, c in enumerate(phase):
            site_colors[cut + 3 * j0 + d] = c
    assert all(site_colors[y] == (site_colors[x] + 1) % 3 for x, y in enumerate(R))

    # Every monochrome letter has exactly one distinguished occurrence.
    neg = {x for row in negative for x in row}
    assert len(neg) == 12 * size
    for row in negative:
        x, y, z = row
        assert R[x] == y and R[y] == z and R[z] == x
        assert x >= 6 * n and y < 6 * n and z < 6 * n
    for row in cycles(J):
        count = len(neg.intersection(row))
        assert count in (0, 1)
        assert len({site_colors[x] for x in row}) == (1 if count else 3)
        weighted = [0, 0, 0]
        for x in row:
            weighted[site_colors[x]] += -2 if x in neg else 1
        assert weighted[0] == weighted[1] == weighted[2]
    if size <= 3:
        lab = labels(J)
        words = [[lab[x] for x in row] for row in cycles(R)]
        assert smith([[w.count(a) for a in sorted(set(lab))] for w in words]) == [1] * (
            m - 1
        ) + [3]
    return J, K, R, site_colors, negative


if __name__ == "__main__":
    for d in (1, 2, 3, 4, 5, 6, 17, 79, 233):
        J, K, R, col, rows = build(d)
        print("one list", len(J) // 3, "letters", len(rows), "negative rows")
    J, K, R, col, rows = build(3, mixed=True)
    print("two lists", len(J) // 3, "letters", len(rows), "negative rows")
