"""Construct prefix-basis certificates for inflation trees and compile their disk systems."""

from itertools import pairwise, permutations

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_two_face_portal_word_certificates import compile_certificate


def prefix_difference(left, right):
    before = (-left,) if left else ()
    return multiply(before, (right,))


def transport_cost(conjugators):
    path = [(), *conjugators, ()]
    return sum(len(multiply(a, inverse(b))) for a, b in pairwise(path))


def local_certificate(order):
    """Bring active letters from outer order to natural order by Hurwitz moves."""
    active = {
        label: prefix_difference(pos - 1, pos) for pos, label in enumerate(order, 1)
    }
    conjugators = []
    for label in range(1, len(order) + 1):
        prior = order[: order.index(label)]
        conjugators.append(inverse(multiply(*(active[j] for j in prior if j > label))))
    assert multiply(
        *(multiply(inverse(q), active[i], q) for i, q in enumerate(conjugators, 1))
    ) == (len(order),)
    return conjugators


def normalized(values):
    rank = {v: i for i, v in enumerate(sorted(values), 1)}
    return tuple(rank[v] for v in values)


def separable_tree(order):
    """A leaf is None. Raise ValueError when no direct or skew split exists."""
    if len(order) == 1:
        return None
    for cut in range(1, len(order)):
        left, right = order[:cut], order[cut:]
        if max(left) < min(right):
            return (1, 2), (
                separable_tree(normalized(left)),
                separable_tree(normalized(right)),
            )
        if min(left) > max(right):
            return (2, 1), (
                separable_tree(normalized(right)),
                separable_tree(normalized(left)),
            )
    raise ValueError("not separable")


def expanded_order(tree, first=1):
    if tree is None:
        return (first,)
    order, children = tree
    blocks = {}
    for i, child in enumerate(children, 1):
        blocks[i] = expanded_order(child, first)
        first += len(blocks[i])
    return sum((blocks[i] for i in order), ())


def assemble(tree):
    outer = expanded_order(tree)
    pos = {label: j for j, label in enumerate(outer, 1)}
    h = len(outer)
    active = {label: prefix_difference(j - 1, j) for label, j in pos.items()}
    transport = {}

    def visit(node, first, suffix):
        if node is None:
            transport[first] = suffix
            return 0
        order, children = node
        starts = {}
        sizes = {}
        next_label = first
        for i, child in enumerate(children, 1):
            starts[i] = next_label
            sizes[i] = len(expanded_order(child))
            next_label += sizes[i]
        left = min(pos[i] for i in range(first, next_label)) - 1
        end = left
        images = {}
        for j, i in enumerate(order, 1):
            end += sizes[i]
            images[j] = prefix_difference(left, end)
        local = local_certificate(order)
        bound = (1 if left == 0 else 2) * transport_cost(local)
        for i, (child, q) in enumerate(zip(children, local), 1):
            bound += visit(child, starts[i], multiply(evaluate(q, images), suffix))
        return bound

    bound = visit(tree, 1, ())
    conjugators = [transport[i] for i in range(1, h + 1)]
    assert transport_cost(conjugators) <= bound
    assert multiply(
        *(
            multiply(inverse(transport[i]), active[i], transport[i])
            for i in range(1, h + 1)
        )
    ) == (h,)
    words = {2 * i - 1: active[i] for i in range(1, h + 1)}
    words[0] = multiply((-h,), inverse(transport[1]))
    for i in range(1, h + 1):
        words[2 * i] = multiply(transport[i], inverse(transport.get(i + 1, ())))
    input_cost = sum((1 + band % 2) * len(word) for band, word in words.items())
    assert 2 * sum(map(len, active.values())) == 4 * h - 2
    assert input_cost <= 4 * h - 1 + bound
    _, _, paid, _ = compile_certificate(outer, words)
    assert paid <= input_cost
    return input_cost, paid


def baxter_and_runs(outer):
    count = 0
    baxter = True
    for i in range(1, len(outer)):
        left, right = outer.index(i), outer.index(i + 1)
        middle = outer[min(left, right) + 1 : max(left, right)]
        high = [value > i + 1 for value in middle]
        ascending = left < right
        if high != sorted(high, reverse=not ascending):
            baxter = False
        selected = high if ascending else [True, *high]
        count += sum(
            bit and (j == 0 or not selected[j - 1]) for j, bit in enumerate(selected)
        )
    return baxter, count


def main():
    for h, expected in enumerate((1, 2, 6, 22, 90, 394), 1):
        seen = 0
        largest = 0
        for outer in permutations(range(1, h + 1)):
            try:
                tree = separable_tree(outer)
            except ValueError:
                continue
            assert expanded_order(tree) == outer
            cost, _ = assemble(tree)
            assert cost <= 4 * h - 1 + 4 * (h - 1)
            seen += 1
            largest = max(largest, cost)
        assert seen == expected
        print(f"h={h} separable permutations={seen} maximum input cost={largest}")
    nonseparable = ((2, 4, 1, 3), (None,) * 4)
    reverse = ((3, 2, 1), (None,) * 3)
    mixed = ((3, 1, 4, 2), (nonseparable, reverse, nonseparable, None))
    for tree in (nonseparable, mixed, ((2, 1), (mixed, mixed))):
        cost, paid = assemble(tree)
        print(
            f"mixed skeleton h={len(expanded_order(tree))} input cost={cost} retained={paid}"
        )
    for h, expected in enumerate((1, 2, 6, 22, 92, 422, 2074), 1):
        seen = 0
        for outer in permutations(range(1, h + 1)):
            baxter, runs = baxter_and_runs(outer)
            if not baxter and h > 6:
                continue
            tree = (outer, (None,) * h) if h > 1 else None
            cost, _ = assemble(tree)
            assert cost == 4 * h - 1 + 2 * runs
            if baxter:
                assert cost <= 6 * h - 3
                seen += 1
        assert seen == expected
        print(f"h={h} Baxter certificates={seen} input bound={6 * h - 3}")


if __name__ == "__main__":
    main()
