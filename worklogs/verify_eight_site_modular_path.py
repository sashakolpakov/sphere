"""Verify the augmentation by one slot per pole and the fixed path of length 16g."""

from collections import Counter
from itertools import product

from verify_extra_turn_pairs import four_poles
from verify_four_involutions_modular_path import around, pair_maps, remove, repaired
from verify_residue_complements import cycles, from_cycles, inv, mul, prefix
from verify_reversing_the_poles import matching, rotation
from verify_three_active_roles import canonical, ids, path, two
from verify_two_roles_positive_lists import system


def mixed(a, lam, mu):
    # Choose one direction of each word in these small fixtures.
    opts = []
    for row in cycles(mul(a, mu)):
        if min(row) < min(mu[i] for i in row):
            opts.append([row, tuple(mu[i] for i in row)])
    for oriented in product(*opts):
        entries = {i for r in oriented for i in r}
        if all(0 < len(set(r) & entries) < 3 for r in cycles(lam)):
            return [int(i in entries) for i in range(len(lam))]
    raise AssertionError("no mixed direction")


def augment(lam, a, mu):
    n = len(a)
    assert mul(mu, lam, mu) == inv(lam)
    assert len(cycles(mul(lam, a))) == n // 6 + 2
    bits = mixed(a, lam, mu)
    assert all(bits[i] != bits[mu[i]] and bits[i] != bits[a[i]] for i in range(n))
    candidates = Counter()
    for i, b in enumerate(bits):
        candidates[lam[i] if b else i] += 1
    keep = sorted(i for i in candidates if candidates[i] == 1)
    assert all(len(set(r) & set(keep)) == 1 for r in cycles(lam))
    extra = {i: n + j for j, i in enumerate(keep)}
    m = n + len(extra)
    u = list(mu)
    t = list(a) + [None] * len(extra)
    pred = inv(lam)
    for i in keep:
        u.append(extra[mu[pred[i]]])
        bits.append(1 - bits[i])
    orders = []
    for face in cycles(mul(lam, a)):
        new = [extra[i] for i in face if i in extra]
        assert len(new) % 2 == 0
        for r, s in zip(new[::2], new[1::2], strict=True):
            t[r] = s
            t[s] = r
    for c in cycles(lam):
        orders.append(
            tuple(j for i in c for j in ([extra[i], i] if i in extra else [i]))
        )
    w = from_cycles(orders)
    t, u = tuple(t), tuple(u)
    assert mul(u, w, u) == inv(w)
    assert all(bits[k[i]] != bits[i] for i in range(m) for k in (w, u, t))
    assert len(cycles(mul(w, t))) == m // 2 + 2 - n // 3
    return w, t, u, bits


def assignments(q, r, t, lab, bits):
    m = len(bits)
    parts = {j: [i for i in range(2 * m) if lab[i] == j] for j in set(lab)}
    ends = {lab[i] for i in range(2 * m) if i == q[i] or i == r[i]}
    assert len(ends) == 2
    for i, z in parts.items():
        assert len(z) == 8
        for j, w in parts.items():
            if i == j:
                assert all(
                    any(k == s or d[s] != k for k, s in d.items())
                    for d in pair_maps(q, r, z, w)
                )
                continue
            if (i in ends) != (j in ends):
                continue
            opts = pair_maps(q, r, z, w)
            exact = [d for d in opts if all((k < m) == (v < m) for k, v in d.items())]
            flip = [
                d
                for d in exact
                if all(bits[k] != bits[v] for k, v in d.items() if k < m)
            ]
            assert (len(opts), len(exact), len(flip)) == (
                (2, 1, 1) if i in ends else (8, 4, 2)
            )
            if lab[t[z[0]]] == j:
                assert {k: t[k] for k in z} in flip


def check(oldlam, olda, oldmu):
    lam, a, mu, bits = augment(oldlam, olda, oldmu)
    m = len(lam)
    b = repaired(path(a, lam))
    p = two(a, b)
    full = tuple((i + m) % (2 * m) for i in range(2 * m))
    t = two(mu, mul(mu, lam))
    star = mul(t, full, t)
    assert mul(star, full) == two(lam, inv(lam))
    assert len(cycles(mul(star, full, p))) == m + 2
    for i in range(m):
        q = remove(full, i)
        r = mul(t, q, t)
        y = mul(q, p)
        assert len(cycles(y)) == 1 and prefix(r, y)
        assert len(cycles(mul(r, q, p))) == m
        assert len(set(ids(p, q))) == 1
        lab = ids(q, r)
        assert all(k == 8 for k in Counter(lab).values())
    assignments(q, r, t, lab, bits)
    # Read back the large orbit without using the deleted pair.
    h = mul(repaired(r), repaired(q))
    blocks = ids(h, p)
    large = [i for i, v in enumerate(blocks) if blocks.count(v) == m]
    assert large == list(range(m))
    poles = cycles(h[:m])
    names = {}
    mate = {}
    for j, c in enumerate(poles):
        for k in c:
            mate[k] = j
    drop = set()
    for j, c in enumerate(poles):
        if j in names:
            continue
        names[j] = 1 + len(names) // 2
        names[mate[t[c[0]]]] = -names[j]
        [v] = [k for k in c if k >= len(olda)]
        drop.update([v, t[v]])
    assert drop == set(range(len(olda), m))
    assert tuple(p[: len(olda)]) == olda and tuple(t[: len(oldmu)]) == oldmu
    assert from_cycles([tuple(i for i in c if i not in drop) for c in poles]) == oldlam
    labels = [names[mate[i]] for i in large]
    # Directly reduce the two positive lists on the fixed full order.
    orbit = cycles(mul(q, p))[0]
    pp, qq = (mul(inv(orbit), h, orbit) for h in (mul(p, t), mul(p, q, p)))
    _, _, _, rows = system(pp, qq)
    signs = {}
    for z, c in enumerate(cycles(mul(inv(pp), qq, pp)), 1):
        [signs[z]] = {labels[orbit[i] % m] for i in c}
    words = Counter()
    for _, _, row in rows:
        w = canonical(tuple(signs[z] for z in row))
        if w:
            words[w] += 1
    assert words == around(a, mu, labels)
    old = around(olda, oldmu, labels)
    assert around(p, t, labels * 2) == around(a, mu, labels)
    assert not (old - around(a, mu, labels))
    uses = Counter(
        abs(labels[i]) for c in cycles(mul(a, mu)) if c[0] in drop for i in c
    )
    assert len(uses) == m // 8 and set(uses.values()) == {2}


if __name__ == "__main__":
    check(*four_poles(0, 1))
    for rows in [
        ((1, 2, -3),),
        ((1, 2, 4), (3, 5, -6)),
        ((1, 4, 7), (2, 5, 8), (3, -9, 6)),
        ((-1, 4, 7), (10, 8, 6), (2, 11, 9), (12, 3, 5)),
    ]:
        n = 3 * len(rows)
        check(
            rotation(n, True),
            matching(rows, n),
            tuple((j + n) % (2 * n) for j in range(2 * n)),
        )
    print(
        "Verified the even face counts, eight-site components, phase restrictions and recovery"
    )
