"""Check the unmarked annular dual inverse on closed simplicial 3-spheres."""

import argparse
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from random import Random


def polygon_order(rim):
    """Walk the degree-two dual adjacency about one primal edge."""
    first = min(rim)
    order = [first]
    prev, now = first, min(rim[first])
    while now != first:
        assert now not in order and len(rim[now]) == 2
        order.append(now)
        nxt, = rim[now] - {prev}
        prev, now = now, nxt
    assert len(order) == len(rim) and len(order) >= 3
    return order


def annular_triangles(outside, inside, flip=False):
    for i, v in enumerate(outside):
        yield v, outside[(i + 1) % len(outside)], inside[i]
        yield v, inside[i], inside[i - 1]
    if flip:
        assert len(inside) == 4
        inside = inside[1:] + inside[:1]
    # Alternately remove the first and last ear, giving at most two new diagonals per rim site.
    lo, hi = 0, len(inside) - 1
    while hi - lo > 2:
        if lo + hi == len(inside) - 1:
            yield inside[hi], inside[lo], inside[lo + 1]
            lo += 1
        else:
            yield inside[hi - 1], inside[hi], inside[lo]
            hi -= 1
    yield inside[lo], inside[lo + 1], inside[hi]


def encode(tetrahedra, rng, flip_edges=frozenset()):
    faces = defaultdict(list)
    vertex_degree = Counter()
    for i, tet in enumerate(tetrahedra):
        vertex_degree.update(tet)
        for face in combinations(sorted(tet), 3):
            faces[face].append(i)
    first_centre = 1 + max(vertex_degree)
    per_edge = defaultdict(lambda: defaultdict(set))
    old_dual = set()
    for face, cells in faces.items():
        a, b = (first_centre + i for i in cells)
        old_dual.add(frozenset((a, b)))
        for edge in combinations(face, 2):
            per_edge[edge][a].add(b)
            per_edge[edge][b].add(a)

    next_ring = first_centre + len(tetrahedra)
    output = []
    for edge, rim in per_edge.items():
        outside = polygon_order(rim)
        start = rng.randrange(len(outside))
        outside = outside[start:] + outside[:start]
        if rng.randrange(2):
            outside.reverse()
        inside = list(range(next_ring, next_ring + len(outside)))
        next_ring += len(outside)
        for triangle in annular_triangles(outside, inside, edge in flip_edges):
            for apex in edge:
                output.append(tuple(sorted((*triangle, apex))))
    assert len(set(output)) == len(output) == 36 * len(tetrahedra) - 4 * len(per_edge)
    return output, vertex_degree, old_dual


def decode(tetrahedra):
    neighbours = defaultdict(set)
    face_counts = Counter()
    for tet in tetrahedra:
        assert len(set(tet)) == 4
        for a, b in combinations(tet, 2):
            neighbours[a].add(b)
            neighbours[b].add(a)
        face_counts.update(combinations(sorted(tet), 3))
    assert set(face_counts.values()) == {2}
    degrees = {v: len(adj) for v, adj in neighbours.items()}
    centres = {v for v, d in degrees.items() if d == 20}
    apices = {v for v, d in degrees.items() if d >= 16 and d != 20}
    assert all(d % 8 == 0 for v, d in degrees.items() if v in apices)
    assert all(6 <= d <= 8 for v, d in degrees.items() if v not in centres | apices)
    recovered = [frozenset(neighbours[v] & apices) for v in centres]
    assert all(len(t) == 4 for t in recovered) and len(set(recovered)) == len(recovered)
    dual = {frozenset((v, w)) for v in centres for w in neighbours[v] & centres}
    return set(recovered), degrees, dual


def verify_sphere(tetrahedra):
    import regina

    tri = regina.Triangulation3()
    cells = [tri.newTetrahedron() for _ in tetrahedra]
    unpaired = {}
    for i, tet in enumerate(tetrahedra):
        for c in range(4):
            f = frozenset(tet) - {tet[c]}
            if f in unpaired:
                j, d = unpaired.pop(f)
                other = tetrahedra[j]
                perm = regina.Perm4(*(other.index(v) if k != c else d for k, v in enumerate(tet)))
                cells[i].join(c, cells[j], perm)
            else:
                unpaired[f] = (i, c)
    assert not unpaired
    assert tri.isValid() and tri.isClosed() and tri.isSphere()
    return tri


