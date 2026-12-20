"""Check the opposite shifts, determinant criterion and positive words."""

from itertools import permutations, product

from verify_alternating_register_layers import (
    cycles,
    inverse,
    multiply,
    next_hit,
    omissions,
    reduce_word,
)


def components(p, q):
    unseen = set(range(len(p)))
    blocks = []
    while unseen:
        block = [min(unseen)]
        unseen.remove(block[0])
        for i in block:
            for j in (p[i], q[i]):
                if j in unseen:
                    unseen.remove(j)
                    block.append(j)
        blocks.append(block)
    return blocks


def det_abs(matrix):
    a = [row[:] for row in matrix]
    prior = 1
    n = len(a)
    for j in range(n - 1):
        if not a[j][j]:
            pivot = next((r for r in range(j + 1, n) if a[r][j]), None)
            if pivot is None:
                return 0
            a[j], a[pivot] = a[pivot], a[j]
        for i in range(j + 1, n):
            for col in range(j + 1, n):
                a[i][col], remainder = divmod(
                    a[j][j] * a[i][col] - a[i][j] * a[j][col], prior
                )
                assert not remainder
        prior = a[j][j]
    return abs(a[-1][-1])


def mother_determinant(u, k):
    # Abelianize P_(k+1)(i) = P_k(U i) directly, without row reductions.
    n = len(u)
    rows = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(k + 1):
            rows[i][(i + j) % n] += 1
        for j in range(k):
            rows[i][(u[i] + j) % n] -= 1
    return det_abs(rows)


def positive_check(a, b, left, right):
    # Compare complete solution sets after t=1, omitting the extra word.
    m = len(a)
    order = [0, *reversed(range(1, m))]
    group = tuple(permutations(range(3)))
    identity = group[0]

    def accumulate(values):
        out = identity
        for v in values:
            out = multiply(out, v)
        return out

    def expand(parts, values):
        result = [None] * m
        for block, value in zip(parts, values, strict=True):
            for i in block:
                result[i] = value
        return tuple(result)

    rows = cycles(a)
    cols = cycles(b)
    positive = set()
    for images in product(group, repeat=len(rows)):
        letters = expand(rows, images)
        if all(accumulate(letters[i] for i in row) == identity for row in cols):
            positive.add(letters)
    reconstructed = set()
    pieces = components(left, right)
    for images in product(group, repeat=len(pieces) - 1):
        x = expand(pieces, (identity, *images))
        y = tuple(map(inverse, x))
        p = tuple(multiply(x[i], y[b[i]]) for i in range(m))
        q = tuple(multiply(y[i], x[a[i]]) for i in range(m))
        if any(p[i] != p[a[i]] or q[i] != q[b[i]] for i in range(m)):
            continue
        assert p not in reconstructed
        reconstructed.add(p)
        assert accumulate(p[i] for i in order) == accumulate(q[i] for i in order)
    assert reconstructed == positive
    return len(positive), any(
        multiply(g, h) != multiply(h, g)
        for images in positive
        for g in images
        for h in images
    )


def two_layers(a, b, left, right, u, k):
    m = len(a)
    d = len(cycles(a))
    assert d == len(cycles(b))
    letters = cycles(a)
    rows = cycles(b)
    incidence = [[len(set(r) & set(s)) for s in rows] for r in letters]
    determinant = det_abs(incidence)
    assert mother_determinant(u, k) == determinant
    joint = components(a, b)
    num = len(joint)
    ell = len(components(left, right))
    comm = multiply(inverse(left), right)
    conj = multiply(a, multiply(b, inverse(a)))
    assert comm == multiply(conj, inverse(b))
    w = len(cycles(comm))
    r = m + 2 - 2 * d
    assert ell + num - 1 <= w <= 2 * ell - r
    if determinant:
        assert (w, ell) == (m - 2 * d + 2 * num, r + num - 1)
        assert len(components(b, conj)) == num
        return positive_check(a, b, left, right)
    return 0, False


