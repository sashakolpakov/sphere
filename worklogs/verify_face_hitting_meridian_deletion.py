"""Check the face-hitting deletion formula using actual sides of Regina triangulations."""

from itertools import combinations

from regina import engine as regina


def rank(vectors):
    basis = {}
    for value in vectors:
        while value:
            pivot = value.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = value
                break
            value ^= basis[pivot]
    return len(basis)


def graph_cycles(edges, selected):
    """Return an edge-vector basis for cycles in the selected primal subgraph."""
    pivots = {}
    cycles = []
    for edge in selected:
        a, b = edges[edge]
        ends = (1 << a) ^ (1 << b)
        chain = 1 << edge
        while ends and ends.bit_length() in pivots:
            earlier_ends, earlier_chain = pivots[ends.bit_length()]
            ends ^= earlier_ends
            chain ^= earlier_chain
        if ends:
            pivots[ends.bit_length()] = ends, chain
        else:
            cycles.append(chain)
    return cycles, len(pivots)


def peel(disks):
    """Remove disks across free dual edges, then count closed surface pieces."""
    rows = {edge: tuple(faces) for edge, faces in disks.items()}
    incident = {}
    for edge, faces in rows.items():
        for face in faces:
            incident.setdefault(face, []).append(edge)
    assert all(len(sides) <= 2 for sides in incident.values())
    leaves = [face for face, sides in incident.items() if len(sides) == 1]
    peeled = 0
    while leaves:
        face = leaves.pop()
        if len(incident[face]) != 1:
            continue
        edge = incident[face][0]
        for other in rows.pop(edge):
            incident[other].remove(edge)
            if len(incident[other]) == 1:
                leaves.append(other)
        peeled += 1
    unseen = set(rows)
    closed = 0
    while unseen:
        stack = [unseen.pop()]
        closed += 1
        while stack:
            for face in rows[stack.pop()]:
                assert len(incident[face]) == 2
                for edge in incident[face]:
                    if edge in unseen:
                        unseen.remove(edge)
                        stack.append(edge)
    return peeled, closed


def check(tri):
    assert tri.isValid() and tri.isConnected() and tri.isClosed() and tri.isOrientable()
    edges = [(e.vertex(0).index(), e.vertex(1).index()) for e in tri.edges()]
    faces = [tuple(f.edge(i).index() for i in range(3)) for f in tri.triangles()]
    boundaries = []
    meridians = [[] for _ in edges]
    for face, sides in enumerate(faces):
        value = 0
        for edge in sides:
            value ^= 1 << edge
            meridians[edge].append(face)
        boundaries.append(value)
    homology = tri.homology()
    betti = homology.rank() + homology.torsionRank(2)
    boundary_rank = rank(boundaries)
    checked = 0
    restrictions = set()
    for size in range(tri.countVertices() - 1, len(edges) + 1):
        for chosen in combinations(range(len(edges)), size):
            chosen_edges = set(chosen)
            if not all(chosen_edges.intersection(sides) for sides in faces):
                continue
            cycles, tree_rank = graph_cycles(edges, chosen)
            if tree_rank != tri.countVertices() - 1:
                continue
            image = rank([*boundaries, *cycles]) - boundary_rank
            kept = {edge: meridian for edge, meridian in enumerate(meridians)
                    if edge not in chosen_edges}
            rows = []
            for meridian in kept.values():
                value = 0
                for face in meridian:
                    value ^= 1 << face
                rows.append(value)
            native_rank = rank(rows)
            assert tri.size() + 1 - native_rank == betti + len(cycles) - image
            peeled, closed = peel(kept)
            assert closed == betti - image == len(rows) - native_rank
            if image == betti:
                assert peeled == len(rows)
            restrictions.add((betti, image))
            checked += 1
    return checked, restrictions


def main():
    examples = regina.Example3
    tables = [examples.threeSphere(), examples.simplicialSphere(),
              examples.lens(4, 1), examples.s2xs1(), examples.threeTorus(),
              examples.poincare(), examples.rp3rp3()]
    total = 0
    restrictions = set()
    for tri in tables:
        checked, ranks = check(tri)
        total += checked
        restrictions.update(ranks)
    assert {b for b, _ in restrictions} >= {0, 1, 2, 3}
    assert any(image < b for b, image in restrictions)
    print(f"{total} connected face-hitting sets on {len(tables)} triangulations")
    print("Binary Betti number and restriction ranks:", sorted(restrictions))


if __name__ == "__main__":
    main()
