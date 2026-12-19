"""Check the reversible two-block construction and two-colour polygon stocks."""

from itertools import combinations

from verify_positive_tree_branch_extension import cycles, inverse, product


def permutation(size, rows):
    result = list(range(size))
    for row in rows:
        for i, j in zip(row, row[1:] + row[:1]):
            result[i] = j
    return tuple(result)


def labels(p):
    classes = [None] * len(p)
    for row in cycles(p):
        for site in row:
            classes[site] = min(row)
    return classes


def pair_data(p, q):
    reached = {0}
    queue = [0]
    for i in queue:
        for j in (p[i], q[i]):
            if j not in reached:
                reached.add(j)
                queue.append(j)
    return len(reached) == len(p), sum(len(cycles(s)) for s in (p, q, product(p, inverse(q))))


def check_double(p, q, r):
    k = len(p)
    negatives = tuple(range(k, 2 * k))
    a = negatives + p
    b = negatives + q
    c = tuple(k + j for j in inverse(r)) + r
    assert product(c, c) == tuple(range(2 * k))
    assert product(a, a)[:k] == p
    assert product(b, b)[:k] == q
    assert product(inverse(a), c)[:k] == inverse(r)
    original = (p, q, r)
    result = (a, b, c)
    for (s, t), (u, v) in zip(combinations(original, 2), combinations(result, 2)):
        connected, euler = pair_data(s, t)
        assert pair_data(u, v) == (connected, euler + k)
    la, lb, lp, lq = map(labels, (a, b, p, q))
    for i in range(k):
        j = inverse(r)[i]
        assert (la[i], lb[i], la[c[i]], lb[c[i]]) == (lp[i], lq[i], lp[j], lq[j])
    return result


def check_polygon(blue, expected_order, check_pins=False):
    k = len(blue)
    p = tuple(i ^ 1 for i in range(k))
    q = tuple((i + (1 if i % 2 else -1)) % k for i in range(k))
    red_sites = [i for i in range(k) if not blue[i]]
    blue_sites = [i for i in reversed(range(k)) if blue[i]]
    r = inverse(permutation(k, [red_sites, blue_sites]))
    assert not blue[0] and all(pair_data(s, t) == (True, k + 2)
                               for s, t in combinations((p, q, r), 2))
    a, b, c = check_double(p, q, r)
    la, lb = labels(a), labels(b)
    # Starting from the reference, directly integrate the forced powers of z.
    exponent_a, exponent_b = {}, {lb[0]: 0}
    for i in range(0, k, 2):
        exponent_a[la[i]] = blue[i] - exponent_b[lb[i]]
        power = blue[i + 1] - exponent_a[la[i + 1]]
        if i + 2 == k:
            assert abs(power) == expected_order
        else:
            exponent_b[lb[i + 1]] = power
    for i in range(k):
        j = c[i]
        difference = exponent_a[la[i]] + exponent_b[lb[i]] - exponent_a[la[j]] - exponent_b[lb[j]]
        assert difference % expected_order == 0
        if check_pins:
            known = (la[i] == la[0], lb[i] == lb[0], la[j] == la[0], lb[j] == lb[0])
            assert sum(known) <= 2
    first = check_double(c, a, b)
    second = check_double(first[2], first[0], first[1])
    assert [{len(row) for row in cycles(s)} for s in second] == [{4}, {8}, {2}]


if __name__ == "__main__":
    check_double((1, 0, 3, 2), (0, 2, 3, 1), (2, 1, 0, 3))
    check_double((1, 0, 2, 3), (0, 1, 3, 2), (1, 0, 2, 3))
    check_polygon((0, 1, 1, 0, 1, 0, 1, 1), 1, check_pins=True)
    check_polygon(tuple(i % 2 for i in range(18)), 9, check_pins=True)
    check_polygon((0, 1, 1, 1, 0, 0, 0, 1, 1, 1), 2)
    print("Verified row products, pair connectivity, ordered relators, recovery, and cyclic groups of orders 1, 2 and 9.")
