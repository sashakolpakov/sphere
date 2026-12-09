"""Read the logarithmic decoration's binary edge labels on a single fixed simplicial sphere."""
from collections import Counter, defaultdict
from itertools import combinations
from math import log2

from verify_cover_decoration import intrinsic_inverse, stellar_round


def dihedral_orders(cycle):
    for direction in (cycle, cycle[::-1]):
        for start in range(len(direction)):
            yield direction[start:] + direction[:start]


def canonical_word(word):
    return min(dihedral_orders(tuple(word)))


def around_vertex(faces, vertex):
    """Order the triangles of a simplicial surface incident to a vertex."""
    adjacent = defaultdict(list)
    edge_face = {}
    for face in faces:
        if vertex not in face:
            continue
        a, b = (w for w in face if w != vertex)
        adjacent[a].append(b)
        adjacent[b].append(a)
        edge_face[a, b] = edge_face[b, a] = face
    assert adjacent and all(len(neighbors) == 2 for neighbors in adjacent.values())
    first = min(adjacent)
    previous, current = first, min(adjacent[first])
    ordered = [edge_face[previous, current]]
    while current != first:
        a, b = adjacent[current]
        after = a if a != previous else b
        ordered.append(edge_face[current, after])
        previous, current = current, after
    assert len(ordered) == len(adjacent) == len(set(ordered))
    return ordered


def surface_link(tetrahedra, vertex):
    return {tuple(w for w in tet if w != vertex) for tet in tetrahedra if vertex in tet}


def peel_surface(faces):
    """Recover the previous surface and its marked faces only from the current link."""
    degrees = Counter(v for face in faces for v in face)
    new_points = {v for v, degree in degrees.items() if degree == 3}
    boundaries = defaultdict(set)
    old = set()
    for face in faces:
        marked = new_points.intersection(face)
        assert len(marked) <= 1
        if marked:
            point = next(iter(marked))
            boundaries[point].add(tuple(v for v in face if v != point))
        else:
            old.add(face)
    restored = {}
    for point, edges in boundaries.items():
        triangle = tuple(sorted({v for edge in edges for v in edge}))
        assert len(triangle) == 3 and edges == set(combinations(triangle, 2))
        assert triangle not in old and triangle not in restored
        restored[triangle] = point
    return old | restored.keys(), restored


def read_endpoint_word(final_link, other_endpoint):
    """Only consult this endpoint's final link and its spoke cusp."""
    before_last, last_marks = peel_surface(final_link)
    sectors, sector_marks = peel_surface(before_last)
    bits = []
    for face in around_vertex(sectors, other_endpoint):
        centre = sector_marks[face]
        children = [tuple(sorted((*edge, centre))) for edge in combinations(face, 2)
                    if other_endpoint in edge]
        assert len(children) == 2 and all(child in before_last for child in children)
        number = sum(child in last_marks for child in children)
        assert number in (1, 2)
        bits.append(number - 1)
    return canonical_word(bits)


def active_spokes(tetrahedra, spoke_to_owner):
    active = {}
    for tet in tetrahedra:
        spokes = [edge for edge in combinations(tet, 2) if edge in spoke_to_owner]
        if spokes:
            active[tet] = spokes
    return active


def main():
    original_vertices = set(range(5))
    base = set(combinations(sorted(original_vertices), 4))
    m = len(base)
    length, s = 3, 0
    while length < 32 + 2 * log2(m + 1):
        length *= 2
        s += 1
    first, first_centres, next_vertex = stellar_round(base, m)
    stages = [base, first]
    spokes = {}
    for i, tet in enumerate(sorted(base)):
        for v in tet:
            spokes[v, first_centres[tet]] = i
    for _ in range(s):
        before = stages[-1]
        marked = active_spokes(before, spokes)
        assert all(original_vertices.intersection(tet) for tet in marked)
        after, _, next_vertex = stellar_round(before, next_vertex, before - marked.keys())
        stages.append(after)
    parents = stages[-1]
    active = active_spokes(parents, spokes)
    rings = {}
    masks = set()
    for edge in spokes:
        v, c = edge
        link = surface_link(active, v)
        ring = tuple(tuple(sorted((*face, v))) for face in around_vertex(link, c))
        ring = min(dihedral_orders(ring),
                   key=lambda order: tuple(len(active[tet]) > 1 for tet in order))
        mask = tuple(len(active[tet]) > 1 for tet in ring)
        assert len(ring) == length and sum(mask) <= 6
        rings[edge] = ring
        masks.add(mask)
    assert len(masks) == 1
    forced = masks.pop()

    # Equal Hamming weights ensure that the five tags have equal final spoke degrees.
    words, distinct = [], set()
    available = [j for j, flag in enumerate(forced) if not flag]
    for zeros in combinations(available, 2):
        word = tuple(int(j not in zeros) for j in range(length))
        key = canonical_word(word)
        if key not in distinct:
            words.append(word)
            distinct.add(key)
        if len(words) == m:
            break
    assert len(words) == m
    children, parent_centres, next_vertex = stellar_round(parents, next_vertex, parents - active.keys())
    stages.append(children)
    default = set(active_spokes(children, spokes))
    marked = default.copy()
    for edge, ring in rings.items():
        v, c = edge
        for parent, bit in zip(ring, words[spokes[edge]]):
            if bit:
                continue
            assert active[parent] == [edge]
            centre = parent_centres[parent]
            on_spoke = [(*face, centre) for face in combinations(parent, 3) if set(edge) <= set(face)]
            assert len(on_spoke) == 2
            marked.remove(on_spoke[0])
            alternative = tuple(w for w in parent if w != c) + (centre,)
            assert v in alternative and alternative not in marked
            marked.add(alternative)
    assert len(marked) == len(default)
    assert all(original_vertices.intersection(tet) for tet in marked)
    final, _, _ = stellar_round(children, next_vertex, children - marked)
    stages.append(final)
    assert len(final) <= (48 * length - 32) * m
    endpoints = {u for edge in spokes for u in edge}
    endpoint_links = {u: surface_link(final, u) for u in endpoints}
    for (v, c), owner in spokes.items():
        expected = canonical_word(words[owner])
        assert read_endpoint_word(endpoint_links[v], c) == expected
        assert read_endpoint_word(endpoint_links[c], v) == expected
        width = sum(c in face for face in endpoint_links[v])
        assert width == 4 * length - 2

    current = final
    for j in range(len(stages) - 1, 0, -1):
        previous, centres, _, _ = intrinsic_inverse(current)
        assert previous == stages[j - 1]
        if j == len(stages) - 1:
            assert set(centres.values()) == marked
        current = previous
    print(f"m={m}, s={s}, L={length}, {sum(forced)} forced positions")
    print(f"Stage tetrahedron counts: {[len(stage) for stage in stages]}")
    print(f"All {len(spokes)} spokes have degree {4 * length - 2}; "
          f"all {2 * len(spokes)} endpoint words identify the correct one of {m} tetrahedra.")
    print(f"All {len(stages)-1} inverse rounds recovered the exact preceding triangulation. "
          f"Final size {len(final)}, bound {(48 * length - 32) * m}.")


if __name__ == "__main__":
    main()
