"""Verify the cut surfaces, guard-column classes and signed clock corrections."""

from collections import defaultdict
from itertools import pairwise

from sympy import Matrix
from verify_ear_carrier import face_edges
from verify_four_transposition_outline_fillings import exterior
from verify_linking_of_crossed_ear_hubs import reduce_boundary
from verify_mirrored_ear_unlink import (
    R,
    confirm_disk,
    cycle,
    ear_disk,
    face_index,
    fixture,
    incident_faces,
    material,
    q,
    true_edges,
)
from verify_repeated_radial_splices import link_data


def edges_of(tri, faces):
    return {e for i in faces for e in face_edges(tri.triangle(i))}


def vertices_of(tri, faces):
    return {v for i in faces for v in material(tri.triangle(i))}


def outer_disk(tri, names, jobs, j):
    def add(*tags, count=1):
        matches = incident_faces(tri, names, tags)
        assert len(matches) == count, (tags, matches)
        faces.update(matches)

    rim = [f"z{i}C" for i in (j - 2, j - 1, j + 2, j + 1)]
    faces = set()
    for a, b in cycle(rim):
        add("m", a, b)
    for r in (j - 1, j):
        h, p = f"h{r}", q(jobs[r][0] + 1)
        add("m", f"z{r}C", h, count=2)
        add("m", h, p, count=2)
        add("m", f"z{r + 1}C", p, count=2)
        for detour in (f"d0_{r}", f"d1_{r}"):
            add(h, p, detour)
            add(f"rear_{r}", h, detour)
            add(f"rear_{r}", p, detour)
    assert len(faces) == 28
    z, w = names[f"z{j}C"], names[f"w{j}"]
    old = {i for i in faces if z in material(tri.triangle(i))}
    new = set()
    for i in old:
        (tet,) = (
            em.simplex()
            for em in tri.triangle(i).embeddings()
            if em.simplex().vertex(em.face()).index() == w
        )
        (corner,) = (k for k in range(4) if tet.vertex(k).index() == z)
        new.add(tet.triangle(corner).index())
    assert len(old) == len(new) == 4 and faces.isdisjoint(new)
    faces = (faces - old) | new
    red = {v for tag, v in names.items() if tag.startswith("z") and tag.endswith("C")}
    assert vertices_of(tri, faces) & red == {names[tag] for tag in rim}
    return faces, rim


def check_normalisation(tri, faces, pole, rim):
    surface = R.Triangulation2()
    incidence = defaultdict(list)
    vertices = []
    for i in sorted(faces):
        face = tri.triangle(i)
        index = surface.newTriangle().index()
        verts = [face.vertex(k).index() for k in range(3)]
        assert len(set(verts)) == 3
        vertices.append(verts)
        for k in range(3):
            incidence[face.edge(k).index()].append((index, k))
    boundary = set()
    for e, ends in incidence.items():
        if len(ends) == 1:
            boundary.add(e)
            continue
        (i, a), (j, b) = ends
        mapping = [b if k == a else vertices[j].index(vertices[i][k]) for k in range(3)]
        surface.triangle(i).join(a, surface.triangle(j), R.Perm3(*mapping))
    assert surface.isValid() and surface.isConnected() and surface.isOrientable()
    assert surface.eulerChar() == 1 and surface.countBoundaryComponents() == 1
    assert boundary == {true_edges(tri, a, b)[0].index() for a, b in cycle(rim)}
    preimages = defaultdict(set)
    pole_darts = defaultdict(set)
    for i, fi in enumerate(sorted(faces)):
        face = tri.triangle(fi)
        for k, v in enumerate(vertices[i]):
            vertex = surface.triangle(i).vertex(k)
            preimages[v].add(vertex.index())
            if v == pole:
                assert not vertex.isBoundary()
                pole_darts[vertex.index()].update(
                    face.edge(l).index() for l in range(3) if l != k
                )
    assert all(len(ids) == (2 if v == pole else 1) for v, ids in preimages.items())
    a, b = pole_darts.values()
    assert len(a) == len(b) == 8 and a.isdisjoint(b)
    return a | b


def numerical_disk(tri, names, jobs, row, one):
    root = jobs[row][1]
    far, near = (root, root + 2) if row % 2 == 0 else (root + 2, root)
    a, b, tip = [names[q(i)] for i in (far, near, root + 1)]
    zs = [names[f"z{i}C"] for i in range(row - 1, row + 3)]
    faces = [one(x, y, b) for x, y in pairwise(zs)]
    faces.extend(
        (
            one(zs[0], zs[-1], a),
            one(zs[0], a, b),
            one(zs[-1], a, tip),
            one(zs[-1], tip, b),
        )
    )
    faces.extend(ear_disk(one, names, row, root))
    assert len(faces) == 16
    confirm_disk(tri, faces, set(zs))
    return {face.index() for face in faces}


