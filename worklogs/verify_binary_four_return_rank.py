"""Compare the two mixed face spans with the binary square-incidence formula."""

from itertools import permutations, product
from random import Random

from verify_complementary_matching_forests import number
from verify_positive_tree_branch_extension import cycles, inverse
from verify_seven_block_lifts import mul


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            col = row.bit_length()
            if col not in pivots:
                pivots[col] = row
                break
            row ^= pivots[col]
    return len(pivots)


def cycle_labels(perm):
    result = [None] * len(perm)
    for label, orbit in enumerate(cycles(perm)):
        for i in orbit:
            result[i] = label
    return result


def incidence(a, b):
    left, right = cycle_labels(a), cycle_labels(b)
    rows = [0] * len(cycles(a))
    for i, j in zip(left, right):
        rows[i] ^= 1 << j
    return rows


def check(a, b):
    n = len(a)
    assert number(a, b) == 1
    vectors = []
    faces = 0
    for right in (b, inverse(b)):
        walks = cycles(mul(a, right))
        faces += len(walks)
        for walk in walks:
            mask = 0
            for i in walk:
                mask ^= (1 << i) ^ (1 << right[i])
            vectors.append(mask)
    h = rank(incidence(a, b))
    betti = n // 2 + 1 - rank(vectors)
    gap = n + 2 - 2 * h - faces
    assert 0 <= betti <= gap <= 2 * betti
    assert (gap == 0) == (betti == 0)
    return faces, h, gap


def involution(order):
    result = [None] * len(order)
    for i in range(len(order)):
        result[order[i]] = order[i ^ 1]
    return tuple(result)


def check_half(u, v, c):
    d = len(c)
    # The a step from positive to negative is the identity on the name.
    # Its return is u, positive ab returns by c, and positive b² returns by v.
    bc = mul(u, c)
    a = tuple(range(d, 2 * d)) + u
    b = tuple(d + j for j in bc) + mul(v, inverse(bc))
    if number(a, b) != 1:
        return None
    faces, h, gap = check(a, b)
    four = [c, mul(u, c), mul(c, v), mul(u, c, v)]
    assert faces == sum(len(cycles(p)) for p in four)
    pu, pv = cycle_labels(u), cycle_labels(v)
    rows = [0] * (d // 2)
    for i in range(d):
        rows[pu[i]] ^= 1 << pv[i]
        rows[pu[c[i]]] ^= 1 << pv[i]
    assert rank(rows) == h
    return gap


def order_four(order):
    result = [None] * len(order)
    for i, k in enumerate(order):
        result[k] = order[i - i % 4 + ((i + 1) % 4)]
    return tuple(result)


def main():
    rng = Random(221008)
    checks = zeros = 0
    for d in (2, 4):
        involutions = sorted({involution(p) for p in permutations(range(d))})
        for u, v, c in product(involutions, involutions, permutations(range(d))):
            gap = check_half(u, v, c)
            if gap is not None:
                checks += 1
                zeros += gap == 0
    for n in range(8, 100, 4):
        a = order_four(range(n))
        for _ in range(12):
            b = order_four(rng.sample(range(n), n))
            if number(a, b) == 1:
                _, _, gap = check(a, b)
                checks += 1
                zeros += gap == 0
            m = n // 2
            gap = check_half(involution(rng.sample(range(m), m)),
                             involution(rng.sample(range(m), m)),
                             tuple(rng.sample(range(m), m)))
            if gap is not None:
                checks += 1
                zeros += gap == 0
    print(f"{checks} transitive comparisons; {zeros} zero-rank cases")


if __name__ == "__main__":
    main()
