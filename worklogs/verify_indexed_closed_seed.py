"""Check the two fixed relative balls used to insert an indexed closed seed."""

from collections import defaultdict
from itertools import combinations
from pathlib import Path
import runpy

import regina


def indexed_seed(extra_owner):
    source = Path(__file__).with_name('selected-seed-terminal-transfer-check.py')
    block = runpy.run_path(str(source))['output_core']()
    block.join('S1', 'S2', 'b1X', 'b2X')
    if extra_owner:
        block.add({'G': 'Zg12', 'K': 'ag12'})
        block.join('G', 'R', 'Z12')
        block.join('G', 'G', 'Zg1', 'Zg2')
        block.join('K', 'G', 'g12')
    else:
        block.add({'K': 'aZ12'})
        block.join('K', 'R', 'Z12')
    block.join('K', 'A', 'a12')
    return block


def verify(extra_owner):
    block = indexed_seed(extra_owner)

    assert block.tri.isValid() and block.tri.isOrientable() and block.tri.isBall()
    assert block.tri.size() == 6 + extra_owner
    assert block.tri.countBoundaryTriangles() == 6
    vertices = defaultdict(set)
    edges = defaultdict(set)
    faces = set()
    for name, tet in block.tets.items():
        names = block.labels[name]
        for omitted in range(4):
            if tet.adjacentTetrahedron(omitted) is not None:
                continue
            corners = [i for i in range(4) if i != omitted]
            labels = {i: ('g' if names[i] == 'Z' else names[i]) for i in corners}
            faces.add(frozenset(labels.values()))
            for i in corners:
                key = 'V' if labels[i] in '12' else labels[i]
                vertices[key].add(tet.vertex(i).index())
            for i, j in combinations(corners, 2):
                key = frozenset([labels[i], labels[j]])
                index = regina.Edge3.edgeNumber[i][j]
                edges[key].add(tet.edge(index).index())
    assert faces == {frozenset(group + pole) for group in ('ag', 'aw', 'bw') for pole in '12'}
    assert len(vertices) == 5 and all(len(value) == 1 for value in vertices.values())
    assert len(set.union(*vertices.values())) == 5
    assert all(len(value) == 1 for value in edges.values())
    for vertex in 'awbg':
        rail1 = edges[frozenset(vertex + '1')]
        rail2 = edges[frozenset(vertex + '2')]
        assert (rail1 != rail2) == (vertex in 'aw')
    assert len(set.union(*edges.values())) == 9
    for tet_name, pair in [('R', 'ZX')] + ([('G', 'Zg')] if extra_owner else []):
        names = block.labels[tet_name]
        edge_no = regina.Edge3.edgeNumber[names.index(pair[0])][names.index(pair[1])]
        edge = block.tets[tet_name].edge(edge_no)
        assert edge.degree() == 1 and not edge.isBoundary()
    print(block.tri.size(), block.tri.isoSig())


if __name__ == '__main__':
    verify(extra_owner=False)
    verify(extra_owner=True)
