"""Compare tree merges, prefix extraction, and the triangular equations in a free group."""

from itertools import groupby, permutations

from verify_cheap_page_free_basis_repair import inverse, multiply


def merge_tree(spatial):
    if len(spatial) == 1:
        item, = spatial
        return {item: (item,)}, 0, 0
    mid = len(spatial) // 2
    left, left_moves, left_switches = merge_tree(spatial[:mid])
    right, right_moves, right_switches = merge_tree(spatial[mid:])
    moves = left_moves + right_moves
    runs = 0
    outputs = {}
    for use_right, items in groupby(sorted(spatial), key=lambda item: item in right):
        runs += 1
        if use_right:
            prefix = multiply(*(left[item] for item in sorted(left)))
            moves += bool(left)
            for item in items:
                outputs[item] = multiply(prefix, right[item], inverse(prefix))
        else:
            for item in items:
                outputs[item] = left.pop(item)
    assert multiply(*outputs.values()) == spatial
    return outputs, moves, left_switches + right_switches + runs - 1


def verify(spatial):
    conjugates, moves, switches = merge_tree(spatial)
    assert moves <= switches + len(spatial) - 1
    for index, item in enumerate(spatial):
        initial = spatial[:index]
        future = tuple(j for j in initial if j > item)
        assert conjugates[item] == multiply(future, (item,), inverse(future))
        earlier = sorted(j for j in initial if j < item)
        assert multiply(*(conjugates[j] for j in earlier), future) == initial


if __name__ == '__main__':
    tested = 0
    for size in range(1, 8):
        for order in permutations(range(1, size + 1)):
            verify(order)
            tested += 1
    print(f'Checked both free-group identities and the block count on {tested} orders.')
