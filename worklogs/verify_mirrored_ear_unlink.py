"""Check the actual spanning disks and both linking projections of the mirrored ear knots."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from functools import partial
from itertools import pairwise

from verify_crossed_ear_portal import (
    cap_word,
    carry,
    check_numerical_rail,
    incident_faces,
    prepare_ear,
    switch_ears,
)
from verify_crossing_ear_matchings import chart
from verify_ear_carrier import boundary
from verify_linking_of_crossed_ear_hubs import reduce_boundary
from verify_native_permutation_path_fillings import ends, face_flag
from verify_printed_pair_on_private_radial_pages import local_move, true_edges
from verify_private_axis_radial_print import material
from verify_repeated_radial_splices import (
    R,
    bisect_map,
    blowup,
    cycle,
    images,
    link_data,
)
from verify_single_cone_slit import insert_cone
from verify_terminal_ear_centre_split import q


def front_cap(tri, names, word, spent, *, roots=None):
    choices = []
    for a, b in cycle(word):
        roles = ("m", a, b)
        faces = incident_faces(tri, names, roles)
        if a.startswith("q") and b.startswith("q"):
            x, y = sorted((int(a[1:]), int(b[1:])))
            is_root = x % 3 == 0 if roots is None else x in roots
            virgin = y == x + 2 and is_root and x + 1 not in spent
            opposite = names[q(x + 1)] if virgin else names["v"]
            faces = [
                i
                for i in faces
                if opposite
                in {
                    em.simplex().vertex(em.face()).index()
                    for em in tri.triangle(i).embeddings()
                }
            ]
        choices.append(
            [face_flag(tri, i, tuple(names[k] for k in roles)) for i in faces]
        )

    def extend(flags, seen):
        if len(flags) == len(choices):
            return flags if ends(tri, flags[-1])[1] == ends(tri, flags[0])[0] else None
        for flag in choices[len(flags)]:
            start = ends(tri, flag)[0]
            if start in seen or (flags and start != ends(tri, flags[-1])[1]):
                continue
            result = extend([*flags, flag], seen | {start})
            if result is not None:
                return result
        return None

    flags = extend([], set())
    assert flags is not None
    assert len({tri.tetrahedron(i).triangle(j).index() for i, j, _ in flags}) == len(
        flags
    )
    filled = R.Triangulation3(tri)
    panels = [("m", i, (i + 1) % len(flags)) for i in range(len(flags))]
    start, _ = insert_cone(filled, panels, flags, check_closed=False)
    return (
        filled,
        carry(tri, filled, names),
        filled.tetrahedron(start).vertex(0).index(),
    )


def split_vertex(tri, names, tag, first, second):
    link, inclusion, labels = link_data(tri, names[tag])
    cut = set()
    for edge in link.edges():
        endpoints = {labels[edge.vertex(i).index()] for i in (0, 1)}
        if endpoints & first and endpoints & second:
            emb = edge.embedding(0)
            i = emb.simplex().index()
            perm = inclusion.facetPerm(i)
            cut.add((inclusion.simpImage(i), perm[emb.edge()], perm[3]))
    assert len(cut) == 4
    out = R.Triangulation3(tri)
    seam = blowup(out, names[tag], cut)
    mapping = images(tri, out, {i: [(i, range(4))] for i in range(tri.size())})
    names = {k: next(iter(mapping[v])) for k, v in names.items() if k != tag}
    cell = out.tetrahedron(seam)
    return out, names, cell


def fixture(permutation, *, full_target_runs=False):
    b = len(permutation)
    assert sorted(permutation) == list(range(1, b + 1))
    heights = [b + 1, b + 2]
    for i, h in enumerate(permutation):
        heights.extend([h, b + 3 + i])
    p = len(heights)
    targets = [3 * (3 * p - h) for h in heights]
    jobs = []
    for i, target in enumerate(targets):
        start = 6 * (p - 1 - i)
        jobs.extend(((start, target), (start + 3, 18 * p - 3 - targets[(i + 1) % p])))
    lows = list(range(4, 2 * p - 2, 4))
    assert len(lows) == b
    tri, names, _ = chart(4 * p)
    spent = set()
    for i, (x, y) in enumerate(jobs):
        if i == 0:
            positions = range(x + 2, y + 1)
        else:
            a, b = jobs[i - 1]
            left = range(x, a, -1) if a < x else range(x + 2, a + 2)
            right = range(b + 2, y + 1) if b < y else range(b, y + 1, -1)
            positions = [*left, *right]
        path = [q(z) for z in positions if z % 3 != 1 or z in spent]
        for root in (x, y):
            names = prepare_ear(tri, names, tuple(q(root + j) for j in range(3)))
        tri, names = switch_ears(tri, names, q(x + 1), q(y + 1))
        names[f"h{i}"] = names["middle"]
        tri, names, names[f"z{i}"] = front_cap(tri, names, ("middle", *path), spent)
        start = tri.size()
        tri, names = cap_word(tri, names, "t", ("middle", q(x + 1)))
        for suffix, offset in (("d0", 0), ("d1", 2), ("rear", 4)):
            names[f"{suffix}_{i}"] = tri.tetrahedron(start + offset).vertex(0).index()
        spent.update((x + 1, y + 1))
    pairs = [(x + 1, y + 1) for x, y in jobs]
    check_numerical_rail(tri, names, 12 * p, pairs, pairs[-1])
    for i in range(1, len(jobs)):
        tag = f"z{i}"
        out, names, cell = split_vertex(
            tri,
            names,
            tag,
            {names["m"]},
            {names[f"h{i}"], names[q(jobs[i - 1][0] + 1)]},
        )
        for j in (0, 1):
            names["test"] = cell.vertex(j).index()
            side = (
                "C" if incident_faces(out, names, ("m", "test", q(9 * p - 1))) else "A"
            )
            names[tag + side] = names["test"]
        del names["test"]
        assert names[tag + "A"] != names[tag + "C"]
        tri, mapping, middle = bisect_map(out, cell.edge(0, 1))
        names = {k: mapping[v] for k, v in names.items()}
        names[f"w{i}"] = middle
    if full_target_runs:
        from verify_sentinel_ear_cursor import exchange_runs

        names = exchange_runs(tri, names, len(jobs), "C")
        return tri, names, jobs, lows
    exported = set()
    for j in lows:
        c, d = jobs[j][1], jobs[j - 1][1]
        runs = [(a, a + 1, 9 * p - 1, 9 * p) for a in range(j - 2, j + 2)]
        runs.extend([(j - 1, j + 2, c - 1, c), (j - 2, j + 1, d + 2, d + 3)])
        for a, b, x, y in runs:
            if (a, b) in exported:
                continue
            exported.add((a, b))
            target = {names[f"z{a}C"], names[f"z{b}C"]}
            (face,) = (
                f
                for f in incident_faces(tri, names, ("m", q(x), q(y)))
                if {
                    em.simplex().vertex(em.face()).index()
                    for em in tri.triangle(f).embeddings()
                }
                == target
            )
            names = local_move(tri, names, partial(tri.pachner, tri.triangle(face)))
            assert names
    return tri, names, jobs, lows


def face_index(tri):
    faces = defaultdict(list)
    for f in tri.triangles():
        faces[frozenset(material(f))].append(f)

    def one(*vertices):
        (f,) = faces[frozenset(vertices)]
        return f

    return one


def ear_disk(one, names, j, root):
    a, tip, b = [names[q(root + i)] for i in range(3)]
    h = names[f"h{j}"]
    detours = [names[f"d{i}_{j}"] for i in range(2)]
    centre = names[f"rear_{j}"]
    return [
        one(h, a, b),
        one(h, a, tip),
        one(h, b, tip),
        *(one(h, tip, d) for d in detours),
        *(one(centre, x, d) for x in (h, tip) for d in detours),
    ]


def confirm_disk(tri, faces, boundary_vertices):
    assert len({f.index() for f in faces}) == len(faces)
    multiplicity = Counter(f.edge(i).index() for f in faces for i in range(3))
    vertices = {v for f in faces for v in material(f)}
    adjacent = defaultdict(set)
    for face in faces:
        for i in range(3):
            adjacent[face.edge(i).index()].add(face.index())
    by_id = {face.index(): face for face in faces}
    reached = set()
    pending = [faces[0].index()]
    while pending:
        i = pending.pop()
        if i not in reached:
            reached.add(i)
            for j in range(3):
                pending.extend(adjacent[by_id[i].edge(j).index()] - reached)
    assert reached == set(by_id)
    assert max(multiplicity.values()) == 2
    assert len(vertices) - len(multiplicity) + len(faces) == 1
    rim = [e for e, count in multiplicity.items() if count == 1]
    assert (
        len(rim) == len(boundary_vertices)
        and {tri.edge(e).vertex(i).index() for e in rim for i in (0, 1)}
        == boundary_vertices
    )
    for v in vertices:
        adj = defaultdict(set)
        for f in faces:
            for i in range(3):
                if f.vertex(i).index() == v:
                    a, b = [f.edge(j).index() for j in range(3) if i != j]
                    adj[a].add(b)
                    adj[b].add(a)
        todo = [next(iter(adj))]
        seen = set()
        while todo:
            a = todo.pop()
            if a not in seen:
                seen.add(a)
                todo.extend(adj[a] - seen)
        assert seen == set(adj) and max(map(len, adj.values())) == 2
        assert sum(len(neighbors) == 1 for neighbors in adj.values()) == 2 * (
            v in boundary_vertices
        )
    return vertices


def knot_vertices(names, jobs, j, hub):
    return [
        names[f"h{j}"],
        names[f"z{j}A"],
        names[q(jobs[j - 1][1] + 1)],
        names[hub],
        names[q(jobs[j][1] + 2)],
    ]


def disk_orientation(faces, start, end):
    incidence = defaultdict(list)
    for face in faces:
        for side in range(3):
            edge = face.edge(side)
            a = face.vertex((side + 1) % 3).index()
            b = face.vertex((side + 2) % 3).index()
            sign = 1 if edge.vertex(0).index() == a else -1
            incidence[edge.index()].append((face.index(), sign))
            if {a, b} == {start, end}:
                root = face.index()
                first_sign = 1 if a == start else -1
                root_edge = edge.index()
    assert len(incidence[root_edge]) == 1
    neighbours = defaultdict(list)
    for sides in incidence.values():
        if len(sides) == 2:
            (i, a), (j, b) = sides
            neighbours[i].append((j, -a * b))
            neighbours[j].append((i, -a * b))
    orientation = {root: first_sign}
    queue = [root]
    for i in queue:
        for j, sign in neighbours[i]:
            if j not in orientation:
                orientation[j] = sign * orientation[i]
                queue.append(j)
            assert orientation[j] == sign * orientation[i]
    assert len(orientation) == len(faces)
    return orientation


def rear_probe(tri, one, names, jobs, row):
    root = jobs[row][1]
    patch = ear_disk(one, names, row, root)
    orientation = disk_orientation(patch, names[q(root)], names[q(root + 2)])
    apex = names[f"rear_{row}"]
    centre_faces = {f.index() for f in patch if apex in material(f)}
    assert len(centre_faces) == 4
    link, inclusion, labels = link_data(tri, apex)
    poles = {i for i, v in labels.items() if v == names["t"]}
    assert len(poles) == 2 and link.size() == 8
    equator = set()
    for face in link.triangles():
        tetrahedron = tri.tetrahedron(inclusion.simpImage(face.index()))
        perm = inclusion.facetPerm(face.index())
        (pole,) = [i for i in range(3) if face.vertex(i).index() in poles]
        equator.add(tetrahedron.triangle(perm[pole]).index())
    assert equator == centre_faces
    return apex, {i: orientation[i] for i in centre_faces}


def spanning_disks(tri, names, jobs, lows):
    one = face_index(tri)
    probes = {r: rear_probe(tri, one, names, jobs, r) for r in lows}
    for j in lows:
        c, d = jobs[j][1], jobs[j - 1][1]
        h, A, previous, k, _ = knot_vertices(names, jobs, j, "k")
        C, w = names[f"z{j}C"], names[f"w{j}"]
        faces = [one(w, z, e) for z in (A, C) for e in (h, previous)]
        spent = {r + 1 for pair in jobs[:j] for r in pair}
        rim = [
            previous,
            *(names[q(v)] for v in range(d, c + 1, -1) if v % 3 != 1 or v in spent),
            h,
        ]
        assert len(rim) == len(set(rim))
        faces.extend(one(C, a, b) for a, b in pairwise(rim))
        for root in range(c + 3, d, 3):
            if root + 1 not in spent:
                (row,) = (i for i, pair in enumerate(jobs) if root in pair)
                faces.extend(ear_disk(one, names, row, root))
        faces.extend(one(k, names[q(v)], names[q(v + 1)]) for v in range(c + 2, d + 1))
        vertices = confirm_disk(tri, faces, set(knot_vertices(names, jobs, j, "k")))
        orientation = disk_orientation(faces, h, A)
        assert names["t"] not in vertices
        for r, (apex, equator) in probes.items():
            crosses = r > j and jobs[r][1] > c
            assert (apex in vertices) == crosses
            if crosses:
                assert all(orientation[f] == sign for f, sign in equator.items())
        digit = sum(apex in vertices for apex, _ in probes.values())
        print(f"Row {j}: signed rear-probe inversion digit {digit}")
        all_centres = {names[f"z{i}C"] for i in range(1, len(jobs))}
        assert vertices & all_centres == {C}
        for other in lows:
            if jobs[other][1] < c:
                assert set(knot_vertices(names, jobs, other, "k")) & vertices == {k}
        print(f"Row {j}: embedded five-sided disk of {len(faces)} triangles")


def split_hub(tri, names, jobs, lows):
    order = sorted(lows, key=lambda j: jobs[j][1])
    for outer, inner in pairwise(order):
        c, d = jobs[inner][1], jobs[inner - 1][1]
        out, names, cell = split_vertex(
            tri, names, "k", {names["u"], names["t"]}, {names[q(c)], names[q(d + 2)]}
        )
        choices = [cell.vertex(i).index() for i in (0, 1)]
        for j, tag in ((outer, f"k{outer}"), (inner, "k")):
            (names[tag],) = [
                v for v in choices if true_edges(out, v, names[q(jobs[j][1] + 2)])
            ]
        tri = out
    names[f"k{order[-1]}"] = names["k"]
    return tri, names


def projections(tri, names, jobs, lows):
    one = face_index(tri)
    knots = []
    vertices = set()
    for j in lows:
        path = knot_vertices(names, jobs, j, f"k{j}")
        assert vertices.isdisjoint(path)
        vertices.update(path)
        edges = []
        for a, b in cycle(path):
            candidates = true_edges(tri, a, b)
            if len(candidates) > 1:
                assert (a, b) == (path[2], path[3])
                f = one(a, b, names[q(jobs[j - 1][1] + 2)])
                candidates = [
                    e for e in candidates if any(f.edge(i) == e for i in range(3))
                ]
            (e,) = candidates
            edges.append(e.index())
        knots.append(boundary(edges))
    decoder = []
    for j in lows:
        a, c = jobs[j]
        walk = [names["v"], names[q(a + 2)], names[f"h{j}"], names[q(c + 2)]]
        edges = []
        for x, y in cycle(walk):
            (edge,) = true_edges(tri, x, y)
            edges.append(edge.index())
        decoder.append(boundary(edges))
    for j in lows:
        for shift in (0, -1):
            forbidden = {names[f"z{i}C"] for i in range(j - 1 + shift, j + 3 + shift)}
            internal = [
                e
                for e in tri.edges()
                if all(e.vertex(i).index() in forbidden for i in (0, 1))
            ]
            assert len(internal) == 4
            pivots = {}
            for face in tri.triangles():
                if forbidden.isdisjoint(material(face)):
                    row = reduce_boundary(
                        boundary(face.edge(i).index() for i in range(3)), pivots
                    )
                    if row:
                        pivots[row.bit_length() - 1] = row
            result = [bool(reduce_boundary(chain, pivots)) for chain in knots]
            assert result == [i == j for i in lows]
            reader = [bool(reduce_boundary(chain, pivots)) for chain in decoder]
            assert reader == [i == j and shift == 0 for i in lows]
            print(f"Row {j}, {'D' if shift else 'C'} linking: {list(map(int, result))}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("permutation", nargs="*", type=int, default=[2, 3, 1])
    permutation = parser.parse_args().permutation
    tri, names, jobs, lows = fixture(permutation)
    spanning_disks(tri, names, jobs, lows)
    tri, names = split_hub(tri, names, jobs, lows)
    projections(tri, names, jobs, lows)
    check = R.Triangulation3(tri)
    check.simplify()
    assert check.isSphere()
    print(f"S3, {tri.size()} tetrahedra, {len(lows)} disjoint knots")


if __name__ == "__main__":
    main()
