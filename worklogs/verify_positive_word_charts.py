"""Check the common cotree and a positive chart's six-letter action."""

from fractions import Fraction
from itertools import combinations

from verify_paired_period_six import determinant, inv, mul
from verify_period_six_wiring import count, cycles, reduce_word
from verify_six_letter_trees import labelled_product


def classes(p):
    return {i: k for k, cycle in enumerate(cycles(p)) for i in cycle}


def cycle_space(p, q):
    # Return columns spanning the common kernel of the two incidence maps.
    n = len(p)
    mat = [
        [Fraction(int(i in cycle)) for i in range(n)]
        for a in (p, q)
        for cycle in cycles(a)
    ]
    pivots = []
    for col in range(n):
        k = len(pivots)
        r = next((r for r in range(k, len(mat)) if mat[r][col]), None)
        if r is None:
            continue
        mat[k], mat[r] = mat[r], mat[k]
        t = mat[k][col]
        mat[k] = [x / t for x in mat[k]]
        for i in range(len(mat)):
            if i != k and mat[i][col]:
                mat[i] = [x - mat[i][col] * y for x, y in zip(mat[i], mat[k])]
        pivots.append(col)
    result = []
    for i in range(n):
        if i not in pivots:
            b = [int(i == j) for j in range(n)]
            for k, j in enumerate(pivots):
                b[j] = -mat[k][i]
            result.append([int(x) for x in b])
    return result


def forest(p, q, deleted=()):
    u, v = classes(p), classes(q)
    part = list(range(count(p) + count(q)))
    for i in range(len(p)):
        if i not in deleted:
            x, y = part[u[i]], part[count(p) + v[i]]
            if x == y:
                return False
            part = [x if k == y else k for k in part]
    return True


def common_cotree(a, v, r):
    n = len(a)
    z = cycle_space(v, r)
    k = cycle_space(a, r)
    assert len(z) == n + 1 - 2 * count(v)
    assert len(k) == n + 1 - count(a) - count(v)
    b, images = [], []
    for vec in z:
        mapped = [x - vec[j] for x, j in zip(vec, inv(a))]
        for p in (a, r):
            for c in cycles(p):
                assert sum(mapped[i] for i in c) == 0
        bb, dd = b + [vec], images + [mapped]
        if determinant([[sum(x * y for x, y in zip(u, w)) for u in bb] for w in dd]):
            b, images = bb, dd
    assert len(b) == len(k)

    def minor(basis, slots):
        return determinant([[column[i] for i in slots] for column in basis])

    marks = next(
        j for j in combinations(range(n), len(b)) if minor(b, j) and minor(images, j)
    )
    assert forest(a, r, marks)
    cuts = next(
        j
        for j in combinations(range(n), len(z))
        if set(marks) <= set(j) and minor(z, j)
    )
    assert forest(v, r, cuts) and forest(a, r, cuts)
    return cuts


def rank_mod(rows, prime):
    basis = {}
    for row in rows:
        row = [x % prime for x in row]
        for i in range(len(row)):
            x = row[i]
            if not x:
                continue
            if i not in basis:
                basis[i] = [v * pow(x, -1, prime) % prime for v in row]
                break
            row = [(u - x * v) % prime for u, v in zip(row, basis[i])]
    return len(basis)


def check_group(a, b, c, d, e, f):
    # Compute characters directly from the defining relation and all eight returns,
    # before pinning a spanning tree. Compare with the positive word incidence.
    n = len(a)
    letters = {x: p for x, p in zip("abcdef", (a, b, c, d, e, f))}

    def walk(i, word):
        row = [0] * (6 * n)
        for symbol in word:
            p = letters[symbol.lower()]
            k = "abcdef".index(symbol.lower())
            if symbol.isupper():
                i = inv(p)[i]
                row[k * n + i] -= 1
            else:
                row[k * n + i] += 1
                i = p[i]
        return i, row

    rows = []
    for i in range(n):
        target, row = walk(i, "dBfCeA")
        assert target == i
        rows.append(row)
    for w in ("a", "c", "ab", "cb", "d", "f", "ef", "de"):
        out = [walk(i, w) for i in range(n)]
        for cycle in cycles([x for x, _ in out]):
            rows.append([sum(col) for col in zip(*(out[i][1] for i in cycle))])
    v = mul(c, d)
    pos = [[len(set(word) & set(col)) for col in cycles(v)] for word in cycles(a)]
    for p in (2, 3, 5, 7):
        assert 5 * n + 1 - rank_mod(rows, p) == count(v) - rank_mod(pos, p)


