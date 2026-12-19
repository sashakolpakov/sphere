"""Test the relative rotation and both presentations of the mixed cubic substitution."""

from itertools import permutations
from itertools import product as choices

from verify_cyclic_periodic_anchor import free_reduce, tietze_trivial
from verify_three_phase_planar_interpolations import (
    cycles,
    inverse,
    orbits,
    perm,
    product,
)
from verify_trivalent_five_point_lifts import check as check_lift


def dart(occurrence, positive):
    return 2 * occurrence + int(not positive)


def add_turns(turn, signed_occurrences):
    for (_, b), (a, _) in zip(
        signed_occurrences, signed_occurrences[1:] + signed_occurrences[:1]
    ):
        turn[b], turn[a] = a, b


def rotations(size, pole_orders):
    cyclic_orders = []
    for order in pole_orders:
        cyclic_orders.append([dart(i, True) for i in order])
        cyclic_orders.append([dart(i, False) for i in reversed(order)])
    return perm(2 * size, *cyclic_orders)


def relative(rot, internal, external):
    """Follow the face permutation between external darts of an open rotation."""
    successor = {}
    seen = set()
    for name, x in enumerate(external):
        y = rot[x]
        while y in internal:
            assert y not in seen
            seen.add(y)
            y = rot[internal[y]]
        successor[name] = external.index(y)
    unseen = set(internal) - seen
    closed_faces = 0
    while unseen:
        x = next(iter(unseen))
        while x in unseen:
            unseen.remove(x)
            x = rot[internal[x]]
        closed_faces += 1
    return successor, closed_faces


def check_relative():
    # Old x slots 0,1,2. Slot 0 becomes G's negative x; y slots
    # 3,4,5 belong to old word,G,H. z slots 6,7,8 belong to G,G,H.
    old_boundary = [dart(i, p) for i in range(3) for p in (True, False)]
    new_boundary = [dart(3, p) for p in (True, False)] + old_boundary[2:]
    internal = {}
    for word in [
        [(0, False), (4, True), (6, False), (7, True)],
        [(5, False), (8, True)],
    ]:
        add_turns(internal, [(dart(i, p), dart(i, not p)) for i, p in word])
    matched = []
    for x_order in ((0, 1, 2), (0, 2, 1)):
        old, faces = relative(rotations(3, [x_order]), {}, old_boundary)
        assert faces == 0
        valid = []
        for ys, zs in choices(((3, 4, 5), (3, 5, 4)), ((6, 7, 8), (6, 8, 7))):
            rot = rotations(9, [x_order, ys, zs])
            boundary, faces = relative(rot, internal, new_boundary)
            # Cap the six exterior ends by singleton darts just to read connectivity.
            partial = tuple(internal.get(i, i) for i in range(18))
            components = orbits([rot, partial])
            external_sets = {
                frozenset(index for index, y in enumerate(new_boundary) if y in block)
                for block in components
            }
            assert external_sets == {frozenset((0, 2, 4)), frozenset((1, 3, 5))}
            if boundary == old and faces == 2:
                valid.append((ys, zs))
        assert len(valid) == 2
        matched.append(valid)
    return matched


def diagram(words, orders):
    count = sum(map(len, words))
    turn = {}
    signs = []
    labels = [abs(x) for word in words for x in word]
    active = []
    offset = 0
    for row, word in enumerate(words, 1):
        word_darts = []
        for i, x in enumerate(word, offset):
            word_darts.append((dart(i, x > 0), dart(i, x < 0)))
            signs.append(row if x > 0 else -row)
        add_turns(turn, word_darts)
        active.append([a for a, _ in word_darts])
        offset += len(word)
    for i, order in enumerate(orders, 1):
        assert sorted(order) == [pos for pos, label in enumerate(labels) if label == i]
        assert len(order) == 3
    dual = [[signs[j] for j in order] for order in orders]
    w = rotations(count, orders)
    j = tuple(i ^ 1 for i in range(2 * count))
    jp = tuple(turn[i] for i in range(2 * count))
    assert product(j, w, j) == inverse(w)
    assert len(turn) == 2 * count
    euler = len(cycles(w)) - count + len(cycles(product(w, jp)))
    return w, j, jp, active, dual, len(orbits([w, jp])), euler


