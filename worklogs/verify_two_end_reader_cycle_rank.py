"""Trace the physical marker gaps and test the cycle-rank quotient on paired charts."""

from itertools import permutations, product

from verify_paired_residual_theta import band_rotation


def orbit(successor, root):
    result = [root]
    point = successor[root]
    while point != root:
        assert point not in result
        result.append(point)
        point = successor[point]
    return result


def check_reader(order):
    g = len(order)
    n = 2 * g + 1
    guard = ("r", 0)
    first = [guard] + [(letter, i) for i in range(g) for letter in ("x", "y")]
    second = [guard] + [(letter, i) for i in order for letter in ("x", "y")]
    a, b, vertex = band_rotation(first, second)
    names = orbit({z: a[b[z]] for z in first}, guard)
    positions = {z: j for j, z in enumerate(names)}
    lam = [0] * n
    for z in first:
        lam[positions[b[z]]] = positions[z]
    kappa = [lam[n - 1 - i] for i in range(n)]
    tail = [(("b", n - 1 - t, 1), ("c", kappa.index(t), 1)) for t in range(n)]
    stock = [
        (name, i, sign)
        for i in range(n)
        for name, sign in (("a", 0), ("b", 0), ("c", 0), ("a", 1))
    ] + [dart for pair in tail for dart in pair]
    successor = dict(zip(stock, stock[1:] + stock[:1]))
    cut = {
        (name, i, sign): successor[name, i, sign ^ (name in ("a", "b"))]
        for name, i, sign in stock
    }
    trace = orbit(cut, ("a", 0, 0))
    expected = [("a", i, 0) for i in range(n)]
    for t, (big_b, big_c) in enumerate(tail):
        i = n - 1 - t
        expected.extend((big_b, ("c", i, 0), ("a", i, 1), ("b", i, 0), big_c))
    assert trace == expected

    rotation = orbit(vertex, (guard, 0))
    cut_guard = rotation.index((guard, 1))
    small_o = {((("x", i), 0), (("y", i), 1)): i for i in range(g)}
    small_e = {((("x", i), 1), (("y", i), 0)): i for i in range(g)}
    seen = []
    large_o = 0
    for j, left in enumerate(rotation):
        right = rotation[(j + 1) % len(rotation)]
        if (left, right) in small_o:
            assert j > cut_guard
            seen.append(small_o[left, right])
        elif (left, right) in small_e:
            assert j < cut_guard
        elif left[1] == 0:
            assert j < cut_guard
            large_o += 1
    assert sorted(seen) == list(range(g))
    assert large_o == g + 1
    donor_order = orbit({lam[t]: t for t in range(n)}, 0)
    big = {guard} | {("y", i) for i in range(g)}
    assert [z for z in names if z in big] == [
        names[t] for t in donor_order if names[t] in big
    ]


def cycle_masks(p):
    seen = set()
    masks = []
    for v in range(len(p)):
        if v not in seen:
            vertices = orbit(p, v)
            seen.update(vertices)
            masks.append(sum(1 << i for i in vertices))
    return masks


def rank(masks):
    pivots = {}
    for row in masks:
        while row:
            pivot = row.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = row
                break
            row ^= pivots[pivot]
    return len(pivots)


def check_quotient(left, right, g):
    # Keep g as the additional common guard index.
    left = left + (g,)
    right = right + (g,)
    stars = cycle_masks(left) + cycle_masks(right)
    seen = set()
    components = 0
    for start in range(g + 1):
        if start in seen:
            continue
        todo = [start]
        components += 1
        while todo:
            current = todo.pop()
            if current not in seen:
                seen.add(current)
                todo.extend((left[current], right[current]))
    expected = g + 1 - len(stars) + components
    reader = [(1 << i) | (1 << g) for i in range(g)]
    assert rank(stars + reader) - rank(stars) == expected
    inverse_left = {target: source for source, target in enumerate(left)}
    product_cycles = len(cycle_masks(tuple(inverse_left[z] for z in right)))
    geodesic = len(stars) == len(left) + product_cycles
    assert geodesic == (expected == 0)


if __name__ == "__main__":
    from math import factorial

    for g in range(1, 8):
        for order in permutations(range(g)):
            check_reader(order)
        print(f"genus {g}: checked the actual gaps on {factorial(g)} reader charts")
    for g in range(1, 6):
        for left, right in product(permutations(range(g)), repeat=2):
            check_quotient(left, right, g)
        print(f"genus {g}: checked cycle-rank image for {factorial(g) ** 2} pairs of end maps")
