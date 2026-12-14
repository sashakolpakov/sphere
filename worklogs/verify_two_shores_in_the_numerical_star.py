"""Read the two blue boundary-star leaves of each disk on the numerical tk circle."""

import argparse
from collections import defaultdict, deque

from verify_mirrored_ear_unlink import material
from verify_printed_rose_exterior_disks import independent_orders, template_disk
from verify_repeated_radial_splices import link_data
from verify_scar_forest_windows import Components, cut_interface
from verify_split_guard_ear_sequence import construct


def check_red_tree(tri, guard, red):
    link, _, materials = link_data(tri, guard)
    vertices = {v for v, value in materials.items() if value in red}
    components = Components()
    for edge in link.edges():
        a, b = (edge.vertex(i).index() for i in range(2))
        if a in vertices and b in vertices:
            assert components.join(a, b)
    assert len({components.root(v) for v in vertices}) == 1


def first_shore(start, local_edges, shore_rows):
    queue = deque([(start, 1)])
    seen = {start}
    while queue:
        vertex, length = queue.popleft()
        if vertex in shore_rows:
            return vertex, length
        for near in local_edges[vertex] - seen:
            seen.add(near)
            queue.append((near, length + 1))
    raise AssertionError("The numerical spoke does not reach the disk in its guard chart")


def verify(width, seed):
    sites_jobs = independent_orders(width, seed)
    tri, names, history = construct(None, split=False, sites_jobs=sites_jobs)
    red = {names["t"], *(names[f"time{i}"] for i in range(len(history)))}
    disks = [template_disk(tri, names, history, i, red)[0] for i in range(len(history))]
    _, shore_rows, segments = cut_interface(tri, red, disks, with_segments=True)
    spokes = defaultdict(list)
    local = defaultdict(lambda: defaultdict(set))
    for face_id, (a, b) in segments.items():
        vertices = set(material(tri.triangle(face_id)))
        if {names["t"], names["k"]} <= vertices:
            (blue,) = vertices - {names["t"], names["k"]}
            spokes[blue].append((a, b))
        if len(vertices & red) == 2:
            (blue,) = vertices - red
            local[blue][a].add(b)
            local[blue][b].add(a)

    hub = None
    lengths = []
    for i, (_, _, _, tag) in enumerate(history):
        guard = names[tag]
        check_red_tree(tri, guard, red)
        left, right = spokes[guard]
        (centre,) = set(left) & set(right)
        if hub is None:
            hub = centre
        assert centre == hub and centre not in shore_rows
        reached = set()
        for spoke in (left, right):
            (start,) = set(spoke) - {hub}
            shore, length = first_shore(start, local[guard], shore_rows)
            assert shore_rows[shore] == i
            reached.add(shore)
            lengths.append(length)
        assert len(reached) == 2
    assert len(shore_rows) == len(lengths)
    print(f"{len(history)} rows, {len(lengths)} distinct leaves, native arm lengths {lengths}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=4)
    parser.add_argument("--seed", type=int, default=3)
    options = parser.parse_args()
    verify(options.width, options.seed)
