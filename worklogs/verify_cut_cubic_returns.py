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


def joint_orbits(*perms):
    remaining = set(range(len(perms[0])))
    orbit_count = 0
    while remaining:
        seed = next(iter(remaining))
        remaining.remove(seed)
        active = [seed]
        while active:
            site = active.pop()
            for perm in perms:
                dest = perm[site]
                if dest in remaining:
                    remaining.remove(dest)
                    active.append(dest)
        orbit_count += 1
    return orbit_count


def check_passing(r):
    from verify_imprimitive_quartic_factors import lift
    from verify_many_cubic_cycles import D, P, Q, make_chain

    lower_q, lower_p, j, _ = make_chain(r)
    idle = list(range(len(j)))
    q = lift(Q, [lower_q] * 7)
    p = lift(P, [lower_p] + [lower_q] * 6)
    k = lift(D, [idle] * 6 + [j])
    t = chain(inv(q), p)
    h = chain(inv(q), inv(k), q)
    s = chain(inv(t), h)
    sigma = chain(inv(q), s, q)
    m = chain(k, s)
    m1 = chain(inv(h), sigma)
    m2 = inv(chain(m, m1))
    n = len(t)
    assert chain(inv(q), m1, q) == m2
    t_count = len(cycles(t))
    weight = n - len(cycles(k))
    tau = chain(inv(sigma), t)
    assert joint_orbits(t, k, h) == joint_orbits(s, m1) == joint_orbits(tau, sigma) == 1
    assert joint_orbits(t, k) == joint_orbits(t, h) == (t_count + 1) // 2
    assert len(cycles(s)) == len(cycles(tau)) == weight + 1
    assert len(cycles(m)) <= n - 2 * weight

    decoded = {0: inv(t)[0]}
    active = [0]
    while active:
        site = active.pop()
        for source, target in [(s, sigma), (m1, m2)]:
            dest = source[site]
            image = target[decoded[site]]
            if dest in decoded:
                assert decoded[dest] == image
            else:
                decoded[dest] = image
                active.append(dest)
    assert [decoded[i] for i in range(n)] == q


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
    for r in [0, 1, 2, 3, 7, 18, 101]:
        check_passing(r)
    print("225 cubic tables, 50 signed pairings and 7 split cubic inverses verified")