def sides(tri, vertex, faces):
    """Components cut out in one vertex link, indexed by actual ambient rays."""
    link, inc, _ = link_data(tri, vertex)
    rays = {}
    neighbours = defaultdict(set)
    for f in link.triangles():
        i = f.index()
        tet, perm = tri.tetrahedron(inc.simpImage(i)), inc.facetPerm(i)
        for k in range(3):
            rays[f.vertex(k).index()] = tet.edge(perm[3], perm[k]).index()
    for edge in link.edges():
        em = edge.embedding(0)
        i = em.simplex().index()
        tet, perm = tri.tetrahedron(inc.simpImage(i)), inc.facetPerm(i)
        if tet.triangle(perm[em.edge()]).index() in faces:
            continue
        a, b = [flag.simplex().index() for flag in edge.embeddings()]
        neighbours[a].add(b)
        neighbours[b].add(a)
    labels = {}
    for i in range(link.size()):
        if i in labels:
            continue
        labels[i] = i
        todo = [i]
        while todo:
            for v in neighbours[todo.pop()] - labels.keys():
                labels[v] = i
                todo.append(v)
    return {
        rays[v.index()]: {labels[em.simplex().index()] for em in v.embeddings()}
        for v in link.vertices()
    }


def check_disks(tri, names, jobs, lows):
    disks = {}
    darts = set()
    one = face_index(tri)
    for j in lows:
        faces, rim = outer_disk(tri, names, jobs, j)
        new = check_normalisation(tri, faces, names["m"], [names[k] for k in rim])
        assert darts.isdisjoint(new)
        darts.update(new)
        for i, prev in disks.items():
            common = vertices_of(tri, prev) & vertices_of(tri, faces)
            expected = {names["m"]}
            if j == i + 4:
                expected.add(names[f"z{i + 2}C"])
            assert common == expected
            assert edges_of(tri, prev).isdisjoint(edges_of(tri, faces))
        disks[j] = faces
        _, c = jobs[j]
        _, d = jobs[j - 1]
        p, h, z, a = names[q(d + 1)], names[f"h{j}"], names[f"z{j}C"], names[f"z{j}A"]
        for v, target in ((h, names[q(c + 2)]), (p, names[q(d + 2)])):
            side = sides(tri, v, faces)

            ray_sides = {}
            for other in (z, a, target):
                (edge,) = true_edges(tri, v, other)
                ray_sides[other] = side[edge.index()]
            assert len(ray_sides[z]) == 1
            assert ray_sides[z] == ray_sides[target]
            assert ray_sides[a].isdisjoint(ray_sides[z])
        first, second = (numerical_disk(tri, names, jobs, r, one) for r in (j - 1, j))
        spine = [names[f"z{i}C"] for i in (j - 1, j, j + 1)]
        assert vertices_of(tri, first) & vertices_of(tri, second) == set(spine)
        assert edges_of(tri, first) & edges_of(tri, second) == {
            true_edges(tri, a, b)[0].index() for a, b in pairwise(spine)
        }
        assert first.isdisjoint(second)
    return disks


def cochain(tri, forbidden):
    """A binary edge cocycle dual to a four-edge red cycle."""
    parent = {}

    def root(i):
        while i in parent:
            i = parent[i]
        return i

    columns = {}
    for e in tri.edges():
        x, y = [e.vertex(i).index() for i in (0, 1)]
        if {x, y} & forbidden:
            continue
        a, b = root(x), root(y)
        if a != b:
            parent[a] = b
        else:
            columns[e.index()] = len(columns)
    pivots = {}
    for f in tri.triangles():
        if set(material(f)) & forbidden:
            continue
        row = 0
        for i in range(3):
            edge = f.edge(i).index()
            if edge in columns:
                row ^= 1 << columns[edge]
        row = reduce_boundary(row, pivots)
        if row:
            pivots[row.bit_length() - 1] = row
    (free,) = set(range(len(columns))) - pivots.keys()
    bits = 1 << free
    for k in sorted(pivots):
        if (pivots[k] & bits).bit_count() % 2:
            bits |= 1 << k
    return {e for e, k in columns.items() if bits & (1 << k)}


