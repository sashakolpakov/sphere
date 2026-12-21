"""Verify the one-mask substitution and five-turn deficit. Use PYTHONPATH=worklogs."""

from collections import Counter
from random import Random

from verify_higher_roots import perm, size
from verify_modular_edge_phases import count_components
from verify_positive_triple_gadget import identities, replacement
from verify_residue_complements import cycles, inv, mul
from verify_two_rotations_positive_square import compress, role_template, rotation


def check(b, d, flag=False):
    n = sum(i != j for i, j in enumerate(b))
    s, k = n // 2, 3 * n
    old = tuple(i for i, j in enumerate(b) if i != j)
    ix = {x: i for i, x in enumerate(old)}
    mate = tuple(ix[b[x]] for x in old)
    run = []
    gaps = set()
    for i in old:
        j = d[i]
        while b[j] == j:
            j = d[j]
        run.append(ix[j])
        if j != d[i]:
            gaps.add(ix[j])
    h = len(gaps)
    bb, dd, bank, _ = replacement(b, d, [0] * len(b))
    pp, qq, ll, rr = compress(bb, dd, bank)
    assert all(rr) and ll.count(False) == n + h
    assert all(len(c) == 6 for c in cycles(qq))
    # Old active sites occur before all fresh sites in compress().
    old_i = tuple(range(n))
    a = tuple(qq[i] for i in old_i)
    z = tuple(qq[i] for i in a)
    assert sorted(old_i + a + z) == list(range(k))
    E = set(z) | gaps
    for i in old_i:
        assert pp[i] == run[i] and qq[z[i]] == mate[i]
        assert pp[a[i]] == z[i] and pp[z[i]] == a[mate[i]]
    assert {pp[i] for i in range(k) if not ll[i]} == E
    al = mul(qq, qq, inv(pp))
    ga = mul(qq, pp)
    old_z = size(mul(mate, run))
    assert size(ga) == s + old_z and size(al) == n + old_z
    y, z0 = mul(d, b, inv(d)), mul(b, d)
    doubled = size(mul(rotation(pp, ll), rotation(qq, rr)))
    assert size(ga) == size(z0) + s
    assert doubled == size(mul(y, z0)) + 4 * s
    assert count_components(pp, qq) == count_components(b, d)

    a0 = perm(k, *((run[i], z[i]) for i in old_i if run[i] not in gaps))
    assert all(j in E or a0[j] == al[j] for j in range(k))
    assert all(len(set(c) & E) <= 1 for c in cycles(a0))
    g0 = mul(qq, inv(a0), qq, qq)
    j3 = mul(qq, qq, qq)
    for i in old_i:
        j = run[i]
        assert g0[i] == (mate[i] if j in gaps else a[j])
        assert g0[a[mate[j]]] == (a[j] if j in gaps else mate[i])
    parts = count_components(j3, g0)
    assert size(a0) == 4 * s + h and size(g0) <= 3 * s
    assert size(g0) + size(a0) + size(j3) == k + 2 * parts

    def turns(alpha):
        mu = mul(inv(alpha), qq, qq)
        sig = mul(inv(qq), alpha)
        w = tuple(2 * k + i for i in mu) + tuple(k + sig[j] for j in qq) + qq
        c = perm(3 * k, *((i, 2 * k + i, k + sig[i]) for i in E))
        return size(w), mul(c, w)

    cw, q5 = turns(al)
    cw0, q50 = turns(a0)
    assert cw == 3 * s + 2 * old_z and q5 == q50
    assert size(q5) <= cw0 - 2 * s <= 5 * s + h
    if flag:
        m = n // 30
        assert old_z == 13 * m
        if h:
            assert doubled == 62 * m + 2
        assert Counter(map(len, cycles(ga))) == {2: 15 * m, 4: 9 * m, 6: 4 * m}
        assert Counter(map(len, cycles(pp))) == {4: 15 * m, 12: m // 2, 18: 4 * m // 3}
        assert cw + size(q5) < 151 * m < 2 * k + 2
        print(f"{k} active names, cW + cQ5 = {cw + size(q5)}, target {2 * k + 2}.")


def main():
    identities()  # Free-word inverse of each local replacement.
    rng = Random(291)
    for s in range(1, 21):
        for _ in range(10):
            n = 2 * s
            b = [i ^ 1 for i in range(n)]
            d = rng.sample(range(n), n)
            for i in range(n):
                for _ in range(rng.randrange(4)):
                    d.append(d[i])
                    d[i] = len(b)
                    b.append(len(b))
            check(b, d)
    b, d, _, _ = role_template()
    check(b, d, True)
    # Also use actual simultaneous-tree insertions from the profile fixture.
    from verify_two_rotations_positive_square import ids

    y, z = mul(d, b, inv(d)), mul(b, d)
    u, g = ids(y, z), ids(mul(d, b), mul(y, z))
    rng = Random(46709)
    for _ in range(100):
        left, right = u.copy(), g.copy()
        pins = []
        for i in rng.sample(range(len(b)), len(b)):
            if left[i] == left[d[i]] or right[i] == right[d[i]]:
                continue
            pins.append(i)
            for labels in left, right:
                x, y = labels[i], labels[d[i]]
                labels[:] = [x if v == y else v for v in labels]
        if len(pins) + 1 == len(set(u)):
            break
    else:
        raise AssertionError("Missing simultaneous trees")
    b, d = list(b), list(d)
    for i in pins:
        d.append(d[i])
        d[i] = len(b)
        b.append(len(b))
    assert count_components(mul(d, b, inv(d)), mul(b, d)) == 1
    check(b, d, True)
    print("Verified 200 inputs with arbitrary gaps and the four-role template.")


if __name__ == "__main__":
    main()
