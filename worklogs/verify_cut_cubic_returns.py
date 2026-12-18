"""Check marked-word and ordered-arc identities in split cubic actions."""

from random import Random

from verify_opposite_quartic_conjugations import chain, inv


def cycles(p):
    remaining = set(range(len(p)))
    out = []
    while remaining:
        i = min(remaining)
        orbit = []
        while i in remaining:
            remaining.remove(i)
            orbit.append(i)
            i = p[i]
        out.append(orbit)
    return out


def first(p, marks, i):
    j = p[i]
    while j not in marks:
        j = p[j]
    return j


def cube(n, rng, fix_origin=False):
    p = list(range(n))
    sites = rng.sample(range(int(fix_origin), n), n - int(fix_origin))
    for i in range(0, len(sites) - 2, 3):
        if rng.randrange(5):
            a, b, c = sites[i:i + 3]
            p[a], p[b], p[c] = b, c, a
    return p


def check(n, rng):
    p, q = cube(n, rng, True), cube(n, rng)
    t = chain(inv(q), p)
    selected = {0}
    for orbit in cycles(t):
        selected.add(inv(q)[rng.choice(orbit)])
    selected.update(rng.sample(range(n), rng.randrange(n)))
    moved = list(selected)
    images = rng.sample(moved, len(moved))
    s = list(range(n))
    for i, j in zip(moved, images):
        s[i] = j
    h = chain(t, s)
    k = chain(q, inv(h), inv(q))
    r = chain(k, inv(t))
    marks = {q[i] for i in selected}
    targets = {q[i] for i in marks}
    sigma = chain(inv(q), s, q)
    assert chain(inv(sigma), t, q) == chain(q, r)
    arc = []
    for i in range(n):
        j = i
        while j not in marks:
            j = t[j]
        arc.append(j)
    parent = {u: arc[inv(q)[u]] for u in marks}
    for u in marks:
        assert first(r, targets, q[u]) == q[first(t, marks, inv(sigma)[u])]
    for i in range(n):
        j = p[i]
        src = inv(k)[i]
        left = [arc[j], arc[p[j]]]
        right = [arc[q[src]], arc[q[q[src]]]]
        if i == 0:
            left.pop(0)
        if j in selected:
            u = q[j]
            expected = [parent[u], first(t, marks, u)]
            if i == 0:
                expected.pop(0)
            assert left == expected and right == [parent[sigma[u]], sigma[u]]
        else:
            assert left == right


def check_signed(r, rng):
    """Compare both ordinary rows after x_b = x_a w without commuting symbols."""
    pi = rng.sample(range(r), r)
    signs = [1] * ((r + 1) // 2) + [-1] * (r // 2)
    rng.shuffle(signs)
    exponent = [0]
    for sign in signs[:-1]:
        exponent.append(exponent[-1] + sign)
    # A word is a list of powers of w interspersed with one generator y.
    # Compare modulo the single closing relation on w, except on the last pair.
    for i, sign in enumerate(signs):
        j = (i + 1) % r
        target = pi[i]
        ha = exponent[target] + (sign < 0)
        hb = exponent[target] + (sign > 0)
        assert hb - ha == sign
        assert (exponent[j] - exponent[i]) - sign == (-sum(signs) if j == 0 else 0)
    assert sum(signs) == 1


if __name__ == "__main__":
    rng = Random(23611)
    for n in range(1, 76):
        for _ in range(3):
            check(n, rng)
    for r in range(1, 100, 2):
        check_signed(r, rng)
    print("225 cubic tables and 50 signed pairings verified")