def cyclic(word):
    return min((tuple(word[i:] + word[:i]) for i in range(len(word))), default=())


def check_example(words, selected, orders, expect_trivial):
    # Normalize a monochromatic negative x by replacing its generator by its inverse.
    negatives = sum(row.count(-1) for row in words)
    if negatives:
        assert negatives == 3
        words = [[-x if x == -1 else x for x in row] for row in words]
        orders = [tuple(reversed(orders[0])), *orders[1:]]
    old = diagram(words, orders)
    assert old[-2:] == (1, 2)
    g = len(words)
    total = sum(map(len, words))
    y, z = g + 1, g + 2
    transformed = [list(row) for row in words]
    row, index = selected
    assert transformed[row][index] == 1
    slot = sum(len(w) for w in words[:row]) + index
    transformed[row][index] = y
    transformed.extend([[-1, y, -z, z], [-y, z]])

    # H identifies z with y; G then identifies y with x. Compare cyclic rows literally.
    assert transformed[-1] == [-y, z]
    z_to_y = {z: y, -z: -y}
    assert free_reduce([z_to_y.get(x, x) for x in transformed[-2]]) == [-1, y]
    letter_map = {y: 1, -y: -1}
    assert [[letter_map.get(x, x) for x in w] for w in transformed[:-2]] == words
    occurrences = [x for word in transformed for x in word]
    assert all({r, -r} <= set(occurrences) for r in (1, y, z))

    new_x = tuple(total if x == slot else x for x in orders[0])
    y_occurrences = (slot, total + 1, total + 4)
    z_occurrences = (total + 2, total + 3, total + 5)
    passed = 0
    for y_order, z_order in choices(
        permutations(y_occurrences[1:]), permutations(z_occurrences[1:])
    ):
        new_orders = [
            new_x,
            *orders[1:],
            (y_occurrences[0], *y_order),
            (z_occurrences[0], *z_order),
        ]
        w, j, jp, active, dual, components, euler = diagram(transformed, new_orders)
        if (components, euler) != (1, 2):
            continue
        passed += 1
        # z's dual row sets H=1; y's sets G=the inverse of the old word name.
        label = row + 1
        assert cyclic(free_reduce(dual[-1])) == (z,)
        without_h = free_reduce([i for i in dual[-2] if abs(i) != z])
        assert cyclic(without_h) == cyclic([label, y])
        dual_old = [
            [
                -label if entry == y else label if entry == -y else entry
                for entry in word
            ]
            for word in dual[:-2]
        ]
        assert list(map(cyclic, dual_old)) == list(map(cyclic, old[4]))
        eta = perm(len(w), *active)
        gamma = product(j, inverse(eta), j)
        assert product(inverse(eta), j, eta) == jp
        if expect_trivial:
            tietze_trivial(g, [free_reduce(r) for r in words])
            tietze_trivial(g, [free_reduce(r) for r in old[4]])
            assert check_lift(w, j, eta, gamma, trivial=True) is not None
    assert passed == 2


def main():
    check_relative()
    check_example([[1, 1, 1]], (0, 1), [(0, 1, 2)], False)
    words = [[1], [-2, 1, 2, 1, 2]]
    x_order, y_order = (0, 2, 4), (1, 3, 5)
    for selected in ((0, 0), (1, 1), (1, 3)):
        check_example(words, selected, [x_order, y_order], True)
    negative = [[-x if x == 1 else x for x in row] for row in words]
    check_example(negative, (1, 3), [tuple(reversed(x_order)), y_order], True)
    print(
        "Verified both relative boundary rotations, the two eliminations, and the native five-position relation lifts."
    )


if __name__ == "__main__":
    main()
