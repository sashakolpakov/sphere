"""Check cover-forcing-links.md on the simplicial boundary of a 4-simplex."""
from collections import Counter, defaultdict
from itertools import combinations


def stellar_round(tetrahedra, next_vertex, omitted=()):
    """Star every tetrahedron except those in omitted, allocating fresh vertex labels."""
    omitted = set(omitted)
    children = set(omitted)
    centres = {}
    for tetrahedron in sorted(tetrahedra - omitted):
        centre = next_vertex
        next_vertex += 1
        centres[tetrahedron] = centre
        children.update((*face, centre) for face in combinations(tetrahedron, 3))
    assert len(children) == len(omitted) + 4 * len(centres)
    return children, centres, next_vertex


def edge_degrees(tetrahedra):
    return Counter(edge for tetrahedron in tetrahedra for edge in combinations(tetrahedron, 2))


def intrinsic_inverse(tetrahedra):
    """Only consult the current simplicial complex when finding terminal vertices and peeling."""
    incidences = Counter(v for tetrahedron in tetrahedra for v in tetrahedron)
    possible = {v for v, degree in incidences.items() if degree == 4}
    incident_faces = defaultdict(set)
    for tetrahedron in tetrahedra:
        for v in tetrahedron:
            if v in possible:
                incident_faces[v].add(tuple(w for w in tetrahedron if w != v))
    centres = {}
    for v, faces in incident_faces.items():
        boundary = tuple(sorted({w for face in faces for w in face}))
        if len(boundary) == 4 and faces == set(combinations(boundary, 3)):
            centres[v] = boundary

    degrees = edge_degrees(tetrahedra)
    width_three = {edge for edge, degree in degrees.items() if degree == 3}
    old_ends = sum(v not in centres for edge in width_three for v in edge)
    centre_ends = sum(v in centres for edge in width_three for v in edge)
    assert old_ends == centre_ends == 4 * len(centres)
    assert all((u in centres) != (v in centres) for u, v in width_three)
    assert all(edge in width_three for edge in degrees if any(v in centres for v in edge))

    previous = set()
    for tetrahedron in tetrahedra:
        active = [v for v in tetrahedron if v in centres]
        assert len(active) <= 1
        if not active:
            previous.add(tetrahedron)
        for v in tetrahedron:
            local = sum(tuple(sorted((v, w))) in width_three for w in tetrahedron if w != v)
            assert local == 3 if v in centres else local <= 1
    assert len(set(centres.values())) == len(centres)
    assert previous.isdisjoint(centres.values())
    previous.update(centres.values())
    return previous, centres, degrees, old_ends


def main():
    original_vertices = set(range(5))
    base = set(combinations(sorted(original_vertices), 4))
    m = len(base)
    s = (m + 5).bit_length()  # ceil(log2(m+6))
    stages = [base]
    first, first_centres, next_vertex = stellar_round(base, len(original_vertices))
    stages.append(first)
    tetrahedron_number = {tet: i for i, tet in enumerate(sorted(base), 1)}
    spokes = {(v, c): tetrahedron_number[tet] for tet, c in first_centres.items() for v in tet}

    for _ in range(s):
        full, _, next_vertex = stellar_round(stages[-1], next_vertex)
        stages.append(full)
    parents = stages[-1]
    eligible = defaultdict(list)
    for tet in sorted(parents):
        tagged = [edge for edge in combinations(tet, 2) if edge in spokes]
        if len(tagged) == 1:
            eligible[tagged[0]].append(tet)
    parent_degrees = edge_degrees(parents)
    selected = {}
    for edge, number in spokes.items():
        assert parent_degrees[edge] == 3 * 2**s
        assert len(eligible[edge]) >= 3 * 2**s - 6
        for tet in eligible[edge][:number]:
            assert tet not in selected
            selected[tet] = edge

    children, parent_centres, next_vertex = stellar_round(parents, next_vertex)
    stages.append(children)
    unchanged = set()
    for parent, edge in selected.items():
        c = parent_centres[parent]
        exceptions = {(*face, c) for face in combinations(parent, 3) if set(edge) <= set(face)}
        assert len(exceptions) == 2
        unchanged.update(exceptions)
    assert len(unchanged) == 4 * m * (m + 1)
    assert all(original_vertices.intersection(tet) for tet in unchanged)
    final, _, _ = stellar_round(children, next_vertex, unchanged)
    stages.append(final)
    assert len(final) == m * 4**(s + 3) - 12 * m * (m + 1)

    print(f"m={m}, s={s}, stage tetrahedron counts {[len(stage) for stage in stages]}")
    print(f"Eligible parents per spoke: {min(map(len, eligible.values()))} to "
          f"{max(map(len, eligible.values()))}; selected {len(selected)} parents.")
    print(f"Final unstarred children visible at original vertices: {len(unchanged)}.")
    current = final
    for j in range(len(stages) - 1, 0, -1):
        previous, centres, degrees, end_count = intrinsic_inverse(current)
        assert previous == stages[j - 1], j
        if j == len(stages) - 1:
            widths = {i: {degrees[e] for e, number in spokes.items() if number == i}
                      for i in range(1, m + 1)}
            assert widths == {i: {12 * 2**s - 2*i} for i in range(1, m + 1)}
            assert previous - set(centres.values()) == unchanged
            print(f"Four spoke widths per tetrahedron: {[next(iter(v)) for v in widths.values()]}.")
        print(f"Inverse {j}: {len(centres)} terminal centres, "
              f"{end_count} width-three ends on each side, exact previous triangulation recovered.")
        current = previous
    assert current == base


if __name__ == "__main__":
    main()
