"""Check the two-letter circuit words against the unreduced Schreier rows."""

from itertools import combinations, permutations, product
from random import Random

from verify_path_matching_free_words import choose
from verify_relative_matching_cuts import rank
from verify_schreier_fibre_forests import (
    bank,
    ct,
    model,
    orbits,
    reduce_word,
    reverse,
)


def fixed_turns(fixed, moving):
    s = len(fixed) // 2
    rows = []
    for sites in orbits(fixed, moving):
        if len(sites) % 2:
            continue
        i = first = min(sites)
        row = []
        while True:
            j = fixed[i]
            row.append(i if 1 <= i <= s else -j)
            i = moving[j]
            if i == first:
                break
        rows.append(row)
    return rows


def crossing_words(left, right, selected, s):
    labels = [0] * (s + 2)
    for name, r in enumerate(selected, 1):
        for i in left[r]:
            labels[abs(i)] = name if i > 0 else -name
    result = []
    for row in right:
        word = []
        for j in row:
            i = abs(j)
            pair = tuple(a for a in labels[i : i + 2] if a)
            word.extend(pair if j > 0 else reverse(pair))
        result.append(word)
    return result


def signs(row, fixed):
    out = [0] * len(fixed)
    for turn in row:
        i = abs(turn)
        out[i] = -1 if turn > 0 else 1
        out[fixed[i]] = -out[i]
    return out


def det(rows):
    if not rows:
        return 1
    return sum(
        (-1) ** j * a * det([r[:j] + r[j + 1 :] for r in rows[1:]])
        for j, a in enumerate(rows[0])
        if a
    )


def cyclic_reduce(word):
    out = reduce_word(word)
    while len(out) > 1 and out[0] == -out[-1]:
        out = out[1:-1]
    return out


def eliminate(generators, rows):
    gens = set(range(1, generators + 1))
    rows = [cyclic_reduce(w) for w in rows]
    while True:
        best = None
        for i, row in enumerate(rows):
            absolute = list(map(abs, row))
            for j, a in enumerate(absolute):
                if absolute.count(a) == 1:
                    score = (len(row), i, j)
                    if best is None or score < best:
                        best = score
        if best is None:
            return gens, [w for w in rows if w]
        _, i, j = best
        row = rows.pop(i)
        letter = row[j]
        tail = row[j + 1 :] + row[:j]
        subst = {letter: reverse(tail), -letter: tail}
        gens.remove(abs(letter))
        rows = [
            cyclic_reduce(tuple(b for a in w for b in subst.get(a, (a,))))
            for w in rows
        ]


S3 = list(permutations(range(3)))
MUL = [[S3.index(tuple(p[i] for i in q)) for q in S3] for p in S3]
INV = [row.index(0) for row in MUL]


def hom_count(generators, rows):
    gens, reduced = eliminate(generators, rows)
    used = sorted({abs(a) for w in reduced for a in w})
    if len(used) > 6:
        return None
    free_factor = 6 ** (len(gens) - len(used))
    total = 0
    for values in product(range(6), repeat=len(used)):
        val = dict(zip(used, values))
        val.update({-a: INV[v] for a, v in zip(used, values)})
        for word in reduced:
            p = 0
            for letter in word:
                p = MUL[p][val[letter]]
            if p:
                break
        else:
            total += free_factor
    return total


def check(x, y):
    m = len(x)
    s = m // 2
    a = tuple(-i % m for i in range(m))
    b = tuple((1 - i) % m for i in range(m))
    r, native = model(a, b, x, y)
    g = (m - ct(r)) // 2
    left = fixed_turns(b, x)
    right = fixed_turns(a, y)
    left_native = bank(b, x, 0)[1]
    right_native = bank(a, y, s)[1]
    faces = native[len(left) : len(left) + ct(r)]
    left_signs = [signs(c, b) for c in left]
    right_signs = [signs(d, a) for d in right]
    hs = [[sum(v * w for v, w in zip(c, d)) for d in right_signs] for c in left_signs]
    minors, checks = set(), 0
    for basis in combinations(range(len(left)), g):
        short = crossing_words(left, right, basis, s)
        for j, word in enumerate(short):
            assert [word.count(i) - word.count(-i) for i in range(1, g + 1)] == [
                hs[c][j] for c in basis
            ]
        if rank(faces + [left_native[i] for i in basis]) != len(faces) - 1 + g:
            continue
        for subrows in [(), tuple(range(len(right))), tuple(range(0, len(right), 2))]:
            h = hom_count(m - 1, faces + left_native + [right_native[j] for j in subrows])
            if h is not None:
                assert h == hom_count(g, [short[j] for j in subrows])
                checks += 1
        for jb in combinations(range(len(right)), g):
            delta = abs(det([[hs[c][d] for d in jb] for c in basis]))
            if delta:
                minors.add(delta)
                h = hom_count(m - 1, native)
                if h is not None:
                    assert h == hom_count(g, [short[j] for j in jb])
                    checks += 1
    assert len(minors) <= 1
    return checks, minors


def pick(rng, m):
    order = rng.sample(range(m), m)
    out = list(range(m))
    for u, v in zip(order[1::2], order[2::2]):
        out[u], out[v] = v, u
    return out


def check_unique_recovery(g, rng):
    a, u, b, v, _ = choose(g, rng)
    m = len(u)
    y = [b[v[j]] for j in b]
    x = [b[j] for j in u]
    _, native = model(a, b, x, y)
    if rank(native) != m - 1:
        return 0
    image = {m - 1: m - 1}
    stack = list(image)
    while stack:
        i = stack.pop()
        for p, q in ((u, u), (v, y), (y, v)):
            j, k = p[i], q[image[i]]
            if j in image:
                assert image[j] == k
            else:
                image[j] = k
                stack.append(j)
    assert [image[i] for i in range(m)] == b
    count_u = ct(u, v) - 1
    count_v = ct(a, y) - 1
    assert g <= count_v <= 2 * g - count_u
    return 1


def main():
    rng = Random(82317)
    checks = 0
    orders = set()
    for m in (3, 5, 7, 9, 11, 13):
        a = tuple(-i % m for i in range(m))
        b = tuple((1 - i) % m for i in range(m))
        for _ in range(60):
            x, y = pick(rng, m), pick(rng, m)
            for left, right in ((x, y), (b, y), (x, a)):
                n, found = check(left, right)
                checks += n
                orders.update(found)
    for x, y, expected in (
        ([6, 4, 2, 5, 1, 3, 0], [0, 6, 4, 5, 2, 3, 1], 2),
        ([6, 3, 5, 1, 4, 2, 0], [0, 4, 6, 5, 1, 3, 2], 3),
        ([3, 6, 5, 0, 4, 2, 1], [4, 5, 6, 3, 0, 1, 2], 4),
        ([3, 6, 5, 0, 4, 2, 1], [0, 4, 6, 5, 1, 3, 2], 5),
    ):
        n, found = check(x, y)
        assert found == {expected}
        orders.update(found)
        checks += n
    recovered = sum(check_unique_recovery(g, rng) for g in (1, 2, 3) for _ in range(100))
    assert recovered
    print(f"Verified {checks} finite-group equalities and {recovered} matching recoveries.")
    print(f"Nonzero minor orders: {sorted(orders)}.")


if __name__ == "__main__":
    main()