def cut_mixed_chart(tri, red, all_cut):
    """Cut the mixed-edge midpoints into sectors along the given true faces."""
    mixed = {}
    red_end, blue_end = {}, {}
    for e in tri.edges():
        vv = {e.vertex(k).index() for k in (0, 1)}
        if vv & red.keys() and vv - red.keys():
            red_end[e.index()] = red[next(iter(vv & red.keys()))]
            blue_end[e.index()] = next(iter(vv - red.keys()))
    for f in tri.triangles():
        ends = [f.edge(k).index() for k in range(3) if f.edge(k).index() in red_end]
        if ends:
            assert len(ends) == 2
            mixed[f.index()] = (*ends, *(em.simplex().index() for em in f.embeddings()))

    parent = {}

    def root(v):
        while v in parent:
            v = parent[v]
        return v

    for fi, (a, b, s, t) in mixed.items():
        if fi not in all_cut:
            for v in (a, b):
                u, w = root((s, v)), root((t, v))
                if u != w:
                    parent[w] = u

    return mixed, red_end, blue_end, root


def boundary_test(tri, names, jobs, lows, disks, clock, clock_rank, both_ends):
    """Compute the red data and blue clock images of the selected interface graph."""
    red = {names[f"z{i}C"]: i for i in range(1, len(jobs))}
    numeric = {v for k, v in names.items() if k.startswith("q")}
    cut = {j: f for j, f in disks.items() if j != clock}
    all_cut = set().union(*cut.values())
    mixed, red_end, blue_end, root = cut_mixed_chart(tri, red, all_cut)

    blue_cochains = [
        cochain(tri, {names[f"z{i}C"] for i in range(j - 1 + shift, j + 3 + shift)})
        for j in lows
        for shift in (0, -1)
    ]

    def vector(fi, a, b):
        i, k = sorted((red_end[a], red_end[b]))
        value = 0
        if k == i + 3:
            j = (i - 2) // 4
            if lows[j] != clock:
                value = 1 << j
        if blue_end[a] != blue_end[b]:
            (edge,) = set(face_edges(tri.triangle(fi))) - red_end.keys()
            for j, co in enumerate(blue_cochains):
                if edge in co:
                    value ^= 1 << (len(lows) + j)
        return value

    graph = defaultdict(list)

    def join(g, a, b, z):
        g[a].append((b, z))
        g[b].append((a, z))

    guard = names[q(jobs[clock][1] + 2)]
    bars = {len(jobs) - 1}
    if both_ends:
        bars.add(1)
    for fi, (a, b, s, t) in mixed.items():
        i, k = red_end[a], red_end[b]
        x, y = blue_end[a], blue_end[b]
        private = x not in numeric and y not in numeric
        bar = (
            i == k
            and i in bars
            and (x in numeric and y in numeric or names[f"h{i}"] in (x, y))
        )
        column = x == y == guard and (both_ends or min(i, k) >= clock)
        port = i == k == clock and {x, y} == {guard, names[f"h{clock}"]}
        if private or bar or column or port:
            for tet in (s, t):
                join(graph, root((tet, a)), root((tet, b)), vector(fi, a, b))

    def component(g, start):
        potential = {start: 0}
        todo = [start]
        pivots = {}
        while todo:
            a = todo.pop()
            for b, difference in g[a]:
                new = potential[a] ^ difference
                if b not in potential:
                    potential[b] = new
                    todo.append(b)
                else:
                    row = reduce_boundary(new ^ potential[b], pivots)
                    if row:
                        pivots[row.bit_length() - 1] = row
        return potential, set(pivots.values())

    for j, faces in cut.items():
        sides_graph = defaultdict(list)
        for fi in faces & mixed.keys():
            a, b, s, t = mixed[fi]
            for tet in (s, t):
                join(sides_graph, root((tet, a)), root((tet, b)), vector(fi, a, b))
        todo = set(sides_graph)
        caps = 0
        while todo:
            part, cycles = component(sides_graph, next(iter(todo)))
            assert not cycles
            for vertex, value in part.items():
                join(graph, ("scar", j, caps), vertex, value)
            todo -= part.keys()
            caps += 1
        assert caps == 2

    # At the last bar the middle is outside the cut disks. Its mixed vertex
    # belongs to the connected private graph carrying the chronological returns.
    last = len(jobs) - 1
    (edge,) = true_edges(tri, names[f"z{last}C"], names[f"h{last}"])
    seed = root((edge.embedding(0).simplex().index(), edge.index()))
    _, pivots = component(graph, seed)
    suffix = sum(1 << i for i, j in enumerate(lows) if j > clock)
    clock_bit = 1 << (len(lows) + 2 * clock_rank)
    expected = {clock_bit ^ suffix}
    if both_ends:
        expected.add(sum(1 << i for i, j in enumerate(lows) if j != clock))

    def span(generators):
        values = {0}
        for gen in generators:
            values |= {v ^ gen for v in values}
        return values

    assert span(pivots) == span(expected), (pivots, expected)
    return sorted(expected)


