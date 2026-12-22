"""Check the four-cycle transfer from the fixed-pair matching test."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_all_commuting_registers import invariants
from verify_four_regular_matching_double import check_double, labels, permutation
from verify_register_first_return import hom
from verify_residue_complements import cycles
from verify_switched_power_tree import prefix
from verify_two_hub_rotations import c, inv, mul, o, orbs, plane


def compatible(a, b):
    return o(a, b) == 1 and plane(a, b)


def tree(a, pairs, rng):
    classes = labels(a)
    chosen = set()
    for i, j in rng.sample(pairs, len(pairs)):
        u, v = classes[i], classes[j]
        if u != v:
            classes = [u if x == v else x for x in classes]
            chosen.update((i, j))
    assert len(set(classes)) == 1 and len(chosen) == 2 * (c(a) - 1)
    return chosen


def insert(a, j, m, swaps):
    ext = list(a) + [len(a) + (x if i in swaps else i) for i, x in enumerate(m)]
    ext.append(a[j])
    ext[j] = 2 * len(a)
    return tuple(ext)


def check(a, b, m, j, rng, counts):
    n = len(a)
    fixed = 2 * n
    d = fixed + 1
    assert all(compatible(x, y) for x, y in ((a, b), (a, m), (b, m)))
    pairs = cycles(m)
    assert all(len(row) == 2 for row in pairs)
    t = insert(a, j, m, tree(b, pairs, rng))
    u = insert(b, j, m, tree(a, pairs, rng))
    r = tuple(range(n, 2 * n)) + m + (fixed,)
    p = mul(r, r)
    q = mul(r, u, inv(r))
    s = mul(q, inv(t))
    end = mul(q, p)
    assert c(s) == 1 and prefix(q, s) and prefix(end, s)
    assert mul(inv(end), q) == p
    assert plane(t, p) and plane(q, p)
    for v, start in ((t, 0), (q, n)):
        comp = orbs(v, p)
        assert len(comp) == 1 + n // 2
        for row in comp:
            if fixed in row:
                assert set(row) == set(range(start, start + n)) | {fixed}
            else:
                assert len(row) == 2

    # Read from S,q,r alone, with the names rotated to numerical S order.
    order = cycles(s)[0]
    convert = inv(order)
    sq, qq, rr = (mul(convert, v, order) for v in (s, q, r))
    pp = mul(rr, rr)
    tt = mul(inv(sq), qq)
    uu = mul(inv(rr), qq, rr)
    z, = [i for i, x in enumerate(pp) if i == x]
    old = next(row for row in orbs(tt, pp) if z in row)
    assert {order[i] for i in old if i != z} == set(range(n))
    assert order[inv(tt)[z]] == j
    for row, original in ((tt, a), (uu, b), (pp, m)):
        for i in old:
            if i != z:
                k = row[i]
                assert order[row[k] if k == z else k] == original[order[i]]

    # Raw windows of the inverse r labels, followed by the literal packet rows.
    raw = [[i + 1, inv(r)[i] + 1] for i in range(fixed)] + [[fixed + 1]]
    w = mul(s, inv(r), q, r, inv(q))
    h = mul(r, inv(q))
    raw += [[v for i in row for v in (-h[i] - 1, q[h[i]] + 1)] for row in cycles(w)]
    # With x_i=b_(ri)^(-1), b_i=x_i on each four-cycle by the windows.
    e = {i: k + 1 for k, row in enumerate(pairs) for i in row}
    x = [e[i] for i in range(n)] + [-e[i] for i in range(n)] + [0]
    assert all(x[i] == -x[r[i]] for i in range(d))
    k = mul(inv(t), u)
    assert mul(inv(q), w, q) == k
    assert all((-x[h[q[i]]], x[q[h[q[i]]]]) == (x[i], -x[u[i]]) for i in range(d))
    assert all(x[u[i]] == x[i] for i in range(n, fixed))
    assert k[j] == j and u[j] == fixed
    base = mul(inv(a), b)
    assert all(k[i if i != j else fixed] == (base[i] if base[i] != j else fixed)
               for i in range(n))
    assert all(u[i if i != j else fixed] == b[i] for i in range(n))
    words = [[x[j]]] + [[v for i in row for v in (x[i], -x[b[i]])] for row in cycles(base)]

    # Independently compare the original two-letter products, even for failures.
    la, lb = labels(a), labels(b)
    names = [la, lb]
    ix = {(h, v): k + 1 for k, (h, v) in enumerate(
        (h, v) for h in range(2) for v in sorted(set(names[h]))
    )}
    aa, bb = ([ix[h, v] for v in names[h]] for h in range(2))
    original = [[aa[j]], [bb[j]]] + [[aa[i], bb[i], -bb[l], -aa[l]] for i, l in pairs]
    ab = invariants(len(ix), original)
    assert ab == invariants(len(pairs), words)
    if n <= 40:
        assert ab == invariants(d, raw)
    if n <= 4 or 8 < n <= 36:
        assert hom(len(ix), original, {}) == hom(len(pairs), words, {})
        counts["S3"] += 1
        if n <= 4:
            assert hom(d, raw, {}) == hom(len(pairs), words, {})
            counts["raw S3"] += 1
    counts["trivial H1" if ab == (0, []) else "other H1"] += 1
    counts["checks"] += 1
    return ab


def main():
    counts = Counter()
    rng = Random(729441)
    for n in (2, 4):
        m = tuple(i ^ 1 for i in range(n))
        good = [a for a in permutations(range(n)) if compatible(a, m)]
        for a, b in product(good, repeat=2):
            if compatible(a, b):
                for j in range(n):
                    check(a, b, m, j, rng, counts)

    for blue, size in (((0, 1, 1, 0, 1, 0, 1, 1), 1),
                       ((0, 1, 1, 1, 0, 0, 0, 1, 1, 1), 2),
                       (tuple(i % 2 for i in range(18)), 9)):
        n = len(blue)
        a = tuple(i ^ 1 for i in range(n))
        b = tuple((i + (1 if i % 2 else -1)) % n for i in range(n))
        g = inv(permutation(n, [[i for i in range(n) if not blue[i]],
                                [i for i in reversed(range(n)) if blue[i]]]))
        a, b, m = check_double(a, b, g)
        for step in range(3):
            for _ in range(2):
                ab = check(a, b, m, rng.randrange(len(a)), rng, counts)
                assert ab == (0, [] if size == 1 else [size])
            if step < 2:
                a, b, m = check_double(m, a, b)
        assert all(len(row) == 4 for row in cycles(a))
        assert all(len(row) == 8 for row in cycles(b))
    print("Switched four-cycles", counts)


if __name__ == "__main__":
    main()
