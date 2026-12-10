"""Build and recognize the cubical fillings of alternating Johansson diagrams.

Run with Regina on the Python path, for example

    PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_johansson_cube_fillings.py

Add --census12 to recognize all degree-12 fillings.

Each triple of theta gives one cube. Six monotone tetrahedra triangulate it.
Vertex-link Euler characteristics and the closed/sphere tests below are computed
by Regina from the actual face table, independently of the diagram-group test.
"""

import argparse
from collections import Counter
from itertools import permutations

import verify_alternating_johansson_pairs as diagrams

try:
    from regina import engine as regina
except ImportError:
    import regina


def orbit_count(*tables):
    unseen = set(range(len(tables[0])))
    total = 0
    while unseen:
        queue = [unseen.pop()]
        for x in queue:
            for table in tables:
                y = table[x]
                if y in unseen:
                    unseen.remove(y)
                    queue.append(y)
        total += 1
    return total


def predicted_links(a, b, theta):
    """Numbers of vertices and total link Euler characteristics by rank."""
    n = len(theta)
    compose, inverse = diagrams.compose, diagrams.inverse
    a_count, b_count = len(diagrams.cycles(a)), len(diagrams.cycles(b))
    mixed = len(diagrams.cycles(compose(inverse(a), b)))
    single_positive = compose(theta, compose(inverse(b), theta))
    single_negative = compose(theta, compose(a, theta))
    vertices = (
        orbit_count(a, theta),
        orbit_count(a, single_positive),
        orbit_count(b, single_negative),
        orbit_count(b, theta),
    )
    euler = (
        a_count - n // 6,
        a_count + mixed - n // 2,
        b_count + mixed - n // 2,
        b_count - n // 6,
    )
    return vertices, euler


def cubical_filling(a, b, theta):
    """Six tetrahedra per cube, with local vertex labels equal to ranks."""
    cells = diagrams.cycles(theta)
    assert all(len(cell) == 3 for cell in cells)
    theta_back = diagrams.inverse(theta)
    b_back = diagrams.inverse(b)
    filling = regina.Triangulation3()
    tets = {
        order: filling.newTetrahedron()
        for cell in cells
        for order in permutations(cell)
    }
    identity = regina.Perm4()
    for order, tet in tets.items():
        for face in range(4):
            if tet.adjacentTetrahedron(face) is not None:
                continue
            if face in (1, 2):
                # An internal diagonal face exchanges two successive steps.
                target = list(order)
                target[face - 1], target[face] = target[face], target[face - 1]
            else:
                # The all-zero vertex is omitted on a square with bit 1;
                # the all-one vertex is omitted on a square with bit 0.
                omitted_axis = order[0] if face == 0 else order[2]
                x = theta[omitted_axis]
                d = b_back[x] if face == 0 else a[x]
                axes = {x: d, theta[x]: theta_back[d], theta_back[x]: theta[d]}
                target = [axes[axis] for axis in order]
            tet.join(face, tets[tuple(target)], identity)
    assert filling.size() == 6 * len(cells)
    return filling


def recognize(a, b, theta):
    filling = cubical_filling(a, b, theta)
    assert filling.isValid() and filling.isOrientable()
    expected_vertices, expected_euler = predicted_links(a, b, theta)
    link_euler = [[] for _ in range(4)]
    for vertex in filling.vertices():
        rank = vertex.embedding(0).vertex()
        link_euler[rank].append(vertex.linkEulerChar())
    assert tuple(map(len, link_euler)) == expected_vertices
    assert tuple(map(sum, link_euler)) == expected_euler
    closed = all(
        chi == 2 * count for count, chi in zip(expected_vertices, expected_euler)
    )
    assert filling.isClosed() == closed
    sphere = filling.isSphere()
    generators, words = diagrams.triangle_words(a, b, theta)
    certificate = diagrams.certify_trivial(generators, words)
    assert not certificate["certified_sphere"] or sphere
    return filling, closed, sphere


