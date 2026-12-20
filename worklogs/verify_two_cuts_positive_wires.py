"""Check the three pair rotations and the two cuts on the positive wires."""

from itertools import combinations, product
from random import Random

from verify_batched_rotation_faces import cyclic_reduce, invert_word
from verify_idempotent_registration_wires import full
from verify_residue_complements import clock, from_cycles, inv, mul
from verify_six_tree_batches import cc, summary, transitive


def tables(a, b, d, e):
    n = len(a)
    bi = inv(b)
    c = tuple(range(n, 2 * n)) + tuple(2 * n + j for j in bi) + tuple(d)
    s = tuple(range(2 * n, 3 * n)) + mul(a, bi) + tuple(n + j for j in e)
    for i in range(n):
        assert (c[n + b[i]], s[n + b[i]]) == (2 * n + i, a[i])
        assert (c[2 * n + i], s[2 * n + i]) == (d[i], n + e[i])
    return c, s


def face_count(rows, start, n):
    m = len(rows)
    rotations = []
    for i in range(n):
        first = rows[start + i]
        second = rows[(start + n + i) % m]
        rotations.extend(
            (tuple(x - 1 for x in first), tuple(x - 1 + m for x in reversed(second)))
        )
    rot = from_cycles(rotations)
    mate = tuple((i + m) % (2 * m) for i in range(2 * m))
    return cc(mul(rot, mate)), transitive(rot, mate)


def redundancy(rows, n, root, other):
    """Keep root as the omitted equation while contracting a tree."""
    m = len(rows)
    part = {root // n, other}
    words = {
        i: row if i // n != other else invert_word(row)
        for i, row in enumerate(rows)
        if i // n in part
    }
    assert len(words) == 2 * n and root // n != other
    owner = {x: i for i, row in words.items() for x in row}
    assert len(owner) == 2 * m
    merged = words.pop(root)
    while words:
        j = next(i for i, x in enumerate(merged) if owner[-x] in words)
        x = merged[j]
        leaf = words.pop(owner[-x])
        t = leaf.index(-x)
        merged = merged[j + 1 :] + merged[:j] + leaf[t + 1 :] + leaf[:t]
    assert not cyclic_reduce(merged)


def readback(u, v, root, second_bank, layer, expected_c, expected_s):
    """Use one bank choice, the fixed point matching and one layer choice."""
    m = len(u) // 2
    banks = {root: 0}
    stack = [root]
    while stack:
        i = stack.pop()
        for j, k in [(v[i], banks[i]), (u[i], banks[i] ^ int(u[i] != i))]:
            if j not in banks:
                stack.append(j)
            assert banks.setdefault(j, k) == k
    assert len(banks) == 2 * m
    pair = list(u)
    for i, j in second_bank:
        assert u[i] == i and u[j] == j and banks[i] == 0 and banks[j] == 1
        pair[i], pair[j] = j, i
    vi = inv(v)
    known = {root: layer[root]}
    todo = [root]
    while todo:
        i = todo.pop()
        assert banks[i] == 0
        c = pair[vi[pair[i]]]
        s = vi[i]
        assert (c, s) == (expected_c[i], expected_s[i])
        for j, a in ((c, 1), (s, -1)):
            if j not in known:
                todo.append(j)
            assert known.setdefault(j, (known[i] + a) % 3) == layer[j]
    assert len(known) == m


def cuts(c, s, rng, all_cuts=False):
    m = len(s)
    n = m // 3
    rows = [(i + 1, c[i] + 1, s[i] + 1) for i in range(m)]
    faces = [face_count(rows, k * n, n) for k in range(3)]
    score = cc(mul(c, s)) + cc(mul(c, c, inv(s))) + cc(mul(s, s, inv(c)))
    assert sum(x for x, _ in faces) == score
    rank = full(rows + [(1,), (n + 1,)], m)
    if rank:
        assert all(ok for _, ok in faces)
        assert score <= m + 6
    u0 = tuple(range(m, 2 * m)) + tuple(range(m))
    v = inv(s) + tuple(m + j for j in inv(c))
    vi = inv(v)
    p0 = mul(u0, vi)
    w0 = mul(u0, vi, vi, u0, v)
    assert cc(p0) + cc(w0) == score
    for i, j in combinations(range(3), 2):
        for h, k in (
            product(range(n), repeat=2)
            if all_cuts
            else [(rng.randrange(n), rng.randrange(n))]
        ):
            a, b = i * n + h, j * n + k
            u = list(u0)
            for z in (a, b):
                u[z] = z
                u[z + m] = z + m
            u = tuple(u)
            p, q = mul(u, vi), mul(vi, u, v)
            assert cc(q) == cc(u) == m + 2
            assert cc(p) == cc(p0) - 2 and cc(mul(p, q)) == cc(w0) - 4
            assert mul(v, v) == mul(inv(p), v, q)
            assert mul(p, v) == u
            raw = [(v[z] + 1, z + 1, -u[z] - 1) for z in range(2 * m)]
            reduced = [row for z, row in enumerate(rows) if z not in (a, b)]
            pins = [(a + 1,), (b + 1,)]
            assert full(raw, 2 * m) == full(reduced + pins, m)
            if n <= 3:
                assert summary(2 * m, raw) == summary(m, reduced + pins)
            if rank and score == m + 6:
                redundancy(rows, n, a, 3 - i - j)
                redundancy(rows, n, b, 3 - i - j)
                assert full(reduced + pins, m)
                assert transitive(u, v) and transitive(p, q)
                assert cc(p) + cc(q) + cc(mul(p, q)) == 2 * m + 2
                if n <= 3:
                    assert summary(m, rows + pins) == summary(m, reduced + pins)
                perm = tuple(rng.sample(range(2 * m), 2 * m))
                back = inv(perm)
                readback(
                    mul(perm, u, back),
                    mul(perm, v, back),
                    perm[rng.randrange(m)],
                    [(perm[z], perm[z + m]) for z in (a, b)],
                    {perm[z]: z // n for z in range(m)},
                    {perm[z]: perm[c[z]] for z in range(m)},
                    {perm[z]: perm[s[z]] for z in range(m)},
                )
    return rank and score == m + 6


def main():
    rng = Random(841)
    for r in (1, 2, 3, 4, 5, 11, 25):
        # Each list differs from the first by just one full cycle, on
        # the two different types. The two full cycles are inverses.
        c = clock(r)
        e = tuple(range(r))
        assert cuts(*tables(c, e, e, inv(c)), rng, r <= 5)
    for r in range(2, 8):
        for _ in range(18):
            cuts(*tables(*(rng.sample(range(r), r) for _ in range(4))), rng)
    print(
        "Three rotations, redundant relators, two-cut ranks and reconstruction verified."
    )


if __name__ == "__main__":
    main()
