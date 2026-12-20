"""Check the twelve new sites in the positive triple test."""

from collections import Counter
from random import Random

from verify_cross_cycle_label_exchanges import reduced_group, s3_homs
from verify_modular_edge_phases import count_components, rank
from verify_residue_complements import clock, cycles, from_cycles, inv, mul
from verify_reversing_the_poles import back, times
from verify_three_active_roles import canonical

LOCAL = (*range(10), 12, 13)
LEFT = (0, 12, 2, 1, 13, 3)
RIGHT = (4, 6, 9, 5, 7, 8)
SWAP = (4, 5, 6, 7, 0, 1, 2, 3, 10, 11, 8, 9, 12, 13)
D0 = from_cycles((LEFT, RIGHT, (10,), (11,)))
ROLES = (
    (0, 2, 4, 26, 28, 23, 21, 19, 25),
    (1, 6, 8, 10, 5, 3),
    (7, 24, 12, 14, 16, 29, 27, 11, 9),
    (13, 18, 20, 22, 17, 15),
)


def paths():
    # Exit immediately upon B reaching either exterior site.
    step = (D0, inv(D0), mul(D0, D0))
    table = []
    for i in (10, 11):
        for phase in range(3):
            x, j = i, phase
            row = []
            while True:
                x = SWAP[x]
                row.append(x)
                if x in (10, 11):
                    break
                x = step[j][x]
                if j:
                    j = 3 - j
                assert len(row) < 6
            assert x != i and j == phase
            table.append(tuple(row))
    assert table == [
        (8, 0, 12, 6, 11),
        (8, 3, 12, 4, 11),
        (8, 2, 12, 5, 11),
        (9, 1, 13, 7, 10),
        (9, 2, 13, 5, 10),
        (9, 3, 13, 4, 10),
    ]
    z, yz = mul(SWAP, D0), mul(SWAP, inv(D0), SWAP, D0, D0)

    def internal(p):
        return [row for row in cycles(p) if set(row).isdisjoint((10, 11))]

    assert internal(z) == [(2, 5, 3, 4)]
    assert internal(yz) == [(0,), (1,), (6,), (7,)]


def identities():
    # The old pair values and successor at i are free symbols s and p.
    s, p = (1,), (2,)
    q = times(s, p)
    r, w = back(q), times(back(q), s)
    u = (r, w, back(r), back(w), back(r), back(w), r, w, back(s), s, s, back(s), (), ())
    h = list(u)
    h[10], h[11] = p, q
    for i in range(14):
        j = SWAP[i]
        assert u[j] == back(u[i])
        assert times(u[i], h[D0[i]]) == h[D0[j]]
    # Conversely use x=r^-1,y=w^-1,w=r s and t=w^-1 r.
    s, r = (1,), (2,)
    w = times(r, s)
    t = times(back(w), r)
    p = times(back(s), back(r))
    q = times(back(t), back(w))
    assert t == back(s) and q == times(s, p)


def replacement(b, d, bank):
    marks = {}
    bb, dd, h = list(b), list(d), list(bank)
    for i, j in enumerate(b):
        if j <= i or h[i] != h[j]:
            continue
        loc = dict(zip(LOCAL, range(len(bb), len(bb) + 12)))
        marks.update({idx: k for k, idx in loc.items()})
        loc.update({10: i, 11: j})
        for t in LOCAL:
            bb.append(loc[SWAP[t]])
            dd.append(loc[D0[t]])
            h.append(h[i] ^ (t in RIGHT))
        bb[i], bb[j] = loc[8], loc[9]
    return tuple(bb), tuple(dd), tuple(h), marks


def rename(p, perm):
    return mul(perm, p, inv(perm))


def readback(b, d, marks):
    fresh = set()
    old = [i for i in range(len(b)) if i not in marks]
    restore = list(b)
    for root, t in marks.items():
        if t != 0:
            continue
        found = {}
        for start, order in ((root, LEFT), (b[root], RIGHT)):
            v = start
            for j in order:
                assert v not in fresh and marks[v] == j
                fresh.add(v)
                found[j] = v
                v = d[v]
            assert v == start
        i, j = b[found[8]], b[found[9]]
        assert i not in marks and j not in marks
        restore[i], restore[j] = j, i
    assert fresh == set(marks)
    return {i: (restore[i], d[i]) for i in old}