def replace_tetrahedron(tetrahedra, index):
    centre = 1 + max(v for tet in tetrahedra for v in tet)
    old = tetrahedra[index]
    return tetrahedra[:index] + tetrahedra[index + 1:] + [(*face, centre) for face in combinations(old, 3)]


def check(name, original, seed, use_regina):
    rng = Random(seed)
    output, expected_degrees, expected_dual = encode(original, rng)
    labels = sorted({v for tet in output for v in tet})
    scrambled = rng.sample(labels, len(labels))
    rename = dict(zip(labels, scrambled))
    cells = [tuple(rng.sample([rename[v] for v in tet], 4)) for tet in output]
    rng.shuffle(cells)
    recovered, degrees, dual = decode(cells)
    assert recovered == {frozenset(rename[v] for v in t) for t in original}
    assert dual == {frozenset(rename[v] for v in edge) for edge in expected_dual}
    assert all(degrees[rename[v]] == 4 * t for v, t in expected_degrees.items())
    if use_regina:
        verify_sphere(cells)
    print(f"{name}: {len(original)} original tetrahedra, {len(cells)} encoded; "
          f"valences {sorted(Counter(degrees.values()))}")


def cap_diagonals(cells):
    """Name each inner diagonal by its old primal edge and its two slots."""
    neighbours = defaultdict(set)
    for cell in cells:
        for v in cell:
            neighbours[v].update(w for w in cell if w != v)
    centres = {v for v in neighbours if len(neighbours[v]) == 20}
    apices = {v for v in neighbours if len(neighbours[v]) >= 16} - centres
    slots = {v: neighbours[v] & centres for v in neighbours if v not in centres | apices}
    codes = {}
    for left, pair in slots.items():
        for right in neighbours[left] & slots.keys():
            if left < right and not (pair & slots[right]):
                edge = tuple(sorted(neighbours[left] & apices))
                assert len(edge) == 2 and set(edge) == neighbours[right] & apices
                # Each old centre is identified by its four old primal vertices.
                ends = [frozenset(frozenset(neighbours[c] & apices) for c in slots[ring])
                        for ring in (left, right)]
                codes.setdefault(edge, set()).add(frozenset(ends))
    return codes


def check_flag_diagonals(original):
    simplex_ids = {}
    flags = []
    for tet in original:
        for order in permutations(tet):
            chain = [frozenset(order[:length]) for length in range(1, 5)]
            flags.append(tuple(simplex_ids.setdefault(face, len(simplex_ids)) for face in chain))
    ranks = {address: len(face) - 1 for face, address in simplex_ids.items()}
    candidates = {tuple(sorted((v, w))) for tet in flags for v, w in combinations(tet, 2)
                  if {ranks[v], ranks[w]} in ({1, 3}, {1, 2}, {0, 2})}
    assert len(candidates) == 18 * len(original)
    flipped = set(sorted(candidates)[::2])
    baseline, _, _ = encode(flags, Random(45))
    variant, _, _ = encode(flags, Random(45), flipped)
    assert len(variant) * 12 == 9024 * len(original) - 96 * len({v for t in original for v in t})
    before, after = cap_diagonals(baseline), cap_diagonals(variant)
    assert {edge for edge in before.keys() | after.keys() if before.get(edge) != after.get(edge)} == flipped
    for edge in candidates:
        assert len(before[edge]) == len(after[edge]) == 1
    print(f"{len(candidates)} square polygons, all {len(flipped)} switched diagonals recovered")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regina", action="store_true", help="also recognize each encoded sphere")
    args = parser.parse_args()
    simplex = list(combinations(range(5), 4))
    check_flag_diagonals(simplex)
    refined = simplex.copy()
    for i in (0, -1, 1, -2, 0, -1):
        refined = replace_tetrahedron(refined, i % len(refined))
    cross_polytope = list(product((0, 1), (2, 3), (4, 5), (6, 7)))
    for seed, (name, cells) in enumerate((("4-simplex boundary", simplex),
                                           ("uneven stellar subdivisions", refined),
                                           ("cross-polytope boundary", cross_polytope))):
        check(name, cells, seed, args.regina)


if __name__ == "__main__":
    main()
