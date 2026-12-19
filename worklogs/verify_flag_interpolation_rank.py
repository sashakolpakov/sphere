"""Check the flag interpolation matrix over a prime field on rational homology spheres.

PYTHONPATH=/tmp/tetra-regina-runtime:worklogs python3 -B worklogs/verify_flag_interpolation_rank.py
"""

from itertools import permutations

from verify_all_k_cuts_planar_bipartite_and_crown import rank_mod_p
from verify_alternating_johansson_pairs import compose, cycles, inverse
from verify_flag_origami_realization import flag_matchings, regina


def interpolation_matrix(matchings, t, prime):
    a, b, c = matchings
    size = len(a)
    rows = []
    for rotation, opposite in ((a, c), (c, b)):
        for cycle in cycles(rotation):
            row = [0] * size
            for i in cycle:
                row[i] += 1
                row[opposite[i]] -= 1
            rows.append(row)

    successor = compose(inverse(b), a)
    assert all(len(triple) == 3 for triple in cycles(successor))
    # On a triple T = S - S², so T(I + tT)^(-1) = (T - tT²)/(1 + 3t²).
    scale = pow(1 + 3 * t * t, -1, prime)
    for pair in cycles(b):
        row = [0] * size
        for i in pair:
            j = successor[i]
            row[i] += 2 * t * scale
            row[j] += (1 - t) * scale
            row[successor[j]] -= (1 + t) * scale
        rows.append(row)
    return rows


def check_example(name, tri, prime, parameters):
    assert tri.homology().rank() == 0
    matchings = flag_matchings(tri)
    size = len(matchings[0])
    # The flag routine enumerates the oriented orders of each tetrahedron
    # lexicographically. Read the proposed kernel directly from Regina.
    vertices = [
        tetra.vertex(order[0]).index()
        for tetra in tri.tetrahedra()
        for order in permutations(range(4))
        if regina.Perm4(*order).sign() == tetra.orientation()
    ]
    assert len(vertices) == size and len(set(vertices)) == tri.countVertices()
    target = size - tri.countVertices()
    for t in parameters:
        rows = interpolation_matrix(matchings, t, prime)
        for row in rows:
            totals = [0] * tri.countVertices()
            for vertex, value in zip(vertices, row):
                totals[vertex] += value
            assert all(value % prime == 0 for value in totals)
        rank = rank_mod_p(rows, prime)
        assert rank == target, (name, t, rank, target)
    print(f"{name}: n={size}, V={tri.countVertices()}, rank={target}")


if __name__ == "__main__":
    examples = (
        ("threeSphere", regina.Example3.threeSphere()),
        ("simplicialSphere", regina.Example3.simplicialSphere()),
        ("lens(5,2)", regina.Example3.lens(5, 2)),
        ("lens(7,2)", regina.Example3.lens(7, 2)),
        ("poincare", regina.Example3.poincare()),
    )
    prime, parameters = 1009, (2, 3)
    for name, triangulation in examples:
        check_example(name, triangulation, prime, parameters)
    print(f"Ranks verified modulo {prime} at t = {parameters}.")
