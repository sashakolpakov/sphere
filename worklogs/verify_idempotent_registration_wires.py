"""Check the all-positive idempotent wires and the packet decoder."""

from random import Random

from verify_paired_registration_wires import ROT, paired, read
from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_six_tree_batches import cc, summary, transitive


def orbits(u, v):
    left = set(range(len(u)))
    while left:
        seen = set()
        stack = [min(left)]
        while stack:
            i = stack.pop()
            if i not in seen:
                seen.add(i)
                stack.extend((u[i], v[i]))
        left -= seen
        yield seen


def segments(p, marks):
    out = {}
    for i in marks:
        seq = [i]
        j = p[i]
        while j not in marks:
            seq.append(j)
            j = p[j]
        out[i] = tuple(seq)
    assert sum(map(len, out.values())) == len(p)
    return out


def induced(p, marks):
    out = list(range(len(p)))
    for i, seg in segments(p, marks).items():
        out[i] = p[seg[-1]]
    return tuple(out)


def reverse_order(f, roots):
    parts = []
    for c in cycles(f):
        r = tuple(i for i in reversed(c) if i in roots)
        if r:
            parts.append(r)
        parts.extend((i,) for i in c if i not in roots)
    return from_cycles(parts)


def full(rows, n):
    piv = {}
    for row in rows:
        x = 0
        for i in row:
            x ^= 1 << (abs(i) - 1)
        while x:
            k = x.bit_length()
            if k not in piv:
                piv[k] = x
                break
            x ^= piv[k]
    return len(piv) == n


def decode(p, v, roots, heads, seed):
    """No access to f or to the unrevealed packet assignments."""
    src = segments(p, heads)
    dst = segments(v, roots)
    nxt = induced(p, heads)
    prev = inv(nxt)
    first = {i: i for i in heads}
    assigned = dict(seed)
    while True:
        size = (len(first), len(assigned))
        for r in roots & first.keys():
            assert assigned.setdefault(prev[first[r]], r) == r
        for h, r in assigned.items():
            assert first.setdefault(r, nxt[h]) == nxt[h]
            for a, b in zip(src[h][1:], dst[r][1:], strict=True):
                if b in first:
                    assert first.setdefault(a, first[b]) == first[b]
                if a in first:
                    assert first.setdefault(b, first[a]) == first[a]
        if size == (len(first), len(assigned)):
            break
    out = [None] * len(p)
    for h, r in assigned.items():
        for a, b in zip(src[h], dst[r], strict=True):
            out[a] = b
    return tuple(out), set(range(len(p))) - first.keys()


def check_split(u, v, p, f, heads, roots, drop, rank):
    # Rotate the heads, then assign packets by their original heads.
    src = segments(p, heads)
    dst = segments(v, roots)
    nxt = induced(p, heads)
    adjusted = {h: (nxt[h],) + seg[1:] for h, seg in src.items()}
    out = [None] * len(p)
    for h, seg in adjusted.items():
        for i, j in zip(seg, dst[f[h]], strict=True):
            out[i] = j
    assert tuple(out) == u
    remaining = {j for r, seg in dst.items() if len(seg) not in drop for j in seg}
    # One crossing per external position, with a label for the two sites
    # matched there. Each path edge adds two more crossings.
    labels = {}
    internal = []
    count = 0
    for seq in dst.values():
        k = len(seq)
        if k in drop:
            continue
        for i, j in enumerate(seq):
            labels[j] = count + max(0, min(i - 1, k - 3))
        for i in range(k - 3):
            internal.append((count + i, count + i + 1))
        count += max(1, k - 2)
    columns = [
        tuple(labels[j] for j in row if j in remaining)
        for row in cycles(u)
        if remaining.intersection(row)
    ]
    rows = [[] for _ in range(count)]
    for j, col in enumerate(columns + internal, 1):
        for i in col:
            rows[i].append(j)
    assert all(1 <= len(r) <= 3 for r in rows)
    assert sum(len(r) == 3 for r in rows) == sum(
        max(0, len(seg) - 2) for seg in dst.values() if len(seg) not in drop
    )
    if rank or not drop:
        assert full(rows, count) == rank