def check(a, v):
    m = len(a)
    r = mul(a, v, inv(a))
    assert 2 * count(v) + count(mul(v, inv(r))) == m + 2
    cuts = common_cotree(a, v, r)
    n = m + len(cuts)
    extra = list(range(m, n))
    a, v, r = a + extra, v + extra, r + extra
    f = list(range(n))
    for i, j in zip(cuts, extra):
        f[i], f[j] = j, i
    c = mul(f, r, f)
    d = mul(inv(c), v)
    b = mul(inv(c), inv(a))
    e = inv(f)
    w = mul(f, a)
    assert forest(v, c) and forest(a, c) and count(d) == 1
    assert count(f) + count(mul(inv(f), d)) == n + 1
    assert mul(w, v, inv(w)) == c
    assert mul(e, inv(c), f, inv(b), d) == a
    assert mul(c, b, a) == list(range(n)) and mul(f, e, d) == d

    # A single cyclic order for the two partitions in the forward direction.
    full = list(range(n, 2 * n)) + d
    h = inv(c) + [n + i for i in v]
    matching = [n + j for j in inv(f)] + f
    for p in (h, matching):
        assert count(p) + count(mul(inv(p), full)) == 2 * n + 1
    assert mul(h, matching, h, matching)[n:] == [n + i for i in mul(v, inv(r))]

    # Check both sides of (7) over free words.
    p = [(i + 1, -a[i] - 1) if i != a[i] else () for i in range(n)]
    q = [(i + 1, -j - 1) if i != j else () for i, j in enumerate(inv(c))]
    blank = [()] * n
    lw = labelled_product((f, blank), (a, p))
    lv_inv = labelled_product((inv(d), blank), (inv(c), q))
    lc_inv = inv(c), q
    left = labelled_product(lc_inv, lw)
    right = labelled_product(lw, lv_inv)
    assert left[0] == right[0]
    for i, j in enumerate(inv(v)):
        assert left[1][i] == reduce_word(p[i] + q[w[i]])
        assert right[1][i] == reduce_word(q[i] + p[j])
    check_group(a, b, c, d, e, f)


def split_signs(words, slots, signs, run_extension=False):
    # Slots list the source orders.  Sites are the occurrences in the original words.
    m = len(signs)

    def rotation(rows):
        perm = [None] * sum(map(len, rows))
        for row in rows:
            for i, j in zip(row, row[1:] + row[:1]):
                perm[i] = j
        return perm

    turn = [None] * (2 * m)
    for i, j in enumerate(rotation(words)):
        # Ports 2i and 2i+1 are the original source and target.
        start = 2 * i + int(signs[i] > 0)
        end = 2 * j + int(signs[j] < 0)
        turn[start] = end
        turn[end] = start
    ends = [[2 * i for i in row] for row in slots] + [
        [2 * i + 1 for i in reversed(row)] for row in slots
    ]
    original_faces = count(mul(rotation(ends), turn))
    positive = words[:]
    source = []
    for row in slots:
        cut = next((i for i, a in enumerate(row) if signs[a] != signs[row[i - 1]]), 0)
        linear = row[cut:] + row[:cut]
        runs = []
        for i in linear:
            if not runs or signs[i] != signs[runs[-1][0]]:
                runs.append([])
            runs[-1].append(i)
        # The first occurrence of an added word is at the earlier run.
        split = [r[:] for r in runs]
        for k in range(len(runs) - 1):
            x = sum(map(len, positive))
            positive.append([x, x + 1])
            split[k].append(x)
            split[k + 1].insert(0, x + 1)
        for old, new in zip(runs, split):
            source.append(new if signs[old[0]] == 1 else new[::-1])
    a, v = rotation(positive), rotation(source)
    assert len(a) == m + 2 * (len(source) - len(slots))
    assert count(mul(v, a, inv(v), inv(a))) == original_faces
    if run_extension:
        check(a, v)


def main():
    # Two triangles x d x and x d^{-1} d from the single-name five-occurrence test.
    split_signs(
        [[0, 1, 2], [3, 4, 5]], [[3, 2, 0], [1, 4, 5]], [1, 1, 1, 1, -1, 1], True
    )
    # Test every sign pattern with a repeated letter and runs crossing the list cut.
    for mask in range(1 << 8):
        split_signs(
            [[0, 1, 2], [3, 4, 5, 6, 7]],
            [[0, 3, 5, 1, 4], [2, 7, 6]],
            [1 if mask >> i & 1 else -1 for i in range(8)],
        )
    # Balanced input aab, aaabb from the one-vertex signed-word transfer.
    check([1, 2, 0, 4, 5, 6, 7, 3], [3, 4, 7, 5, 0, 1, 2, 6])
    # Surplus input aab, ab, ab. The two cycle spaces have different dimensions.
    check([1, 2, 0, 4, 3, 6, 5], [1, 3, 4, 5, 6, 0, 2])
    for m in range(1, 10):
        full = list(range(1, m)) + [0]
        check(full, full)  # cyclic group of order m
        check(list(range(m)), full)  # m copies of a singleton word
    print(
        "Sign runs, common cotrees, lifted charts and eight-return character ranks verified."
    )


if __name__ == "__main__":
    main()
