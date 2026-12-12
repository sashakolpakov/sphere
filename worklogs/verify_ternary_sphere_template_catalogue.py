"""Enumerate seven-vertex sphere templates with three distinguished triangles."""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations

from verify_binary_sphere_template_catalogue import Example3, Triangulation3, has_four_connected_dual


def catalogue(through):
    if through < 11:
        return {}
    layer = {Example3.simplicialSphere().isoSig()}
    for _ in range(2):
        expanded = set()
        for signature in layer:
            tri = Triangulation3.fromIsoSig(signature)
            for i in range(tri.size()):
                new = Triangulation3(tri)
                assert new.pachner(new.tetrahedron(i))
                expanded.add(new.isoSig())
        layer = expanded
    weights = {}
    for n in range(11, through + 1):
        weight = Fraction()
        next_layer = set()
        for signature in layer:
            tri = Triangulation3.fromIsoSig(signature)
            assert tri.size() == n and tri.countVertices() == 7
            if has_four_connected_dual(tri):
                faces = [frozenset(face.vertex(i).index() for i in range(3))
                         for face in tri.triangles()]
                count = 0
                for a, b, c in combinations((face for face in faces if len(face) == 3), 3):
                    # The incidence graph has ten nodes, nine edges and must be connected.
                    if len(a | b | c) == 7 and sum(bool(x & y) for x, y in ((a,b),(a,c),(b,c))) >= 2:
                        count += 1
                if count:
                    weight += Fraction(count, len(tri.findAllIsomorphisms(tri)))
            if n < through:
                for index in range(tri.countTriangles()):
                    new = Triangulation3(tri)
                    if new.pachner(new.triangle(index)):
                        next_layer.add(new.isoSig())
        weights[n] = weight
        layer = next_layer
    return weights


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--through', default=13, type=int)
    for n, weight in catalogue(parser.parse_args().through).items():
        print(n, weight)