def check(gs, offset):
    h = len(gs)
    m = len(gs[0])
    width = 4 * m
    n = h * width
    k = width - 2
    t = tuple((i - 1) % m for i in range(m))
    actions = [multiply(t, inverse(g)) for g in gs]
    shifted = [multiply(t, inverse(d)) for d in actions]
    ms = [multiply(inverse(shifted[j - 1]), d) for j, d in enumerate(actions)]
    omitted = [
        tuple(
            0 if not first else v
            for first, v in zip(omissions(g, 0), omissions(g, j + offset), strict=True)
        )
        for j, g in enumerate(gs)
    ]
    u = list(range(n))
    raw = [0] * n
    names = []
    for j, (g, d, part) in enumerate(zip(gs, actions, ms, strict=True)):
        assert len(cycles(d)) == 1
        assert len(cycles(g)) + len(cycles(part)) == m + 1
        assert multiply(part, g) == actions[j - 1]
        x = tuple(1 + j * m + i for i in omissions(part, 0))
        names.append(x)
        prev = actions[j - 1]
        for i in range(m):
            if i != omitted[j][i]:
                p, q = width * j + 4 * i, width * j + 4 * d[i] + 3
                u[p], u[q] = q, p
            start = width * j + 4 * i
            b = prev[omitted[j - 1][inverse(prev)[i]]]
            raw[start : start + 4] = [x[i], x[i], x[b], x[omitted[j][inverse(d)[i]]]]
    rho = tuple((i + k) % n for i in range(n))
    c_inv = tuple((i - 1) % n for i in range(n))
    cut = tuple(i - 1 if i % width else i + width - 1 for i in range(n))
    action = multiply(rho, multiply(u, inverse(rho)))
    f0, f = multiply(action, cut), multiply(action, c_inv)
    delta0, delta = multiply(f0, u), multiply(f, u)
    assert len(cycles(f0)) == h and len(cycles(f)) == 1
    assert len(cycles(delta)) + len(cycles(u)) == n + 1
    seam = {x[0] for x in names}
    labels = [1 if v in seam else v for v in raw]
    for values, perm in ((raw, delta0), (labels, delta)):
        assert len(set(values)) == len(cycles(perm))
        assert all(values[i] == values[perm[i]] for i in range(n))
    for j, g in enumerate(gs):
        start = width * j
        target = set(range(start, start + width, 4))
        following = (j + 1) % h
        x, y = names[j], names[following]
        for i in range(m):
            p = start + 4 * i
            assert next_hit(f0, p, target) == start + 4 * actions[j - 1][i]
            r = omitted[j][i]
            if r == i:
                assert p == u[p]
            else:
                q = u[p]
                assert (raw[p], raw[rho[q]]) == (x[i], y[gs[following][i]])
                assert (raw[q], raw[rho[p]]) == (x[r], y[gs[following][r]])
        # Unreduced primitive path at the last slot of the current layer.
        slope = []
        p = start + width - 1
        for _ in range(k):
            slope.extend((labels[u[p]], -labels[c_inv[p]]))
            p = c_inv[p]
        slope.append(labels[u[p]])
        compact = [1]
        for i in [0, *reversed(range(1, m))]:
            compact.extend((-labels[start + 4 * i], labels[start + 4 * g[i]]))
        assert reduce_word(slope) == reduce_word(compact)
    if h == 2 and offset == 0:
        return two_layers(*gs, *ms, u, k)
    return 0, False


def main():
    examples = [
        ((0,),),
        ((0,), (0,)),
        ((1, 2, 0), (1, 2, 0)),
        ((0, 2, 3, 1), (2, 3, 0, 1)),
        ((0, 2, 4, 3, 1), (2, 3, 0, 1, 4)),
        ((0, 1, 3, 5, 4, 2), (0, 3, 4, 1, 2, 5)),
        ((0, 3, 2, 5, 4, 1), (2, 1, 4, 3, 0, 5)),
        ((0, 3, 2, 5, 4, 1), (2, 4, 0, 3, 1, 5)),
        ((0, 3, 5, 1, 4, 2), (4, 1, 5, 3, 0, 2)),
        ((0, 3, 4, 5, 1, 2), (3, 5, 4, 0, 1, 2)),
        ((0, 2, 3, 1, 5, 6, 4), (2, 3, 0, 1, 5, 6, 4)),
        ((0, 2, 3, 1), (2, 3, 0, 1), (2, 1, 3, 0)),
    ]
    total = solutions = 0
    noncommuting = False
    for data, offset in product(examples, range(4)):
        count, flag = check(data, offset)
        solutions += count
        noncommuting |= flag
        total += 1
    assert noncommuting
    print("Layers and primitive words checked", total)
    print("Two-layer determinants checked", sum(len(e) == 2 for e in examples))
    print("Positive assignments and reconstructions in S3", solutions)


if __name__ == "__main__":
    main()
