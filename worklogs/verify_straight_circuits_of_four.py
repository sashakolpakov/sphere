"""Check plane straight-circuit parity and the recovery of a quarter turn."""

from collections import Counter
from random import Random

from verify_extra_permutation_two_strand import components, reduce_letters, test
from verify_residue_complements import from_cycles, inv, mul
from verify_six_tree_batches import cc, transitive


def check(p, m, d=None):
    n = len(m)
    assert transitive(p, m) and cc(p) + cc(mul(p, m)) == n // 2 + 2
    v = mul(inv(p), m, p)
    u = mul(p, m, inv(p))
    assert mul(m, v) == mul(v, m)
    blocks = components(m, v)
    assert all(len(c) == 4 for c in blocks)
    pairs = [(i, j) for i, j in enumerate(m) if i < j]
    ip = inv(p)

    def crossing(a, x):
        total = len(a & x)
        for i, j in pairs:
            hs = (ip[i], i, ip[j], j)
            total += sum(
                (k in a) * (l in x) for h, k in enumerate(hs) for l in hs[h + 1 :]
            )
        return total % 2

    faces = components(p) + components(mul(m, p))
    for a in blocks:
        assert not any(crossing(a, x) for x in faces + blocks)
    number = {x: i for i, c in enumerate(blocks) for x in c}
    b = len(blocks)
    arcs = Counter((number[ip[i]], number[i]) for i, j in pairs)
    assert all(
        (number[ip[i]], number[i]) == (number[ip[j]], number[j]) for i, j in pairs
    )
    for (i, j), a in arcs.items():
        assert (a + arcs[j, i]) % 2 == 0
    delta = components(m, v, u)
    if b >= 3:
        if any(arcs[j, i] != a for (i, j), a in list(arcs.items())):
            assert b == 3 and len(delta) == 3
        else:
            assert len(delta) <= 2
    if d is None:
        return
    s = mul(inv(p), d)
    assert mul(d, d) == m and mul(s, s, s) == tuple(range(n))
    assert mul(s, m, s, m, s, m) == tuple(range(n))
    # Recompute d using only the three known involutions and a slot per orbit.
    restore = {}
    for block in delta:
        i = min(block)
        restore[i] = d[i]
        stack = [i]
        while stack:
            j = stack.pop()
            for a, h in ((m, m), (v, mul(m, u)), (u, mul(m, v))):
                if a[j] not in restore:
                    stack.append(a[j])
                assert restore.setdefault(a[j], h[restore[j]]) == h[restore[j]]
    assert tuple(restore[i] for i in range(n)) == d


def cycle_or_fold(b, fold):
    # Two opposite arcs at each link. Reflecting a 2b-cycle gives the path.
    size = b * (1 + fold)
    p = []
    for i in range(4 * b):
        j = (i // 4 + (1 if i % 2 == 0 else -1)) % size
        slot = 2 * (i % 2) + (i // 2) % 2
        if j >= b:
            j, slot = size - 1 - j, slot ^ 3
        p.append(4 * j + slot)
    check(tuple(p), tuple(i ^ 1 for i in range(4 * b)))


def fixed_sites(n, rng):
    indices = rng.sample(range(n), n)
    seed = [2 * i + rng.randrange(2) for i in indices]
    e = tuple(i ^ 1 for i in range(2 * n))
    a = from_cycles(
        [(i, j, e[i], e[j]) for i, j in zip(seed[::2], seed[1::2], strict=True)]
    )
    assert mul(a, a) == e
    d = len(e)
    names = tuple(range(d))
    f = tuple(i if i in (0, d - 1) else i + (1 if i % 2 else -1) for i in names)
    s = tuple(d + i for i in a) + tuple(2 * d + i for i in inv(a)) + names
    p = tuple(2 * d + i for i in f) + names + tuple(d + i for i in names)
    m = e + tuple(d + i for i in e) + tuple(2 * d + i for i in names)
    turn = mul(p, s)
    assert mul(turn, turn) == m
    assert mul(s, m, s, m, s, m) == mul(s, s, s) == tuple(range(3 * d))
    assert cc(p) == cc(mul(p, m)) == n + 1 and cc(m) == 4 * n
    u = [0] * d
    for k, row in enumerate(components(a), 1):
        i = min(row)
        for _ in range(2):
            u[i] = k
            u[a[i]] = -k
            i = e[i]
    assert all(u) and len(set(map(abs, u))) == n // 2
    val = u + u + [0] * d + [0] * d + u + u
    for count in (0, n, n // 2):
        selected = set(rng.sample(range(n), count))
        c = tuple(e[i] if i // 2 in selected else i for i in names)
        ec = mul(e, c)
        g = (
            ec
            + tuple(d + i for i in mul(a, ec, inv(a)))
            + tuple(2 * d + i for i in names)
        )
        t = mul(inv(p), s, g)
        q = mul(s, s, t, s)
        assert q == tuple(2 * d + i for i in mul(f, ec)) + e + tuple(d + i for i in c)
        assert mul(g, inv(p), q) == names + tuple(
            d + i for i in mul(a, c, inv(a))
        ) + tuple(2 * d + i for i in c)
        passed, rows = test(s, t, g)
        assert passed
        for row in rows:
            evaluated = [val[abs(x) - 1] * (1 if x > 0 else -1) for x in row]
            assert not reduce_letters(k for k in evaluated if k)


def main():
    rng = Random(4923)
    for n in (2, 4, 6, 10, 20, 40):
        fixed_sites(n, rng)
    for b in (*range(3, 15), 25, 34):
        cycle_or_fold(b, False)
        cycle_or_fold(b, True)
    # Opposite axes at each block instead follow one directed triangle.
    p = tuple(4 * ((i // 4 + 1) % 3) + (0, 3, 1, 2)[i % 4] for i in range(12))
    check(p, tuple(i ^ 1 for i in range(12)))
    # Real square roots, including an exchanged pair of regular packets.
    check((3, 1, 2, 0), (1, 0, 3, 2), (3, 2, 0, 1))
    s = tuple(
        4 * (3 * (i // 12) + (i // 4 + 1) % 3) + (0, 2, 3, 1)[i % 4] for i in range(24)
    )
    d = from_cycles(
        [
            (0, 14, 1, 15),
            (2, 18, 3, 19),
            (4, 12, 5, 13),
            (6, 21, 7, 20),
            (8, 23, 9, 22),
            (10, 17, 11, 16),
        ]
    )
    for root in (d, inv(d)):
        check(mul(root, inv(s)), mul(root, root), root)
    print(
        "Verified straight circuits, the doubled paths and cycles, root recovery and the free quotient."
    )


if __name__ == "__main__":
    main()