def path(tri, vertices):
    edges = []
    for a, b in cycle(vertices):
        (e,) = true_edges(tri, a, b)
        edges.append(e.index())
    return vertices, edges


def short_bypass(tri, names, row):
    tags = [f"z{i}C" for i in (row - 1, row + 2)]
    (fi,) = incident_faces(tri, names, ("m", *tags))
    guards, spokes = [], []
    for em in tri.triangle(fi).embeddings():
        tet, g = em.simplex(), em.face()
        (m,) = (i for i in range(4) if tet.vertex(i).index() == names["m"])
        guards.append(tet.vertex(g).index())
        spokes.append(tet.edge(m, g).index())
    v = names["v"]
    a, b = guards
    positions = {
        y: max(int(k[1:]) for k, z in names.items() if k.startswith("q") and z == y)
        for y in guards
    }
    v_spokes = []
    for x, y in ((a, b), (b, a)):
        candidates = true_edges(tri, v, x)
        if len(candidates) > 1:
            i = positions[x]
            step = 1 if positions[y] > i else -1
            (face,) = incident_faces(tri, names, ("v", q(i), q(i + step)))
            candidates = [
                e for e in candidates if e.index() in face_edges(tri.triangle(face))
            ]
        (e,) = candidates
        v_spokes.append(e.index())
    return [names["m"], a, v, b], [spokes[0], *v_spokes, spokes[1]]


def linking(tri, first, second):
    group, peripheral = exterior(
        tri, [first[0], second[0]], edge_indices=[first[1], second[1]]
    )

    def counts(word):
        out = [0] * group.countGenerators()
        for term in word.terms():
            out[term.generator] += term.exponent
        return Matrix(out)

    basis = Matrix.hstack(counts(peripheral[0]), counts(peripheral[2]))
    for i in range(group.countRelations()):
        larger = basis.row_join(counts(group.relation(i)))
        if larger.rank() > basis.cols:
            basis = larger
    return (basis.inv() * counts(peripheral[3]))[0]


def check(permutation):
    tri, names, jobs, lows = fixture(permutation, full_target_runs=True)
    assert tri.isValid() and tri.isClosed()
    disks = check_disks(tri, names, jobs, lows)
    rank = permutation.index(1)
    clock = lows[rank]
    (suffix,) = boundary_test(tri, names, jobs, lows, disks, clock, rank, False)
    both = boundary_test(tri, names, jobs, lows, disks, clock, rank, True)
    print(
        f"{permutation} with clock at row {clock}, suffix vector {suffix}, both-end span {both}",
        flush=True,
    )
    for row in (clock, clock - 1):
        red = path(tri, [names[f"z{i}C"] for i in range(row - 1, row + 3)])
        t, c = names["t"], names[f"rear_{row}"]
        rear = ([t, c], [e.index() for e in true_edges(tri, t, c)])
        assert len(rear[1]) == 2
        meridian = short_bypass(tri, names, row)
        b, m = linking(tri, red, rear), linking(tri, red, meridian)
        assert abs(b) == abs(m) == 1
        for i in lows:
            if i == clock:
                continue
            x, y = jobs[i][1], jobs[i - 1][1]
            data = path(
                tri,
                [
                    names[f"h{i}"],
                    names[f"z{i}A"],
                    names[q(y + 1)],
                    names[q(y + 2)],
                    names["k"],
                    names[q(x + 2)],
                ],
            )
            u, v = linking(tri, data, rear), linking(tri, data, meridian)
            assert abs(u) == int(i < clock) and abs(v) == int(i > clock)
            # The calibration against the same red lobe removes the incidental
            # orientation of the first meridian and the order of the two bigon edges.
            balance = u - b * v / m
            assert balance == 1
            print(
                f"  clock {row}, data {i}, red charges {b},{m}, data charges {u},{v}, balance {balance}",
                flush=True,
            )
    return tri.size()


if __name__ == "__main__":
    for order in ((1, 3, 2), (2, 1, 3), (2, 3, 1)):
        print(f"{check(order)} tetrahedra", flush=True)
