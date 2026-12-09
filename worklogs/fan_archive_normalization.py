"""Open fan edges and planar vertex links using linearly many material faces."""

from collections import defaultdict
from dataclasses import dataclass

import regina

from slit_boundary_tools import extract


@dataclass
class Normalization:
    archive: set
    cut: set
    red_red_blue: int
    red_blue_blue: int
    rows: int
    boundary_curves: int
    components: list


def cut_spokes(block, vertex, red_vertices, at_red):
    link = vertex.buildLink()
    inclusion = vertex.buildLinkInclusion()
    holes = link.countBoundaryComponents()
    if (not link.isValid() or not link.isOrientable() or not link.isConnected()
            or holes == 0 or link.eulerChar() != 2 - holes):
        raise ValueError('Expected a connected planar vertex link with boundary')

    red = set()
    for triangle in link.triangles():
        loc = triangle.index()
        tet = block.tetrahedron(inclusion.tetImage(loc))
        frame = inclusion.facePerm(loc)
        red.update(triangle.vertex(i).index() for i in range(3)
                   if tet.vertex(frame[i]).index() in red_vertices)
    boundary_label = {}
    for component in link.boundaryComponents():
        for corner in component.vertices():
            boundary_label[corner.index()] = ('boundary', component.index())

    leads = defaultdict(dict)
    for edge in link.edges():
        ends = {edge.vertex(i).index() for i in (0, 1)}
        if len(ends & red) != 1:
            continue
        p, = ends & red
        x, = ends - red
        emb = edge.embedding(0)
        loc = emb.simplex().index()
        tet = block.tetrahedron(inclusion.tetImage(loc))
        material = tet.triangle(inclusion.facePerm(loc)[emb.face()]).index()
        if at_red:
            leads[x].setdefault(('centre', p), material)
        else:
            if x not in boundary_label:
                raise ValueError('A blue edge direction is interior to a blue link')
            leads[p].setdefault(boundary_label[x], material)

    parents = {('centre', p): ('centre', p) for p in red} if at_red else {}
    parents.update({terminal: terminal for terminal in boundary_label.values()})

    def root(node):
        while parents[node] != node:
            parents[node] = parents[parents[node]]
            node = parents[node]
        return node

    chosen = set()
    for x, routes in leads.items():
        if at_red and x in boundary_label:
            routes[boundary_label[x]] = None
        reps = {}
        for terminal, face in routes.items():
            reps.setdefault(root(terminal), face)
        if len(reps) < 2:
            continue
        anchor = next(iter(reps))
        for part, face in reps.items():
            parents[part] = anchor
            if face is not None and not block.triangle(face).isBoundary():
                chosen.add(face)
    if len({root(node) for node in parents}) != 1:
        raise ValueError('Spokes do not connect the red centres and boundary')
    return chosen, holes, red


def normalize_fan_archive(tri, archive, pole):
    """Use the true working vertex index as pole and retain original face addresses."""
    archive = set(archive)
    block, cells = extract(tri, archive, set())
    original = {cell.index(): i for i, cell in cells.items()}
    red_vertices = set()
    red_edges = set()
    for i, tet in cells.items():
        red = [j for j in range(4) if tri.tetrahedron(i).vertex(j).index() == pole]
        blue = [j for j in range(4) if j not in red]
        if len(red) != 2:
            raise ValueError('Expected two red and two blue corners in each fan cell')
        red_vertices.update(tet.vertex(j).index() for j in red)
        red_edge = tet.edge(regina.Edge3.edgeNumber[red[0]][red[1]])
        blue_edge = tet.edge(regina.Edge3.edgeNumber[blue[0]][blue[1]])
        if red_edge.isBoundary() or not blue_edge.isBoundary():
            raise ValueError('Expected closed fan rows and boundary blue edges')
        red_edges.add(red_edge.index())

    red_cuts, blue_cuts = set(), set()
    red_holes = blue_holes = centres = blue_vertices = 0
    for v in block.vertices():
        at_red = v.index() in red_vertices
        more, holes, marked = cut_spokes(block, v, red_vertices, at_red)
        if at_red:
            red_cuts.update(more)
            red_holes += holes
            centres += len(marked)
        else:
            blue_cuts.update(more)
            blue_holes += holes
            blue_vertices += 1
    assert centres == 2 * len(red_edges)
    assert len(red_cuts) <= 2 * (centres + red_holes - len(red_vertices))
    assert len(blue_cuts) <= 2 * (blue_holes - blue_vertices)

    def support(source, target, opposite_is_red):
        # The chosen mate in one incident tetrahedron connects a new slit to
        # the opposite-colour network. A boundary face already does the job.
        for face_id in sorted(source):
            options = []
            for emb in block.triangle(face_id).embeddings():
                tet = emb.simplex()
                for opp in range(4):
                    if (tet.vertex(opp).index() in red_vertices) == opposite_is_red:
                        other = tet.triangle(opp)
                        options.append((not other.isBoundary(), other.index() not in target,
                                        other.index()))
            interior, _, best = min(options)
            if interior:
                target.add(best)

    initial_blue = set(blue_cuts)
    support(red_cuts, blue_cuts, True)
    support(initial_blue, red_cuts, False)
    cut = set()
    for f in red_cuts | blue_cuts:
        for emb in block.triangle(f).embeddings():
            cut.add((original[emb.simplex().index()], emb.face()))
    after, mapped = extract(tri, archive, cut)
    assert after.isValid() and after.isOrientable()
    assert all(v.buildLink().isBall() for v in after.vertices())
    for i, tet in mapped.items():
        red = [j for j in range(4) if tri.tetrahedron(i).vertex(j).index() == pole]
        blue = [j for j in range(4) if j not in red]
        assert tet.edge(regina.Edge3.edgeNumber[red[0]][red[1]]).isBoundary()
        assert tet.edge(regina.Edge3.edgeNumber[blue[0]][blue[1]]).isBoundary()
    pieces = [(piece.size(), piece.isBall(), str(piece.homology()))
              for piece in after.triangulateComponents()]
    return Normalization(archive, cut, len(red_cuts), len(blue_cuts), len(red_edges),
                         red_holes + blue_holes, pieces)


if __name__ == '__main__':
    from random import Random
    from fan_archive_compression import fan_cells
    from iterated_owner_resets import Carrier, advance, vertex

    first = [(0, 13), (2, 16), (5, 18), (1, 14), (3, 15),
             (6, 17), (4, 12), (7, 19), (8, 10), (9, 11)]
    order = list(range(32))
    Random(1729).shuffle(order)
    shuffled = list(zip(order[::2], order[1::2]))
    for count, schedule in ((20, first), (32, shuffled[:12]), (32, shuffled)):
        carrier = Carrier.initial(count)
        for left, right in schedule:
            carrier, _ = advance(carrier, left, right)
        result = normalize_fan_archive(carrier.tri, fan_cells(carrier.tri), vertex(carrier.v))
        residual = [group for _, ball, group in result.components if not ball]
        print(f'{count} owners, {len(schedule)} writes, '
              f'{result.red_red_blue}+{result.red_blue_blue} cut faces, '
              f'residual nonballs with H1 {residual}')
