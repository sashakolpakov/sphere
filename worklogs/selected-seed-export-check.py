"""Check the local 8-to-10 export, including its still-present a-side collar.

This is a relative ball replacement, not a complete repeatable seed query.
The output cap's aVs face attaches to P, not directly to an earlier donor.
"""
from collections import defaultdict
from itertools import combinations
import json

import regina


class Block:
    def __init__(self, names):
        self.names = names
        self.tri = regina.Triangulation3()
        self.tets = {key: self.tri.newTetrahedron() for key in names}

    def join(self, left, right, face, target=None):
        target = target or face
        lhs, rhs = self.names[left], self.names[right]
        omit_l = next(i for i, x in enumerate(lhs) if x not in face)
        omit_r = next(i for i, x in enumerate(rhs) if x not in target)
        mapping = dict(zip(face, target))
        p = [omit_r if i == omit_l else rhs.index(mapping[x])
             for i, x in enumerate(lhs)]
        self.tets[left].join(omit_l, self.tets[right], regina.Perm4(*p))

    def boundary_signature(self):
        vertices, edges, faces = defaultdict(list), defaultdict(list), []
        for key, tet in self.tets.items():
            labels = self.names[key]
            for facet in range(4):
                if tet.adjacentTetrahedron(facet) is not None:
                    continue
                face = tuple(sorted(x for i, x in enumerate(labels) if i != facet))
                faces.append(face)
                for i, x in enumerate(labels):
                    if i != facet:
                        vertices[tet.vertex(i).index()].append((face, x))
                for x, y in combinations(face, 2):
                    i, j = labels.index(x), labels.index(y)
                    local_edge = regina.Edge3.edgeNumber[i][j]
                    mapping = tet.edgeMapping(local_edge)
                    edges[tet.edge(local_edge).index()].append(
                        ((face, x, y), int(mapping[0] != i)))
        assert len(faces) == len(set(faces)), "Boundary face marks must be unique"
        # An edge's arbitrary global orientation is removed by normalizing
        # against its first marked occurrence. Relative directions remain.
        oriented_edges = sorted(
            tuple((tag, sign ^ min(occ)[1]) for tag, sign in sorted(occ))
            for occ in edges.values())
        return (sorted(faces), sorted(tuple(sorted(v)) for v in vertices.values()),
                oriented_edges)


def input_block():
    p = Block(dict(A="a1sw", B="b2sw", T1="1sXw", T2="2sXw",
                   S1="b1Xw", S2="b2Xw", La="asdw", Lb="bsdw"))
    for left, right, face in [
        ("A", "T1", "1sw"), ("B", "T2", "2sw"),
        ("T1", "T2", "sXw"), ("T1", "S1", "1Xw"),
        ("T2", "S2", "2Xw"), ("S1", "S2", "bXw"),
        ("B", "S2", "b2w"), ("A", "La", "asw"),
        ("B", "Lb", "bsw"), ("La", "Lb", "sdw"),
    ]:
        p.join(left, right, face)
    p.join("T1", "T2", "1sX", "2sX")
    return p


def output_block():
    q = Block(dict(A="aw12", W="Xw12", R="sX12", S1="b1Xw", S2="b2Xw",
                   P="as12", Fa="a2dw", Fb="b2dw", Ca="a2sd", Cb="b2sd"))
    for left, right, face in [
        ("A", "W", "w12"), ("W", "R", "X12"),
        ("W", "S1", "1Xw"), ("W", "S2", "2Xw"),
        ("S1", "S2", "bXw"), ("P", "A", "a12"),
        ("P", "R", "s12"), ("A", "Fa", "a2w"),
        ("S2", "Fb", "b2w"), ("Fa", "Fb", "2dw"),
        ("Fa", "Ca", "a2d"), ("Fb", "Cb", "b2d"),
        ("Ca", "Cb", "2sd"), ("P", "Ca", "a2s"),
    ]:
        q.join(left, right, face)
    q.join("R", "R", "sX1", "sX2")
    return q


def run():
    before, after = input_block(), output_block()
    for block, count in [(before, 8), (after, 10)]:
        assert block.tri.size() == count
        assert block.tri.isValid() and block.tri.isOrientable() and block.tri.isBall()
        assert block.tri.countVertices() == 7
        assert block.tri.countBoundaryTriangles() == 10
    assert before.boundary_signature() == after.boundary_signature()
    rank_before = before.tets["T1"].edge(regina.Edge3.edgeNumber[1][2])
    rank_after = after.tets["R"].edge(0)
    assert rank_before.degree() == 2 and not rank_before.isBoundary()
    assert rank_after.degree() == 1 and not rank_after.isBoundary()
    # This is the outstanding interface, not a standard bare terminal pair.
    ca = after.tets["Ca"]
    assert ca.adjacentTetrahedron(3) == after.tets["P"]
    print(json.dumps({
        "input": {"tetrahedra": 8, "ball": True, "iso_sig": before.tri.isoSig()},
        "output": {"tetrahedra": 10, "ball": True, "iso_sig": after.tri.isoSig()},
        "marked_boundary_and_edge_directions_match": True,
        "rank_edge_degrees": [2, 1],
        "limitation": "Extra P=asV1V2 separates the a-cap from the upstream donor",
    }, indent=2))


if __name__ == "__main__":
    run()
