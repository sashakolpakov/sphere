"""Check the coupled square-root equations against the original roots."""

from collections import defaultdict
from itertools import permutations, product


def mul(p, *rest):
    for q in rest:
        p = tuple(p[i] for i in q)
    return p


def inv(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def conjugate(p, x):
    return mul(p, x, inv(p))


def phi(x, z):
    return mul(inv(x), z, x, inv(z), inv(x))


def chart_rows(b, z):
    return tuple(((i, 1), (z[b[i]], 1), (z[i], -1)) for i in b)


def verify_relabelling(b, t, z):
    assert conjugate(z, b) == t
    assert conjugate(z, mul(b, z)) == mul(t, z)
    shifted = {tuple((z[i], s) for i, s in row) for row in chart_rows(b, z)}
    assert shifted == set(chart_rows(t, z))
    for i in range(len(z)):
        # Compare the row incidence with (Z - I + T) Z^-1.
        pos = [0] * len(z)
        for j, s in ((i, 1), (z[t[i]], 1), (z[i], -1)):
            pos[j] += s
        assert [pos[z[j]] for j in range(len(z))] == [
            (z[j] == i) - (j == i) + (t[j] == i) for j in range(len(z))
        ]


def coordinates(b, c, y):
    return mul(c, b), mul(b, y, c)


def roots(r, ell, z):
    return conjugate(inv(z), mul(ell, r)), conjugate(inv(z), mul(r, ell))


def verify_triple(b, c, e, y, z):
    w = mul(b, c, e)
    r, ell = coordinates(c, b, y)
    s, j = coordinates(c, e, y)
    assert roots(r, ell, z)[0] == roots(s, j, z)[0] == c
    assert mul(ell, r) == mul(j, s)
    assert mul(inv(ell), j) == mul(r, inv(s))
    assert mul(w, w) == mul(r, s, inv(r), inv(s))
    assert w == mul(r, c, inv(s))


def orbit(p, i):
    ans = [i]
    while p[ans[-1]] != i:
        ans.append(p[ans[-1]])
    return tuple(ans)


def connected(y, z):
    seen = {0}
    todo = [0]
    for i in todo:
        for j in (y[i], z[i]):
            if j not in seen:
                seen.add(j)
                todo.append(j)
    return len(seen) == len(y)


def support(p):
    return {i for i, j in enumerate(p) if j != i}


def failures(y, z, r, ell):
    # Build the marked input and reconstruct R from known coefficient cycles.
    s = len(support(mul(ell, ell)))
    bad_y = support(mul(y, r, y, r))
    bad_z = support(phi(r, z))
    assert len(bad_y) == len(bad_z) == s
    if not connected(y, z):
        return
    lengths = {len(orbit(z, i)) for i in z}
    if s == 0 and lengths == {2, 3}:
        assert not support(r)
    if not lengths <= {2, 3}:
        return
    marks = set()
    ri, rr = inv(r), mul(r, r)
    for i in r:
        o = orbit(r, i)
        if 63 % len(o) or y[r[i]] != ri[y[i]] or z[r[i]] != rr[z[i]]:
            marks.update(o)
    assert len(marks) <= 3 * 63 * s
    seeds = {g[i] for i in marks for g in (y, z) if g[i] not in marks}
    if not marks:
        seeds = {0}
    queue = [orbit(r, i) for i in sorted(seeds)]
    assert all(len(o) <= 63 for o in queue)
    recovered = {i: r[i] for i in marks}
    for o in queue:
        if o[0] in recovered:
            continue
        for i, j in zip(o, o[1:] + o[:1]):
            assert i not in recovered
            recovered[i] = j
        for g, step in ((y, -1), (z, (len(o) + 1) // 2)):
            if g[o[0]] in recovered:
                continue
            queue.append(tuple(g[o[(i * step) % len(o)]] for i in range(len(o))))
    assert tuple(recovered[i] for i in range(len(r))) == r


def test(n):
    all_p = list(permutations(range(n)))
    involutions = [p for p in all_p if p == inv(p)]
    by_square = defaultdict(list)
    for p in all_p:
        by_square[mul(p, p)].append(p)
    pairs = triples = off = 0
    for z in all_p:
        chart = defaultdict(list)
        for b in involutions:
            chart[mul(b, conjugate(z, b), b)].append(b)
        images = {p: phi(p, z) for p in all_p}
        for y in involutions:
            family = chart[y]
            a = conjugate(z, y)
            actual = {coordinates(b, c, y) for b, c in product(family, repeat=2)}
            assert len(actual) == len(family) ** 2
            # Start at either projection with all permutations, not just chart pairs.
            first = {
                (r, ell)
                for r in all_p
                for ell in by_square[images[r]]
                if mul(ell, r) == inv(mul(ell, r)) and mul(r, a, r) == images[ell]
            }
            second = set()
            for ell in all_p:
                for h in by_square[mul(images[ell], a)]:
                    r = mul(h, a)
                    if mul(ell, r) == inv(mul(ell, r)) and images[r] == mul(ell, ell):
                        second.add((r, ell))
            assert first == second == actual
            for r, ell in first:
                failures(y, z, r, ell)
                b, c = roots(r, ell, z)
                assert (r, ell) == coordinates(b, c, y)
                assert b in family and c in family
                verify_relabelling(b, mul(ell, r), z)
                verify_relabelling(c, mul(r, ell), z)
                for d in (z, inv(z), y):
                    assert mul(b, conjugate(d, c), d) == mul(b, d, c)
                pairs += 1
                off += int(b != c)
            for b, c, e in product(family, repeat=3):
                verify_triple(b, c, e, y, z)
                triples += 1
    print(f"n={n} pairs={pairs} off_diagonal={off} triples={triples}")
    return off


if __name__ == "__main__":
    assert sum(test(n) for n in range(1, 6)) > 0
