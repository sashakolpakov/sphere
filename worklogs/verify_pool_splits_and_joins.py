"""Compare complete labelled ball boundaries for a one-sided pool split and join."""

from double_bypass_block import complex_from_cells


def fan(polygon, root):
    index = polygon.index(root)
    rim = polygon[index:] + polygon[:index]
    return [(root, x, y) for x, y in zip(rim[1:], rim[2:])]


def cone(apex, faces):
    return [(apex, *face) for face in faces]


def rim_edges(path):
    return list(zip(path, path[1:]))


def compare(old, new, size_change):
    old_ball, old_faces, old_vertices, old_edges = complex_from_cells(old)
    new_ball, new_faces, new_vertices, new_edges = complex_from_cells(new)
    assert old_faces == new_faces and old_vertices == new_vertices and old_edges == new_edges
    assert new_ball.size() - old_ball.size() == size_change
    return old_ball.size(), new_ball.size(), len(old_faces)


def check(m, left_length, right_length):
    assert m >= 1 and min(left_length, right_length) >= 2
    path = ['a', *(f'j{i}' for i in range(1, m)), 'c']
    left = ['a', *(f'l{i}' for i in range(1, left_length)), 'c']
    right = ['a', *(f'r{i}' for i in range(1, right_length)), 'c']
    left_disk = fan(path + left[-2:0:-1], left[1])
    right_disk = fan(path + right[-2:0:-1], right[1])
    left_active = cone('V', rim_edges(left))
    right_active = cone('V', rim_edges(right))
    gate = [('V', 'a', 'c')]
    cap = fan(path, 'a') if m > 1 else []

    old = cone('P', left_active + right_active + left_disk + right_disk)
    left_pool = cone('L', left_active + left_disk + gate + cap)
    right_pool = cone('R', right_active + right_disk + gate + cap)
    split = compare(old, left_pool + right_pool, 2 * m)

    # This recipient has a private mirror apex W and an unrelated rim.
    recipient = ['a', 'h', 'k', 'c']
    recipient_active = cone('V', rim_edges(recipient))
    recipient_mirror = cone('W', rim_edges(recipient) + [('c', 'a')])
    fresh_pool = cone('F', recipient_active + recipient_mirror + gate)
    joined = cone('T', right_active + recipient_active + right_disk + cap + recipient_mirror)
    join = compare(right_pool + fresh_pool, joined, -2)
    return {'crosscut': m, 'left': left_length, 'right': right_length,
            'split_in_out_boundary': split, 'join_in_out_boundary': join}


def check_touched_rim():
    # The mirror path a-b-c meets the old circle again at b. The two far
    # triangles c-r-b and b-s-a meet only at b before the cap is inserted.
    near = ['a', 'p', 'c']
    far = ['a', 's', 'b', 'r', 'c']
    near_disk = [('a', 'p', 'b'), ('p', 'c', 'b')]
    far_disk = [('c', 'r', 'b'), ('b', 's', 'a')]
    near_active = cone('V', rim_edges(near))
    far_active = cone('V', rim_edges(far))
    separator = [('V', 'a', 'c'), ('a', 'b', 'c')]
    old = cone('P', near_active + near_disk + far_active + far_disk)
    new = cone('L', near_active + near_disk + separator)
    new += cone('R', far_active + far_disk + separator)
    return compare(old, new, 4)


if __name__ == '__main__':
    for case in ((1, 4, 3), (2, 5, 2), (7, 9, 6)):
        print(check(*case))
    print({"boundary_touching_crosscut": check_touched_rim()})
