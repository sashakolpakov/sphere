"""Open nonsingular parameter charts using only VBB faces of monochromatic filling rows."""
from collections import defaultdict, deque
import regina as R

from fan_archive_compression import fan_cells, short_disk_certificate
from slit_boundary_tools import extract


def path_between_boundary_circles(block, tip):
    """Return a shortest interior path in the allowed link graph between boundary circles."""
    graph = defaultdict(list)
    boundary = defaultdict(set)
    edges = R.Edge3.edgeNumber
    for triangle in block.triangles():
        emb = triangle.embedding(0)
        tet = emb.simplex()
        face = emb.face()
        if face >= 2:  # Faces opposite blue corners are RRB and are kept.
            continue
        corners = [k for k in range(4) if k != face]
        tips = [k for k in corners if tet.vertex(k) == tip]
        if not tips:
            continue
        # Each rim edge joins two different true blue vertices in the routed cycle.
        assert len(tips) == 1
        i = tips[0]
        u, v = [tet.edge(edges[i][k]).index() for k in corners if k != i]
        if triangle.isBoundary():
            boundary[u].add(v)
            boundary[v].add(u)
        else:
            graph[u].append((v, triangle.index()))
            graph[v].append((u, triangle.index()))

    # Boundary vertices of this link correspond one-to-one to incident boundary
    # edges. No monochromatic loop is encountered on its boundary: for a blue
    # tip these can include BB edges, always joining distinct true rim labels.
    circle = {}
    for start in sorted(boundary):
        if start in circle:
            continue
        stack = [start]
        while stack:
            v = stack.pop()
            if v not in circle:
                circle[v] = start
                stack.extend(boundary[v])
    assert len(set(circle.values())) == tip.buildLink().countBoundaryComponents() >= 2
    candidates = []
    for base in sorted(set(circle.values())):
        parents = {u: None for u in circle if circle[u] == base}
        queue = deque(parents)
        while queue:
            u = queue.popleft()
            if u in circle and circle[u] != base:
                path = []
                while parents[u] is not None:
                    u, face = parents[u]
                    path.append(face)
                candidates.append(tuple(reversed(path)))
                break
            for v, face in graph[u]:
                if v not in parents:
                    parents[v] = (u, face)
                    queue.append(v)
    return min(candidates, key=lambda p: (len(p), p))


def bad_links(block):
    holes = [0, 0]  # blue and red link deficits
    bad = []
    assert all(e.isValid() for e in block.edges())
    for vertex in block.vertices():
        if vertex.isValid():
            continue
        link = vertex.buildLink()
        circles = link.countBoundaryComponents()
        assert link.isValid() and link.isConnected() and link.isOrientable()
        assert link.eulerChar() == 2 - circles and circles >= 2
        red = vertex.embedding(0).vertex() < 2
        assert all((emb.vertex() < 2) == red for emb in vertex.embeddings())
        holes[int(red)] += circles - 1
        bad.append((int(red), vertex))
    return tuple(holes), bad


def link_cuts(tri, archive=None):
    """Return original face-pair addresses, ordered arc lengths and initial boundary size."""
    archive = fan_cells(tri) if archive is None else set(archive)
    cut = set()
    steps = []
    previous = None
    while True:
        block, table = extract(tri, archive, cut)
        if previous is None:
            initial_boundary = block.countBoundaryTriangles()
        deficit, bad = bad_links(block)
        if previous is not None:
            assert deficit < previous, (deficit, previous)
        previous = deficit
        if not bad:
            assert block.isValid()
            return cut, steps, initial_boundary
        colour = min(kind for kind, _ in bad)
        candidates = [path_between_boundary_circles(block, v) for kind, v in bad if kind == colour]
        path = min(candidates, key=lambda p: (len(p), p))
        if colour == 0:
            assert len(path) <= 2
        back = {t.index(): k for k, t in table.items()}
        for face in path:
            e = block.triangle(face).embedding(0)
            i, j = back[e.simplex().index()], e.face()
            t = tri.tetrahedron(i)
            cut.update(((i, j), (t.adjacentTetrahedron(j).index(), t.adjacentGluing(j)[j])))
        steps.append(('red' if colour else 'blue', len(path), deficit))


def normalize_then_compress(tri):
    archive = fan_cells(tri)
    opened, steps, initial = link_cuts(tri, archive)
    cert = short_disk_certificate(tri, archive, initial_cut=opened)
    assert cert.original_boundary == initial
    return cert, steps