def fold_is_onto(a, b, theta):
    """Test the ordinary subgroup image of the corner graph in the diagonal graph.

    The two parts of the corner graph are A- and B-cycles. Each incidence x
    has edge label given by its theta-triple, and a label is one particular
    oriented edge of the target. Fold repeated outgoing or incoming labels.
    """

    def membership(cycles):
        return {x: index for index, orbit in enumerate(cycles) for x in orbit}

    a_cycles, b_cycles = diagrams.cycles(a), diagrams.cycles(b)
    left, right = membership(a_cycles), membership(b_cycles)
    label = membership(diagrams.cycles(theta))
    parent = list(range(len(a_cycles) + len(b_cycles)))

    def root(x):
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    while True:
        targets = {}
        changed = False
        for x in range(len(a)):
            u, v = left[x], len(a_cycles) + right[x]
            for source, end in ((u, v), (v, u)):
                key = root(source), label[x]
                if key in targets:
                    first, second = root(targets[key]), root(end)
                    if first != second:
                        parent[second] = first
                        changed = True
                else:
                    targets[key] = end
        if not changed:
            break
    # All target edges are hit before and after folding. An onto immersion
    # on pi_1 cannot have two distinct preimages of the same vertex: a
    # reduced path between them would lift the same loop as a based loop
    # in the source. Thus surjectivity is equivalent to vertex bijectivity.
    target_vertices = orbit_count(a, theta) + orbit_count(b, theta)
    return len({root(x) for x in range(len(parent))}) == target_vertices


def census12():
    fixed_theta, representatives, matchings = diagrams.census12_matchings()
    typed_count = 0
    untyped = {}
    signatures = {"sphere": set(), "closed nonsphere": set(), "nonclosed": set()}
    sphere_folds = {}
    for a, b, theta in diagrams.typed_extensions(
        fixed_theta, representatives, matchings
    ):
        typed_count += 1
        filling, closed, sphere = recognize(a, b, theta)
        if sphere:
            status = "sphere"
        elif closed:
            status = "closed nonsphere"
        else:
            status = "nonclosed"
        diagram, orderings = diagrams.plane_map_code(a, b)
        sister = diagrams.untyped_sister_code(a, b, theta, orderings)
        signature = filling.isoSig()
        record = (status, signature)
        assert untyped.setdefault((diagram, sister), record) == record
        signatures[status].add(signature)
        vertices, euler = predicted_links(a, b, theta)
        extreme_spheres = all(euler[i] == 2 * vertices[i] for i in (0, 3))
        onto = fold_is_onto(a, b, theta)
        if extreme_spheres and onto:
            assert sphere
        if sphere:
            assert extreme_spheres
            assert sphere_folds.setdefault((diagram, sister), onto) == onto
    by_status = Counter(status for status, _ in untyped.values())
    sizes = {status: len(records) for status, records in signatures.items()}
    assert typed_count == 836 and len(untyped) == 257
    assert by_status == {"sphere": 181, "closed nonsphere": 26, "nonclosed": 50}
    assert sizes == {"sphere": 173, "closed nonsphere": 24, "nonclosed": 49}
    fold_counts = Counter(sphere_folds.values())
    assert fold_counts == {True: 177, False: 4}
    print(f"Degree 12: {typed_count} typed and {len(untyped)} untyped extensions.")
    print("  sphere diagram group images: 177 onto, 4 proper and normally generating")
    for status in signatures:
        print(f"  {status}: {by_status[status]} untyped, {sizes[status]} isosigs")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--census12", action="store_true", help="recognize the full degree-12 census"
    )
    args = parser.parse_args()
    if args.census12:
        census12()
        return
    counts = Counter()
    for a in diagrams.cycle_type_representatives(6):
        for b in permutations(range(6)):
            if not diagrams.planar(a, b):
                continue
            for theta in diagrams.sister_maps(a, b):
                _, closed, sphere = recognize(a, b, theta)
                counts[closed, sphere] += 1
    assert counts == {(True, True): 72, (True, False): 16, (False, False): 27}
    print("Degree 6: 72 spheres, 16 closed nonspheres, 27 nonclosed fillings.")

    a = (0, 3, 1, 8, 6, 2, 11, 4, 5, 9, 7, 10)
    b = (3, 1, 0, 7, 2, 6, 9, 4, 5, 10, 8, 11)
    signatures = Counter()
    for theta in diagrams.sister_maps(a, b):
        filling, closed, sphere = recognize(a, b, theta)
        assert closed and sphere and filling.size() == 24
        signatures[filling.isoSig()] += 1
    assert sorted(signatures.values()) == [2, 2]
    print("Degree 12: four sister maps give two unlabelled 24-tetrahedron spheres.")
    for signature, count in sorted(signatures.items()):
        print(f"  {signature} ({count} maps)")


if __name__ == "__main__":
    main()
