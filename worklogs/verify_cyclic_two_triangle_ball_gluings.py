"""Check cyclic gluings of both kinds of two-triangle ball, including aligned seams."""

from itertools import combinations, permutations, product

from regina import engine as R


def atom(folded):
    seed = (R.Triangulation3.fromIsoSig("dLQabccbcjb") if folded
            else R.Example3.simplicialSphere())
    face = next(face for face in seed.triangles()
                if (face.triangleType() == R.TriangleType.DunceHat if folded
                    else len({face.vertex(i).index() for i in range(3)}) == 3))
    ends = [(emb.simplex().index(), emb.face()) for emb in face.embeddings()]
    seed.tetrahedron(ends[0][0]).unjoin(ends[0][1])
    assert seed.isBall() and seed.countBoundaryTriangles() == 2
    charts = []
    for i, f in ends:
        tet = seed.tetrahedron(i)
        chart = tuple(v for v in range(4) if v != f)
        vertices = tuple(tet.vertex(v).index() for v in chart)
        charts.append((i, f, chart, vertices))
    return seed, charts


def predicted_aligned(types, charts, options):
    count = 0
    for i, folded in enumerate(types):
        if not folded:
            continue
        outgoing = charts[i][1][3]
        slot = next(a for a, v in enumerate(outgoing) if outgoing.count(v) == 1)
        step = i
        while True:
            following = (step + 1) % len(types)
            slot = options[step][slot]
            incoming = charts[following][0][3]
            if types[following]:
                count += incoming.count(incoming[slot]) == 1
                break
            slot = charts[following][1][3].index(incoming[slot])
            step = following
    return count


def check_cuts(tri, ports):
    checked = 0
    for count in range(1, len(ports) + 1):
        for chosen in combinations(ports, count):
            opened = R.Triangulation3(tri)
            for tet, facet in chosen:
                opened.tetrahedron(tet).unjoin(facet)
            pieces = opened.triangulateComponents()
            assert len(pieces) == count
            assert all(ball.countBoundaryTriangles() == 2 and ball.isBall() for ball in pieces)
            checked += 1
    return checked


def main():
    atoms = {folded: atom(folded) for folded in (False, True)}
    trials = cut_sets = aligned_trials = 0
    for k in (1, 2, 3):
        for types in product((False, True), repeat=k):
            if not any(types):
                continue
            template = R.Triangulation3()
            charts = []
            internal_vertices = 0
            for kind in types:
                ball, ends = atoms[kind]
                offset = template.size()
                charts.append([(tet + offset, f, chart, verts) for tet, f, chart, verts in ends])
                internal_vertices += ball.countVertices() - 3
                template.insertTriangulation(ball)
            for maps in product(permutations(range(3)), repeat=k):
                tri = R.Triangulation3(template)
                for i, order in enumerate(maps):
                    tet, f, left, _ = charts[i][1]
                    other, g, right, _ = charts[(i + 1) % k][0]
                    image = [None] * 4
                    image[f] = g
                    for j, v in enumerate(left):
                        image[v] = right[order[j]]
                    tri.tetrahedron(tet).join(f, tri.tetrahedron(other), R.Perm4(*image))
                if not tri.isOrientable():
                    continue
                aligned = predicted_aligned(types, charts, maps)
                assert tri.isValid() and tri.isClosed() and tri.isSphere()
                assert tri.countVertices() == internal_vertices + 1 + aligned
                ports_by_edge = {}
                for i in range(k):
                    tet, f, _, _ = charts[i][1]
                    face = tri.tetrahedron(tet).triangle(f)
                    edges = {face.edge(j).index() for j in range(3)}
                    if len(edges) == 1:
                        ports_by_edge.setdefault(edges.pop(), []).append((tet, f))
                cut_sets += sum(check_cuts(tri, ports) for ports in ports_by_edge.values())
                trials += 1
                aligned_trials += aligned > 0
    print(f"{trials} oriented cyclic gluings, including {aligned_trials} with aligned apexes; "
          f"{cut_sets} chosen seam subsets split into the predicted two-triangle balls.")


if __name__ == "__main__":
    main()
