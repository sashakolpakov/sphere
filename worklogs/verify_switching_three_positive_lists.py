"""Check tree switches, the four prefix tests, and their approximate version."""

from random import Random

from verify_idempotent_registration_wires import full
from verify_residue_complements import clock, cycles, inv, length, mul, prefix
from verify_six_tree_batches import cc, switch, transitive


def subperm(p, rng):
    # Right multiplication by a transposition internal to one cycle shortens the permutation.
    q = p
    for _ in range(rng.randrange(length(p) + 1)):
        choices = [row for row in cycles(q) if len(row) > 1]
        q = switch(q, [rng.sample(rng.choice(choices), 2)])
    assert prefix(q, p)
    return q


def complete(p, rng):
    rows = cycles(p)
    ports = [rng.choice(c) for c in rows]
    q = switch(p, [(ports[0], j) for j in ports[1:]])
    assert cc(q) == 1 and length(mul(q, inv(p))) == len(rows) - 1
    return q


def plane(p, q):
    return cc(p) + cc(q) + cc(mul(q, inv(p))) == len(p) + 2 and transitive(p, q)


def rank(a, b, d, e):
    n = len(a)
    rows = [
        (i + 1, i + 1 + n, p[i] + 1, q[i] + 1 + n)
        for p, q in ((a, b), (d, e))
        for i in range(n)
    ]
    return full(rows + [(1,), (n + 1,)], 2 * n)


def tree_values(a, b, gamma, delta, rng):
    n = len(a)

    def values(p):
        vals = [None] * n
        for row in cycles(p):
            t = tuple(rng.sample(range(5), 5))
            for j in row:
                vals[j] = t
        return vals

    t = values(mul(a, inv(b)))
    q = values(b)
    h = [mul(inv(t[i]), q[i]) for i in range(n)]
    d0 = mul(delta, gamma)
    for i in range(n):
        assert mul(t[a[i]], h[b[i]]) == q[i] == mul(t[d0[i]], h[gamma[i]])


def check(a, b, d, e, gamma, delta, rng):
    n = len(a)
    r = mul(a, inv(b))
    d0 = mul(delta, gamma)
    f = mul(e, inv(gamma))
    l = mul(b, inv(gamma))
    w = mul(inv(delta), r)
    assert plane(a, b) and prefix(gamma, b) and prefix(delta, r)
    assert prefix(d0, a)
    assert rank(a, b, d0, e) == (cc(f) == 1)
    j = length(mul(d, inv(d0)))
    ok = rank(a, b, d, e)
    pairs = plane(d, e) and plane(mul(inv(a), d), mul(inv(b), e))
    gs = (gamma, inv(delta), inv(l), w)
    assert sum(map(length, gs)) == n - 1
    if not j and cc(f) == 1:
        assert pairs == all(prefix(inv(g), f) for g in gs)
    if ok:
        assert cc(f) <= j + 1
    if not (ok and pairs):
        return
    assert prefix(d, a) and plane(b, e) and plane(mul(b, inv(a)), mul(e, inv(d)))
    assert (
        cc(e) + cc(mul(e, inv(d))) + cc(mul(e, inv(b))) + cc(mul(inv(b), e, inv(d), a))
        == n + 3
    )
    defects = [cc(f) + length(g) - cc(mul(f, g)) for g in gs]
    assert min(defects) >= 0 and sum(defects) <= 4 * (cc(f) - 1) + 2 * j
    f0 = complete(f, rng)
    genus = [1 + length(g) - cc(mul(f0, g)) for g in gs]
    assert all(0 <= x <= y and x % 2 == 0 for x, y in zip(genus, defects, strict=True))
    assert 2 * sum(genus) <= 12 * j


def main():
    rng = Random(743)
    for n in range(1, 21):
        a = clock(n)
        for _ in range(18):
            b = subperm(a, rng)
            r = mul(a, inv(b))
            gamma = subperm(b, rng)
            delta = subperm(r, rng)
            tree_values(a, b, gamma, delta, rng)
            d = mul(delta, gamma)
            parts = [inv(gamma), delta, mul(b, inv(gamma)), inv(mul(inv(delta), r))]
            rng.shuffle(parts)
            f = mul(*parts)
            assert cc(f) == 1 and all(prefix(p, f) for p in parts)
            e = mul(f, gamma)
            check(a, b, d, e, gamma, delta, rng)
            # Assess the same passes at nonzero distance from different templates.
            check(a, b, d, e, subperm(b, rng), subperm(r, rng), rng)
            check(a, b, d, tuple(rng.sample(range(n), n)), gamma, delta, rng)
            check(
                a, b, subperm(a, rng), tuple(rng.sample(range(n), n)), gamma, delta, rng
            )
    print(
        "Checked tree identities, four simultaneous prefixes and approximate switch costs."
    )


if __name__ == "__main__":
    main()
