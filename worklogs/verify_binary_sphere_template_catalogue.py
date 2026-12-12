"""Regenerate a finite catalogue of marked five-vertex spheres for binary joins."""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations

try:
    from regina import Example3, Triangulation3
except ImportError:
    from regina.engine import Example3, Triangulation3


# Additional three-vertex seeds, found by a closed orientable census at six
# and seven tetrahedra. Their eligibility is checked independently below, so
# completeness of that census is immaterial to the enlarged lower inventory.
EXTRA_UNARY_SEEDS = {
    6: ("gLLAQbddefffabbaabb", "gLLAQbdeefffabaadab",
        "gLLAQbdeefffabaapav", "gLLMQcdeefffarauttg"),
    7: ("hLLAMkbdeefgggabaaibbb", "hLLAMkbdeefgggabaaivvv",
        "hLLAMkbdeefgggabaalbbb", "hLLAMkbdeefgggabaambbf",
        "hLLAMkbdeefgggabaambff", "hLLAMkcedefgggaabahbbb",
        "hLLAPkcedegfggaakaakof", "hLLLQkbcffgfggacxxugcc",
        "hLLLQkbdfgfggfabahabbb", "hLLLQkbefefgggaaaaadco",
        "hLLLQkbefgfgfgaaadddgc", "hLLLQkccfegfggaoadakfo",
        "hLLLQkccfgegfgaoaatrkg"),
}


def has_four_connected_dual(tri):
    # Each edge receives its vector of fundamental-cycle incidences over F_2.
    # A pair forms a cut precisely when the two vectors agree. All cuts in
    # a closed 4-regular dual are even, so this tests 4-edge-connectivity.
    adjacency = [[] for _ in range(tri.size())]
    endpoints = []
    for face in tri.triangles():
        a, b = (e.simplex().index() for e in face.embeddings())
        edge = len(endpoints)
        endpoints.append((a, b))
        adjacency[a].append((b, edge))
        adjacency[b].append((a, edge))
    parent = {0: (-1, -1)}
    order = [0]
    for a in order:
        for b, edge in adjacency[a]:
            if b not in parent:
                parent[b] = a, edge
                order.append(b)
    assert len(order) == tri.size()
    tree = {edge for _, edge in parent.values()}
    masks = [0] * len(endpoints)
    subtotal = [0] * tri.size()
    for edge, (a, b) in enumerate(endpoints):
        if edge not in tree:
            masks[edge] = 1 << edge
            subtotal[a] ^= masks[edge]
            subtotal[b] ^= masks[edge]
    for b in reversed(order[1:]):
        a, edge = parent[b]
        masks[edge] = subtotal[b]
        subtotal[a] ^= masks[edge]
    return 0 not in masks and len(set(masks)) == len(masks)


def portal_weights(tri, arity=2):
    # Closed automorphisms preserve each true vertex set and transport the
    # qualified pairs. Each open table closes uniquely from its boundary
    # triples by matching names, so no pair from a different closed table
    # yields the same registered template. Orbit-stabilizer gives the mass
    # from number of unordered pairs divided by |Aut(closed table)|.
    if not has_four_connected_dual(tri):
        return Fraction(), 0
    triples = [
        frozenset(f.vertex(i).index() for i in range(3))
        for f in tri.triangles()
    ]
    eligible = [s for s in triples if len(s) == 3]
    if arity == 1:
        count = len(eligible)
    elif arity == 2:
        count = sum(len(a | b) == 5 for a, b in combinations(eligible, 2))
    else:
        raise ValueError("this finite catalogue enumerates unary and binary ports")
    if not count:
        return Fraction(), 0
    return Fraction(count, len(tri.findAllIsomorphisms(tri))), count


def catalogue(through, arity=2, extra_unary=False):
    """Return weights, closed library sizes, and qualifying portal counts by size."""
    if extra_unary and arity != 1:
        raise ValueError("the extra seeds are unary")
    if arity == 1:
        seed = Triangulation3.fromIsoSig("eLPkbcdddacbff")
        assert seed.isValid() and seed.isClosed() and seed.countVertices() == 3 and seed.isSphere()
    elif arity == 2:
        seed = Example3.simplicialSphere()
    else:
        raise ValueError("this finite catalogue enumerates unary and binary ports")
    if through < seed.size():
        return {}, {}, {}
    layer = {seed.isoSig()}
    weights, sizes, pairs = {}, {}, {}
    for n in range(seed.size(), through + 1):
        if extra_unary:
            for signature in EXTRA_UNARY_SEEDS.get(n, ()):
                tri = Triangulation3.fromIsoSig(signature)
                assert tri.isValid() and tri.isClosed() and tri.isSphere()
                assert tri.size() == n and tri.countVertices() == 3
                assert portal_weights(tri, 1)[0] > 0
                layer.add(tri.isoSig())
        weight = Fraction()
        pair_count = 0
        next_layer = set()
        for signature in layer:
            tri = Triangulation3.fromIsoSig(signature)
            assert tri.size() == n and tri.countVertices() == 2 * arity + 1
            mass, actual = portal_weights(tri, arity)
            weight += mass
            pair_count += actual
            if n < through:
                for index in range(tri.countTriangles()):
                    new = Triangulation3(tri)
                    if new.pachner(new.triangle(index)):
                        next_layer.add(new.isoSig())
        weights[n], sizes[n], pairs[n] = weight, len(layer), pair_count
        layer = next_layer
    return weights, sizes, pairs


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", default=10, type=int)
    parser.add_argument("--arity", default=2, type=int, choices=(1, 2))
    parser.add_argument("--extra-unary", action="store_true")
    args = parser.parse_args()
    weights, sizes, pairs = catalogue(args.through, args.arity, args.extra_unary)
    for n, mass in weights.items():
        print(n, sizes[n], pairs[n], mass)