def check(b, d, bank, rng):
    assert all(bank[d[i]] == x for i, x in enumerate(bank))
    bb, dd, h, marks = replacement(b, d, bank)
    r = len(marks) // 12
    n = len(bb)
    y, z = mul(d, b, inv(d)), mul(b, d)
    yy, zz = mul(dd, bb, inv(dd)), mul(bb, dd)
    assert mul(bb, yy, bb) == mul(zz, bb, inv(zz))
    assert mul(yy, dd, zz) == mul(dd, dd)
    assert count_components(y, z) == count_components(yy, zz)
    for a, c, delta in ((y, yy, 7), (z, zz, 1), (mul(y, z), mul(yy, zz), 4)):
        assert len(cycles(c)) == len(cycles(a)) + delta * r
    assert max(map(len, cycles(zz))) <= 5 * max(map(len, cycles(z)))
    perm = tuple(rng.sample(range(n), n))
    restore = readback(
        rename(bb, perm), rename(dd, perm), {perm[i]: t for i, t in marks.items()}
    )
    assert restore == {perm[i]: (perm[j], perm[d[i]]) for i, j in enumerate(b)}
    # Use bank signs to read the claimed positive list from the moving labels.
    letters = [()] * n
    count = 0
    for i, j in enumerate(bb):
        assert h[i] == h[dd[i]]
        assert (h[i] != h[zz[i]]) == (bb[zz[i]] != zz[i])
        if i != j and h[i] == 0:
            assert h[j] == 1
            count += 1
            letters[i], letters[j] = (count,), (-count,)
    assert count == sum(i < j for i, j in enumerate(b)) + 5 * r
    rows = [
        letters[i] + letters[dd[i]] + back(letters[dd[j]])
        for i, j in enumerate(bb)
        if h[i] == 0 and j != i
    ]
    assert all(1 <= len(row) <= 3 and min(row) > 0 for row in rows)
    x = [letters[j] for j in dd]
    raw = [x[i] + x[dd[i]] + back(x[zz[i]]) for i in range(n)]
    assert Counter(w for w in map(canonical, raw) if w) == Counter(
        map(canonical, rows * 2)
    )
    native = [(i + 1, d[i] + 1, -z[i] - 1) for i in range(len(b))]
    assert len(b) - rank(native) == count - rank(rows)
    if len(b) <= 6:
        assert s3_homs(*reduced_group(len(b), native)) == s3_homs(
            *reduced_group(count, rows)
        )
    return r


def main():
    paths()
    identities()
    rng = Random(224621)
    total = 0
    for n in range(2, 31):
        base = tuple(i ^ 1 if (i ^ 1) < n else i for i in range(n))
        d = clock(n)
        y, z = mul(d, base, inv(d)), mul(base, d)
        assert count_components(y, z) == 1 + n % 2
        assert sum(
            len(cycles(p)) for p in (y, z, mul(y, z))
        ) == n + 2 * count_components(y, z)
        total += check(base, d, (0,) * n, rng)
        for _ in range(9):
            d = tuple(rng.sample(range(n), n))
            bank = [0] * n
            for row in cycles(d):
                v = rng.randrange(2)
                for i in row:
                    bank[i] = v
            b = rename(base, tuple(rng.sample(range(n), n)))
            total += check(b, d, bank, rng)
    bank = [int(i in ROLES[1] or i in ROLES[3]) for i in range(30)]
    b = tuple(i ^ 1 for i in range(30))
    assert [i for i in range(0, 30, 2) if bank[i] == bank[i + 1]] == [24, 26, 28]
    assert check(b, from_cycles(ROLES), bank, rng) == 3
    print(
        f"Verified the free word identities, all paths and {total + 3} replacements with readback."
    )


if __name__ == "__main__":
    main()
