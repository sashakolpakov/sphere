"""Verify two independent clasp choices through two completed private-handle exchanges."""

from itertools import product

from verify_clasped_rear_pole_restoration import restore_clasped_state
from verify_detached_cuff_clasp import clasp_detached_state
from verify_green_gap_limb_linking import (
    boundary_vertices,
    is_closed,
    linking_cochain,
    signed_edge,
)
from verify_two_sparse_private_handle_exchanges import (
    first_detached,
    second_detached,
    second_fold,
)


def cuffs_at(sphere, rows, start):
    return [
        [
            signed_edge(sphere.tetrahedron(rows[f"{family} {i}"]), 2, 3)
            for i in range(start + 1, start + 5)
        ]
        for family in ("front", "rear")
    ]


def occurrences(mesh, walk):
    result = []
    for i, sign in walk:
        emb = mesh.edge(i).embedding(0)
        p = emb.vertices()
        result.append((emb.tetrahedron().index(), p[int(sign < 0)], p[int(sign > 0)]))
    return result


def two_clasps(n, first_green, next_private, next_green, *, restore=True):
    sphere, rows, strand, pending = first_detached(n, first_green, next_private)
    spent = {*range(1, 7), first_green - 1, first_green}
    dormant = set(range(n)) - spent
    state, strand, _ = clasp_detached_state(
        sphere,
        rows,
        cuffs_at(sphere, rows, 1),
        dormant,
        watch=strand,
        restore_ports=restore,
    )
    if restore:
        sphere, first_loops, _, rows, strand = restore_clasped_state(
            state, dormant, watch=strand
        )
    else:
        sphere, _, _, red, greens, _, rows = state
        first_loops = [red, *greens]

    sizes = [sphere.size()]
    counts = [len(loop) for loop in first_loops]
    watch = [ref for loop in first_loops for ref in occurrences(sphere, loop)]
    parts, carry, _ = second_fold(
        sphere, rows, strand, pending, next_private, next_green, extra_marks=watch
    )
    sizes.append(parts[0].size())
    sphere, rows, carried, _, available = second_detached(
        n, next_green, next_private, spent, parts, carry
    )
    sizes.append(sphere.size())
    watch = carried[len(strand) :]
    material = {
        k: v for k, v in rows.items() if k.startswith(("front ", "rear ", "mount "))
    }
    state, watch, _ = clasp_detached_state(
        sphere,
        material,
        cuffs_at(sphere, material, next_private),
        available,
        watch=watch,
        restore_ports=restore,
    )
    if restore:
        sphere, second_loops, poles, _, watch = restore_clasped_state(
            state, available, watch=watch
        )
    else:
        sphere, _, _, red, greens, _, _ = state
        second_loops = [red, *greens]
        poles = {}
    sizes.append(sphere.size())
    transferred = [signed_edge(sphere.tetrahedron(i), a, b) for i, a, b in watch]
    groups = []
    start = 0
    for count in counts:
        groups.append(transferred[start : start + count])
        start += count
    assert start == len(transferred)
    first_red, *first_greens = groups
    next_red, *next_greens = second_loops
    cycles = [first_red, next_red, *first_greens, *next_greens]
    nodes = []
    for cycle in cycles:
        pairs = boundary_vertices(sphere, cycle)
        vertices = {u for u, _ in pairs}
        assert is_closed(pairs) and len(vertices) == len(cycle)
        nodes.append(vertices)
    assert nodes[0].isdisjoint(nodes[1])
    assert all(nodes[i].isdisjoint(nodes[j]) for i, j in product((0, 1), range(2, 6)))
    if restore:
        assert all(
            nodes[i] & nodes[j] == {poles["w"]} for i, j in product((2, 3), (4, 5))
        )
    readings = []
    for red in (first_red, next_red):
        co = linking_cochain(sphere, red)
        readings.append(
            tuple(int(sum(s * co.get(e, 0) for e, s in walk)) for walk in cycles[2:])
        )
    assert readings == [(0, 1, 0, 0), (0, 0, 0, 1)]
    return sphere, sizes, readings


if __name__ == "__main__":
    same_size = []
    for n, first_green, start, next_green in (
        (36, 23, 10, 30),
        (36, 30, 10, 23),
        (48, 17, 23, 37),
        (48, 37, 23, 17),
    ):
        for restore in (False, True):
            sphere, sizes, readings = two_clasps(
                n, first_green, start, next_green, restore=restore
            )
            print(
                n, first_green, start, next_green, restore, sizes, readings, flush=True
            )
            if restore and n == 48:
                same_size.append(sphere)
    a, b = same_size
    assert a.size() == b.size() == 1678 and a.isIsomorphicTo(b) is None
    print("The two fully restored 1,678-tetrahedron spheres are non-isomorphic.")