def check(u, v, roots, l, canonical=False):
    n, q = len(u), len(roots)
    f = mul(l, u)
    back = inv(f)
    dst = segments(v, roots)
    owner = {i: r for r, seq in dst.items() for i in seq}
    g = [owner[j] for j in f]
    order = [back[i] for seq in dst.values() for i in seq]
    wires = paired(f, g, order, [1] * n, [1] * n)
    f1, orders, eps, delta = read(wires)
    assert tuple(f1) == f and eps == delta == [1] * n
    assert roots == {r for r, z in enumerate(orders) if z}
    assert all(orders[r][0] == back[r] for r in roots)
    assert from_cycles([tuple(f[i] for i in orders[r]) for r in roots]) == v
    assert induced(f, roots) == l and mul(inv(l), f) == u

    rot = from_cycles([tuple(x + 8 * i for x in row) for i in range(n) for row in ROT])
    mu = from_cycles([edge for a, b in wires for edge in zip(a, b, strict=True)])
    face = mul(rot, mu)
    p = mul(back, l, v, f)
    assert p == mul(inv(u), v, l, u)
    assert cc(p) == cc(f)
    assert transitive(rot, mu) == transitive(p, v)
    assert cc(face) == cc(f) + q + cc(mul(inv(v), p))
    # Follow slots directly to check the orientation and the two first returns.
    first = induced(
        face,
        {8 * i + 2 for i in range(n)}
        | {8 * i + 4 for i in range(n)}
        | {8 * back[r] + 7 for r in roots},
    )
    for i in range(n):
        assert first[8 * i + 2] == 8 * p[i] + 2
        assert first[8 * i + 4] == 8 * inv(p)[v[i]] + 4
    assert all(first[8 * back[r] + 7] == 8 * back[r] + 7 for r in roots)
    comm = mul(u, inv(v), inv(u), v)
    assert cc(mul(comm, l)) == cc(mul(inv(v), p))
    alphabet = {r: k + 1 for k, r in enumerate(sorted(roots))}
    ordinary = [(i + 1, g[i] + 1, -f[i] - 1) for i in range(n)]
    cyclic = [tuple(alphabet[owner[i]] for i in seq) for seq in cycles(u)]
    rank = full(cyclic, q)
    assert full(ordinary, n) == rank
    if n <= 6:
        assert summary(n, ordinary) == summary(q, cyclic)
    pieces = list(orbits(u, v))
    extremal = cc(comm) == n + 2 * len(pieces) - 2 * q
    plane = transitive(rot, mu) and cc(face) == n + 2
    if rank:
        assert len(list(orbits(v, mul(inv(u), v, u)))) == len(pieces)
        assert cc(comm) <= n + 2 * len(pieces) - 2 * q
        assert not plane or extremal
        if canonical:
            assert plane == extremal

    heads = {back[r] for r in roots}
    seed = {back[r]: r for r in roots if len(dst[r]) >= 3 and r not in heads}
    got, unknown = decode(p, v, roots, heads, seed)
    assert all(a is None or a == b for a, b in zip(got, f, strict=True))
    assert all(
        (i in unknown) ^ (g[i] in unknown) == (f[i] in unknown) for i in range(n)
    )
    if rank:
        assert not unknown and got == f
    check_split(u, v, p, f, heads, roots, set(), rank)
    check_split(u, v, p, f, heads, roots, set(range(4, n + 1)), rank)
    return rank, plane


def canonical_order(u, v, roots):
    comm = mul(u, inv(v), inv(u), v)
    l = reverse_order(comm, roots)
    reps = tuple(min(c & roots) for c in orbits(u, v))
    joint = from_cycles([reps] + [(i,) for i in range(len(u)) if i not in reps])
    return mul(l, joint)


def random_rows(n, q, rng):
    p = list(range(n))
    for i in range(q, n):
        j = rng.randrange(i)
        p[i], p[j] = p[j], p[i]
    return p


def main():
    rng = Random(4395)
    # Upper triangular words. Arbitrarily many doublets and a long fibre.
    for q in (2, 5, 97):
        for fan in (False, True):
            u = from_cycles([(i, q + i) for i in range(q - 1)] + [(q - 1,)])
            if fan:
                v = from_cycles(
                    [(i,) for i in range(q - 1)] + [tuple(range(q - 1, 2 * q - 1))]
                )
            else:
                v = from_cycles([(0,)] + [(i, q + i - 1) for i in range(1, q)])
            roots = set(range(q))
            assert check(u, v, roots, canonical_order(u, v, roots), True) == (
                True,
                True,
            )
    for n in range(1, 16):
        for q in range(1, n + 1):
            for _ in range(6):
                perm = tuple(rng.sample(range(n), n))
                u, v = (mul(perm, random_rows(n, q, rng), inv(perm)) for _ in range(2))
                roots = set(perm[:q])
                l = tuple(rng.sample(range(q), q)) + tuple(range(q, n))
                check(u, v, roots, mul(perm, l, inv(perm)))
                check(u, v, roots, canonical_order(u, v, roots), True)
    print(
        "Idempotent wires, first returns, group reductions and packet decoding verified."
    )


if __name__ == "__main__":
    main()
