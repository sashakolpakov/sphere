"""Test both orders, word projection and cost in the four-name insertion."""

from random import Random

from verify_fixed_noncrossing_mother import cycles as count
from verify_fixed_noncrossing_mother import step
from verify_one_walk_free_group import mul
from verify_shift_four_plane_pairs import cycles


def cycle(a):
    return dict(zip(a, a[1:] + a[:1]))


def perm(s, p, active):
    a, b = (cycle([i for i in c if i in active]) for c in (s, p))
    return a, b, {i: a[b[i]] for i in a}


def orbits(q):
    return list(cycles(q))


def word(w, pi, pins=None):
    pins = pins or {}
    return mul([j for i in w for j in [-pins.get(i, i), pins.get(pi[i], pi[i])]])


def native(s, p, rows):
    """Check the bipartite rotation test, including opposite orders."""
    links = [{}, {}]
    incoming = {i: [[], [], []] for i in s}
    outgoing = {i: [[], [], []] for i in s}
    index = 0
    for k, lst in enumerate(rows):
        for a, w in lst:
            _, pi, q = perm(s, p, a)
            assert cycle(w) == {i: q[i] for i in w}
            first = index
            end = index + 2 * len(w)
            for i in w:
                step(links[0], index, index + 1)
                step(links[1], index + 1, index + 2 if index + 2 < end else first)
                incoming[i][k].append(index)
                outgoing[pi[i]][k].append(index + 1)
                index += 2
    rotations = {}
    for i in s:
        a, b = incoming[i], outgoing[i]
        seq = a[0] + a[1][::-1] + b[1] + b[0] + b[2][::-1] + a[2]
        assert len(a[0]) == len(b[0]) == 1
        rotations.update(cycle(seq))
    back = {j: i for i, j in rotations.items()}
    for r, j in zip((rotations, back), links):
        assert count(r) + count(j) + count({i: r[j[i]] for i in j}) == index + 2


def trial(n, rng):
    s = list(range(1, n + 1))
    p = rng.sample(s, n)
    left = rng.sample(s, n)
    right = rng.sample(s, n)
    k0 = rng.randrange(1, n + 1)
    a = set(left[:k0])
    b = rng.choice(sorted(a))
    t = rng.choice(s)

    def pred(z):
        j = p.index(t)
        while p[j] not in z:
            j -= 1
        return p[j]

    u, q, d, r = range(n + 1, n + 5)
    extra = {u, q, d, r}
    ss = s.copy()
    ss[b:b] = [q, u, d, r]
    pp = p.copy()
    pos = p.index(b)
    pp[pos:pos] = [r, d]
    pos = pp.index(t) + 1
    pp[pos:pos] = [u, q]
    h, _, f = perm(s, p, a)
    v = h[b]
    seg = []
    while v not in seg:
        seg.append(v)
        if v == pred(a):
            break
        v = f[v]
    else:
        return False
    _, pi, ff = perm(ss, pp, a | {u})
    assert cycle(seg) == {i: ff[i] for i in seg}
    assert word(seg, pi)[-1] == u
    pins = {r: b, d: b, q: u}

    def extend(old, e, register=False):
        _, oldpi, _ = perm(s, p, e)
        _, newpi, z = perm(ss, pp, e | extra)
        w = []
        for i in old:
            w.append(i)
            if i == pred(e):
                w.extend([d, q])
        assert z[r] == r and z[u] == u
        assert cycle(w) == {i: z[i] for i in w}
        assert word(old, oldpi) == word(w, newpi, pins)
        if register:
            assert not word([r], newpi, pins)
            assert not word([u], newpi, pins)
        return w

    registration = [
        (set(ss), extend(row, set(s), True)) for row in orbits(perm(s, p, s)[2])
    ]
    registration.extend([(set(ss), [r]), (set(ss), [u])])
    rr = []
    ll = []
    charged = 0
    h = 0
    for j in range(1, n + 1):
        for side, order in ((ll, left), (rr, right)):
            e = set(order[:j])
            for row in orbits(perm(s, p, e)[2]):
                if rng.randrange(2):
                    charged += len(row)
                    if side is ll and j > k0:
                        h += pred(e) in row
                        side.append((e | extra, extend(row, e)))
                    else:
                        side.append((e, row))
        if j == k0:
            ll.append((a | {u}, seg))
    for more, i in (({d}, d), ({d, r}, r), (extra, u)):
        e = set(s) | more
        _, pi, z = perm(ss, pp, e)
        assert z[i] == i
        assert not word([i], pi, pins)
        rr.append((e, [i]))
    assert sum(len(row) for _, row in ll + rr) == charged + len(seg) + 3 + 2 * h
    native(ss, pp, [registration, ll, rr])
    return t not in a


def main():
    rng = Random(4051)
    cases = [trial(n, rng) for n in (1, 2, 3, 6, 10, 15) for _ in range(12)]
    assert any(cases)
    print(
        "Verified activations, free-word projections, rotation counts and cost including inactive gaps."
    )


if __name__ == "__main__":
    main()
