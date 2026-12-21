"""Right-action free words, arm rank, minimal commutator and last elimination."""

from itertools import pairwise, permutations, product
from random import Random

from verify_register_first_return import hom
from verify_residue_complements import clock, cycles, inv, length
from verify_seven_site_lifts import prod
from verify_signed_dual_pair import rank
from verify_twin_tour import orb


def rev(w):
    return tuple(-i for i in reversed(w))


def red(w):
    out = []
    for i in w:
        if out and i == -out[-1]:
            out.pop()
        else:
            out.append(i)
    return tuple(out)


def cocycle(word, ps):
    d = len(ps[0])
    arrows = []
    targ = []
    for i in range(d):
        t = i
        row = []
        for j in word:
            k = abs(j) - 1
            if j < 0:
                t = inv(ps[k])[t]
            if k:
                row.append((1 if j > 0 else -1) * ((k - 1) * d + 1 + t))
            if j > 0:
                t = ps[k][t]
        arrows.append(red(row))
        targ.append(t)
    return tuple(targ), arrows


def presentation(words, ps):
    rows = []
    for w in words:
        p, labels = cocycle(w, ps)
        rows.extend([list(red(t for i in cyc for t in labels[i])) for cyc in cycles(p)])
    return rows


def conjugate(g, a):
    return g + a + rev(g)


def arm_words(h):
    s = (1,)
    p = [(i + 2,) for i in range(h + 1)]
    root = p[0]
    q = root + rev(p[1])
    qp = p[1] + rev(s) + rev(root) + s
    phi = tuple(i for t in p[1:] + p[h - 1 : 0 : -1] for i in t)
    b = rev(s) + root + phi
    delta = [u + rev(v) for u, v in pairwise(p)]
    assert red(p[1] + b + rev(phi) + rev(root) + phi + rev(b)) == qp
    core = []
    for i in reversed(range(h)):
        f = tuple(j for t in p[i + 1 :] + p[h - 1 : i : -1] for j in t)
        core = [conjugate(p[i], a) for a in core] + [
            delta[i],
            conjugate(f, rev(delta[i])),
        ]
    pieces = [conjugate(root, a) for a in core] + [
        conjugate(root + phi + root, rev(b)),
        conjugate(root + phi, b),
    ]
    assert red(sum(pieces, ())) == root + s + rev(root) + rev(s)
    return [q, qp, q + qp, b, *delta[1:]], pieces


def check(ps):
    d = len(ps[0])
    h = len(ps) - 2
    words, pieces = arm_words(h)
    rows = presentation(words, ps)
    m = d * (h + 1)
    assert all(sum(1 if t > 0 else -1 for t in row) % (2 * h) == 0 for row in rows)
    mat = [[row.count(i) - row.count(-i) for i in range(1, m + 1)] for row in rows]
    if rank(mat, 101) < m:
        return 0
    s, rho, *p = ps
    assert prod(rho, s) == prod(s, rho)
    terms = [cocycle(w, ps)[0] for w in pieces]
    assert sum(map(length, terms)) == 2 * (d - len(orb(*terms)))
    if h > 1:
        a, b, c = p[-2], p[-1], s
        f = prod(a, inv(b))
        mid = prod(a, *p[-2::-1], inv(c), rho, *p[:-1])
        last = prod(mid, inv(f))
        assert length(last) + length(f) == length(mid)
        if h == 2 and d <= 4:
            # The rho arrows now have just one shared label z.
            small = presentation([(2, -3), (2, 2, 2, 3, -1)], [s, a, rho])
            small = [
                [i if abs(i) <= d else (d + 1 if i > 0 else -d - 1) for i in row]
                for row in small
            ]
            assert hom(m, rows, {}) == hom(d + 1, small, {})
    return 1


def raw_arms(ps):
    s, _rho, *layers = ps
    h = len(layers)
    d = len(s)
    n = 2 * h * d
    # even blocks are outward, odd blocks inward
    a = tuple(
        (
            s[i]
            if j == 0
            else d * j + i
            if j == 2 * h - 1
            else d * (j + 1 if j % 2 else j - 1) + i
        )
        for j in range(2 * h)
        for i in range(d)
    )
    c = tuple((j ^ 1) * d + i for j in range(2 * h) for i in range(d))
    p = tuple(j * d + ps[1 + (j + 1) // 2][i] for j in range(2 * h) for i in range(d))
    u = prod(a, c)
    assert length(u) == n - 1
    b = prod(p, inv(u))
    j = prod(p, inv(a), inv(p), a)
    r = prod(p, inv(u), inv(p), u)

    def label(i):
        v, k = divmod(i, d)
        return ((v + 1) // 2) * d + k + 1

    def norm(row):
        row = red(row)
        while len(row) > 1 and row[0] == -row[-1]:
            row = row[1:-1]
        return min(
            (z[k:] + z[:k] for z in (row, rev(row)) for k in range(len(row))),
            default=(),
        )

    rows = {norm(tuple(map(label, cyc))) for cyc in cycles(b)}
    for q, f in ((j, a), (r, u)):
        for cyc in cycles(q):
            rows.add(
                norm(tuple(t for i in cyc for t in (label(i), -label(inv(f)[q[i]]))))
            )
    assert rows - {()} == {norm(row) for row in presentation(arm_words(h)[0], ps)} - {
        ()
    }


def main():
    rng = Random(976)
    total = 0
    for d in range(1, 4):
        for h in (1, 2, 3):
            for p in product(permutations(range(d)), repeat=h + 1):
                total += check([clock(d), *p])
    for h in range(1, 9):
        d = 7
        for _ in range(6):
            ps = [clock(d)] + [tuple(rng.sample(range(d), d)) for i in range(h + 1)]
            raw_arms(ps)
            total += check(ps)
        # Identity on every arm and at the root gives a full B.
        total += check([clock(d)] + [tuple(range(d))] * (h + 1))
    print(total, "full-rank arm actions checked, free identities through depth eight")


if __name__ == "__main__":
    main()
