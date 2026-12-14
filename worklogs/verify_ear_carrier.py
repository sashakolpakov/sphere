"""Find and check short mod-two carriers for completed ear matching spheres."""

from argparse import ArgumentParser
from collections import defaultdict, deque

from verify_crossed_ear_portal import (
    cap_word,
    carry,
    check_numerical_rail,
    prepare_ear,
    switch_ears,
)
from verify_crossing_ear_matchings import chart, ear, factorial_jobs, lower_slope, tip
from verify_native_permutation_path_fillings import cap
from verify_repeated_radial_splices import R


def boundary_history(width, seed):
    sites = 4 * width
    tri, names, _ = chart(sites)
    unused = set(range(sites))
    previous = None
    pairs = []
    for step, current in enumerate(factorial_jobs(width, seed)):
        unused.difference_update(current)
        for site in current:
            names = prepare_ear(tri, names, ear(site))
        tri, names = switch_ears(tri, names, *(tip(site) for site in current))
        names[f"axis_{step}"] = names["middle"]
        allowed = {names[f"q{i}"] for i in range(3 * sites)} | {names["m"]}
        excluded = {vertex.index() for vertex in tri.vertices()} - allowed
        slope = lower_slope(tri, names, current, previous, unused, excluded)
        anchors = {names["middle"]}
        if previous is not None:
            anchors.add(names[tip(previous[0])])
        marked = []
        for j, (index, _, order) in enumerate(slope):
            tetra = tri.tetrahedron(index)
            if any(tetra.vertex(k).index() in anchors for k in order[1:]):
                marked.append(j)

        base = tri.size()
        filled = R.Triangulation3(tri)
        cap(filled, slope, False, False)
        names = carry(tri, filled, names)
        names[f"front_centre_{step}"] = (
            filled.tetrahedron(base + 2 * len(slope)).vertex(0).index()
        )
        for j in marked:
            names[f"front_detour_{step}_{j}"] = (
                filled.tetrahedron(base + 2 * j).vertex(0).index()
            )
        base = filled.size()
        tri, names = cap_word(filled, names, "t", ("middle", tip(current[0])))
        for j in (0, 2, 4):
            names[f"rear_{step}_{j}"] = tri.tetrahedron(base + j).vertex(0).index()
        pairs.append(tuple(3 * site + 1 for site in current))
        previous = current

    assert tri.isValid() and tri.isClosed()
    check_numerical_rail(tri, names, 3 * sites, pairs, pairs[-1])
    return tri, set(names.values())


def tetrahedral_part(tri, allowed):
    cells, faces, edges, vertices = set(), set(), set(), set()
    for tetra in tri.tetrahedra():
        corners = {tetra.vertex(i).index() for i in range(4)}
        if corners <= allowed:
            cells.add(tetra.index())
            faces.update(tetra.triangle(i).index() for i in range(4))
            edges.update(tetra.edge(i).index() for i in range(6))
            vertices.update(corners)
    return cells, faces, edges, vertices


def face_edges(face):
    return tuple(face.edge(i).index() for i in range(3))


def boundary(edges):
    result = 0
    for edge in edges:
        result ^= 1 << edge
    return result


def independent(pivots, chain):
    while chain:
        pivot = chain.bit_length() - 1
        if pivot not in pivots:
            pivots[pivot] = chain
            return True
        chain ^= pivots[pivot]
    return False


def check_complex(tri, face_ids):
    edges, vertices, pivots = set(), set(), {}
    neighbours = defaultdict(set)
    for index in face_ids:
        face = tri.triangle(index)
        sides = face_edges(face)
        independent(pivots, boundary(sides))
        edges.update(sides)
    for index in edges:
        edge = tri.edge(index)
        a, b = (edge.vertex(j).index() for j in range(2))
        vertices.update((a, b))
        neighbours[a].add(b)
        neighbours[b].add(a)
    unreached = vertices.copy()
    stack = [unreached.pop()]
    while stack:
        new = neighbours[stack.pop()] & unreached
        unreached -= new
        stack.extend(new)
    assert not unreached
    return edges, len(edges) - len(vertices) + 1 - len(pivots)


def carrier(tri, allowed):
    cells, original_faces, original_edges, vertices = tetrahedral_part(tri, allowed)
    sides, missing = {}, {}
    incident = defaultdict(set)
    queue = deque()
    for face in tri.triangles():
        index = face.index()
        if index in original_faces or any(
            face.vertex(i).index() not in vertices for i in range(3)
        ):
            continue
        edges = face_edges(face)
        assert len(set(edges)) == 3
        sides[index] = edges
        missing[index] = set(edges) - original_edges
        for edge in missing[index]:
            incident[edge].add(index)
        if len(missing[index]) <= 1:
            queue.append(index)

    # A reference triangle expresses one new edge using two already known edges.
    reference, reduced, dependencies = {}, {}, {}
    cycles = []
    while queue:
        index = queue.popleft()
        remaining = missing[index]
        chain = boundary(e for e in sides[index] if e in original_edges)
        used = set()
        for e in sides[index]:
            if e in reference:
                chain ^= reduced[e]
                used.update(dependencies[e])
                used.add(e)
        if not remaining:
            cycles.append((len(used), index, chain, used))
            continue
        (edge,) = remaining
        reference[edge], reduced[edge], dependencies[edge] = index, chain, used
        for other in incident[edge]:
            missing[other].discard(edge)
            if other != index and len(missing[other]) == 1:
                queue.append(other)

    pivots = {}
    for index in original_faces:
        independent(pivots, boundary(face_edges(tri.triangle(index))))
    added_faces, used_edges = set(), set()
    for _, index, chain, used in sorted(cycles):
        if independent(pivots, chain):
            added_faces.add(index)
            used_edges.update(used)
    added_faces.update(reference[e] for e in used_edges)

    # Rebuild both complexes directly from the selected ambient face IDs.
    old_edges, before = check_complex(tri, original_faces)
    new_edges, after = check_complex(tri, original_faces | added_faces)
    assert old_edges == original_edges and new_edges - old_edges == used_edges
    assert len(added_faces) == before - after + len(used_edges)
    return len(cells), before, len(used_edges), len(added_faces), after


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("width", type=int, nargs="?", default=6)
    parser.add_argument("--seed", type=int, default=13)
    args = parser.parse_args()
    tri, allowed = boundary_history(args.width, args.seed)
    tetrahedra, before, extra_edges, extra_faces, after = carrier(tri, allowed)
    print(
        f"Width {args.width}, seed {args.seed}, chronological tetrahedra {tri.size()}"
    )
    print(f"Retained tetrahedra {tetrahedra}, initial b1 {before}")
    print(
        f"Added true edges {extra_edges}, added true triangles {extra_faces}, final b1 {after}"
    )
