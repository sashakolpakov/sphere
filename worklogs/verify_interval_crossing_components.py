"""Binary interval rank, three-factor rotations and their incidence tree."""

from collections import Counter
from random import Random

from verify_five_directed_returns import parts
from verify_modular_interval_words import free, generate
from verify_uniform_eight_cycle import cycles, inv, mul, perm


def dependencies(cols):
    """A basis of the kernel of the indicated binary columns."""
    pivots = {}
    for j, x in enumerate(cols):
        mask = 1 << j
        while x:
            b = x.bit_length()
            if b not in pivots:
                pivots[b] = x, mask
                break
            y, z = pivots[b]
            x ^= y
            mask ^= z
        if not x:
            yield mask


def rank(cols):
    return len(cols) - len(list(dependencies(cols)))


def graph(n, edges):
    adj = [[] for _ in range(n)]
    for i, j in edges:
        adj[i].append(j)
        adj[j].append(i)
    names = [-1] * n
    count = 0
    for i in range(n):
        if names[i] < 0:
            names[i] = count
            count += 1
            todo = [i]
            for v in todo:
                for j in adj[v]:
                    if names[j] < 0:
                        names[j] = names[i]
                        todo.append(j)
    return names, count


def crossings(p):
    n = len(p)
    matrix = []
    for i in range(0, n, 2):
        x = p[i]
        row = 0
        while x != i + 1:
            row ^= 1 << (x // 2)
            x = p[x]
        matrix.append(row)
    for i, row in enumerate(matrix):
        assert all(
            (row >> j & 1) == (matrix[j] >> i & 1)
            and (not (row >> j & 1) or (i < n // 4) != (j < n // 4))
            for j in range(n // 2)
        )
    return matrix


def split(p, names):
    blocks = {}
    for i in parts(p)[0]:
        blocks.setdefault(names[i], []).append(i)
    return perm(len(p), *blocks.values())


def canonical(p):
    m = len(p) // 2
    names, _ = graph(
        m,
        [
            (i, j)
            for i, row in enumerate(crossings(p))
            for j in range(i)
            if row >> j & 1
        ],
    )
    return split(p, [names[i // 2] for i in range(2 * m)])


def labels(parts, n):
    names = [-1] * n
    for j, row in enumerate(parts):
        for i in row:
            names[i] = j
    assert -1 not in names
    return names


def check_rotations(l, x, r, a):
    # Explicit black and white darts. Each two-step return to the black shore
    # advances one of R^{-1}, X, L, in that order.
    n = len(l)
    f = inv(r), x, l
    rot = tuple(((s + 1) % 3) * n + i for s in range(3) for i in range(n))
    rot += tuple((3 + s) * n + j for s, row in enumerate(f) for j in row)
    flip = tuple((i + 3 * n) % (6 * n) for i in range(6 * n))
    turn = mul(rot, flip)
    assert cycles(turn) == cycles(a)
    assert mul(*([turn] * 6))[:n] == a
    assert cycles(rot) == n + sum(map(cycles, f))
    assert len(parts(rot, flip)) == len(parts(l, x, r))


def glue(p, q, p0, q0, a, l, x, r, rng):
    # Rename the three-factor rotation record, identify one point per
    # circuit, and recover the two orders with no additional identifications.
    n = len(p)
    rename = tuple(rng.sample(range(n), n))
    ll, xx, rr = (mul(rename, w, inv(rename)) for w in (l, x, r))
    aa = mul(ll, xx, inv(rr))
    back = [-1] * n
    for row in parts(a):
        i = rng.choice(row)
        j = rename[i]
        for _ in row:
            assert back[j] == -1
            back[j] = i
            i, j = a[i], aa[j]
    back = tuple(back)
    assert mul(p0, back, ll, inv(back)) == p
    assert mul(q0, back, rr, inv(back)) == q
    assert mul(back, xx, inv(back)) == x


def interval_words(order):
    m = len(order) // 2
    words = []
    for i in range(m, 2 * m, 2):
        j = order[i]
        word = []
        while j != i + 1:
            assert j != i
            if j < m:
                word.append((j // 2 + 1) * (-1 if j % 2 else 1))
            j = order[j]
        words.append(free(word))
    return words


def rejoin(p, q, p0, q0, oldparts):
    # Complete each connected record separately. Every intermediate
    # cyclic block is a union of complete pairs.
    n = len(p)
    active = [p0, q0]
    words = [interval_words(p), interval_words(q)]
    assert list(map(interval_words, active)) == words
    for side in (0, 1):
        while cycles(active[side]) > len(oldparts):
            classes = labels(parts(active[side]), n)
            a = mul(inv(active[0]), active[1])
            i, j = next((i, a[i]) for i in range(n) if classes[i] != classes[a[i]])
            active[side] = mul(active[side], perm(n, (i, j)))
            assert cycles(mul(inv(active[0]), active[1])) == cycles(a) + 1
            assert interval_words(active[side]) == words[side]
    for comp in oldparts:
        names = sorted(comp)
        assert sum(i < n // 2 for i in names) * 2 == len(names)
        index = {v: i for i, v in enumerate(names)}

        def local(w, names=names, index=index):
            return tuple(index[w[i]] for i in names)

        pp, qq = map(local, active)
        assert cycles(pp) == cycles(qq) == 1
        assert cycles(mul(inv(pp), qq)) * 2 == len(names)
        assert canonical(pp) == local(p0) and canonical(qq) == local(q0)
        assert len(parts(canonical(pp), canonical(qq))) == 1


def check(p, q, p0, q0, rng, exact=False):
    n = len(p)
    m = n // 2
    a, l, x, r = mul(inv(p0), q0), mul(inv(p0), p), mul(inv(p), q), mul(inv(q0), q)
    assert mul(l, x, inv(r)) == a and cycles(x) == m
    cp, cq = parts(p0), parts(q0)
    v = len(cp) + len(cq)
    u, t = labels(cp, n), labels(cq, n)
    edges = [(u[i], len(cp) + t[i]) for i in range(n)]
    old, h = graph(v, edges)
    oldparts = parts(p0, q0)
    assert len(oldparts) == h
    assert all(len({old[u[i]] for i in row}) == 1 for row in oldparts)
    z = m + h - v
    incidence = [(1 << i) ^ (1 << j) for i, j in edges]
    paircols = [incidence[i] ^ incidence[i + 1] for i in range(0, n, 2)]
    d = rank(paircols)
    merged_ids = []
    merged_sizes = []
    for names, num, full, local in ((u, len(cp), p, p0), (t, len(cq), q, q0)):
        ids, merged = graph(num, [(names[i], names[i + 1]) for i in range(0, n, 2)])
        assert num - merged <= d
        touched = [i for i in range(n) if ids.count(ids[names[i]]) > 1]
        assert len({names[i] for i in touched}) <= 2 * d
        if touched:
            reduced = [i for i in parts(full)[0] if i in touched]
            pos = {i: j for j, i in enumerate(reduced)}
            small = perm(len(reduced), list(range(len(reduced))))
            old_small = tuple(pos[local[i]] for i in reduced)
            assert defect(small, old_small) <= defect(full, local)
        merged_ids.append([ids[i] for i in names])
        merged_sizes.append(merged)
    merged_edges = [
        (merged_ids[0][i], merged_sizes[0] + merged_ids[1][i]) for i in range(0, n, 2)
    ]
    merged_old, merged_h = graph(sum(merged_sizes), merged_edges)
    assert m + merged_h - sum(merged_sizes) <= z + 2 * d - (h - merged_h)
    verify_prefix_dimension(p, p0)
    verify_prefix_dimension(q, q0)
    ca = parts(a)
    orbit = parts(l, x, r)
    o = len(orbit)
    new = labels(orbit, n)
    joins = []
    for row in ca:
        ends = {(old[u[i]], h + new[i]) for i in row}
        assert len(ends) == 1
        joins.append(ends.pop())
    assert graph(h + o, joins)[1] == 1
    delta = len(ca) + 1 - h - o
    merged_joins = [
        (merged_old[merged_ids[0][row[0]]], merged_h + new[row[0]]) for row in ca
    ]
    assert graph(merged_h + o, merged_joins)[1] == 1
    assert len(merged_joins) + 1 - merged_h - o == delta + h - merged_h
    ll = 2 * n - cycles(l) - cycles(r) - v + 2
    kk = 2 * n + 2 * o - sum(map(cycles, (l, x, r, a)))
    assert ll >= 0 and kk >= 0 and ll % 2 == kk % 2 == 0 and delta >= 0
    assert kk + 2 * delta == len(ca) - z - h + ll <= 2 * d + 2 * ll
    assert all(sum(a[i] in block for i in block) == len(block) for block in orbit)
    for block in orbit:
        local = sum(sum(row[0] in block for row in parts(w)) for w in (l, x, r, a))
        assert local <= 2 * len(block) + 2
        if exact:
            assert local == 2 * len(block) + 2

    masks = []
    sums = []
    before = inv(p0)
    for row in ca:
        w = [int((i in row) != (before[i] in row)) for i in range(n)]
        assert w == [int((i in row) != (j in row)) for i, j in enumerate(inv(q0))]
        assert all(sum(w[i] for i in block) % 2 == 0 for block in cp + cq)
        masks.append(sum(bit << i for i, bit in enumerate(w)))
        sums.append(sum((w[i] ^ w[i + 1]) << (i // 2) for i in range(0, n, 2)))
    assert rank(masks) == len(ca) - h and rank(sums) <= z + d
    assert rank(masks) - rank(sums) <= d + ll
    diff = [u ^ v for u, v in zip(crossings(p), crossings(q))]
    assert rank(diff) == m
    for mask in dependencies(sums):
        w = 0
        for i, bits in enumerate(masks):
            if mask >> i & 1:
                w ^= bits
        vals = sum(((w >> (2 * j)) & 1) << j for j in range(m))
        a0 = [0] * n
        for order in (p, q):
            y = 0
            for i in parts(order)[0]:
                y ^= (w >> i) & 1
                a0[i] ^= y
            assert y == 0
        assert all(
            (vals & row).bit_count() % 2 == a0[2 * i] ^ a0[2 * i + 1]
            for i, row in enumerate(diff)
        )
        if exact:
            assert w == 0
    if exact:
        rejoin(p, q, p0, q0, oldparts)
        assert d == ll == delta == kk == 0
        assert rank(sums) == z and len(ca) == z + h and o == z + 1
    check_rotations(l, x, r, a)
    glue(p, q, p0, q0, a, l, x, r, rng)
    return z, h, d, ll // 2, kk // 2, delta


def examples(rng):
    for g in (1, 3, 8, 17):
        p = []
        q = []
        for i in range(0, 2 * g, 2):
            j = i + 2 * g
            p.extend([i, j, i + 1, j + 1])
            q.extend([i, i + 1, j, j + 1])
        yield perm(4 * g, p), perm(4 * g, q)
    for g in (2, 3, 4):
        for _ in range(1000):
            p = generate(g, rng)
            q = generate(g, rng)
            if cycles(mul(inv(p), q)) != 2 * g:
                continue
            if rank([a ^ b for a, b in zip(crossings(p), crossings(q))]) == 2 * g:
                yield p, q


def repeat(p, q, k):
    n = len(p)

    def lift(w):
        row = parts(w)[0]
        names = [
            c * (n // 2) * k + j * (n // 2) + t
            for j in range(k)
            for i in row
            for c, t in [divmod(i, n // 2)]
        ]
        return perm(n * k, names)

    return lift(p), lift(q)


def main():
    rng = Random(601)
    count = Counter()
    selected = False
    data = list(examples(rng))
    for p, q in data:
        z, h, *_ = check(p, q, canonical(p), canonical(q), rng, exact=True)
        mates = tuple(i ^ 1 for i in range(len(q)))
        assert defect(q, mates) == rank(crossings(q))
        assert check(p, q, p, mates, rng)[:4] == (0, 1, 0, rank(crossings(q)) // 2)
        count["exact"] += 1
        count["several"] += h > 1
        count["surplus"] += z > 0
        if z > 0 and not selected:
            pp, qq = repeat(p, q, 5)
            assert check(pp, qq, canonical(pp), canonical(qq), rng, exact=True)[:2] == (
                5 * z,
                5 * h,
            )
            selected = True
        for mode in ("pairs", "intervals", "arbitrary"):
            p0, q0 = cut(p, mode, rng), cut(q, mode, rng)
            z, h, d, l, k, delta = check(p, q, p0, q0, rng)
            if mode == "pairs":
                assert d == 0
            if mode == "intervals":
                assert l == 0
            count["cuts"] += 1
            count["excess"] += delta > 0
            count["defect"] += k > 0
            count["interleaved"] += l > 0
            count["split"] += d > 0
    assert selected and all(count.values())
    print(dict(count))


def cut(w, mode, rng):
    n = len(w)
    if mode == "intervals":
        out = []
        for i in parts(w)[0]:
            if not out or rng.randrange(2):
                out.append([])
            out[-1].append(i)
        return perm(n, *out)
    size = 2 if mode == "pairs" else 1
    return split(
        w, [a for _ in range(n // size) for a in [rng.randrange(1 + n // 3)] * size]
    )


def defect(order, local):
    return len(order) - cycles(mul(inv(local), order)) - cycles(local) + 1


def verify_prefix_dimension(order, local):
    # Evaluate the auxiliary map on a basis of block-even w.
    n = len(order)
    images = []
    for block in parts(local):
        for j in block[1:]:
            values = [0] * n
            y = 0
            for i in parts(order)[0]:
                y ^= i in (j, block[0])
                values[i] = y
            col = 0
            for i, (a, b) in enumerate(zip(inv(order), inv(local))):
                col |= (values[a] ^ values[b]) << i
            images.append(col)
    assert rank(images) == n - cycles(mul(inv(local), order)) - cycles(local) + 1


if __name__ == "__main__":
    main()
