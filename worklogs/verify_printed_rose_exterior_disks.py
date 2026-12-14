"""Find and certify small proper disks in the exterior of the unsplit rear cap cores."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import product
from random import Random

from ortools.sat.python import cp_model

from verify_mirrored_clock_disks import sides
from verify_mirrored_ear_unlink import material, q, true_edges
from verify_repeated_radial_splices import cycle
from verify_split_guard_ear_sequence import construct


def independent_orders(width, seed):
    rng = Random(seed)
    orders = []
    for _ in range(4):
        order = list(range(width))
        rng.shuffle(order)
        orders.append(order)
    a, b, c, d = orders
    jobs = []
    for i in range(width):
        jobs.append((3 * (width + a[i]), 3 * (3 * width + c[i])))
        jobs.append((3 * b[i], 3 * (2 * width + d[i])))
    return 4 * width, jobs


def clipped_polygon(face, red):
    vertices = [face.vertex(i).index() for i in range(3)]
    points = []
    for i, first in enumerate(vertices):
        following = vertices[(i + 1) % 3]
        if first not in red:
            points.append(("v", first))
        if (first in red) != (following in red):
            points.append(("e", face.edge((i + 2) % 3).index()))
    return points


def connected(adjacency):
    seen = set()
    pending = [next(iter(adjacency))]
    while pending:
        node = pending.pop()
        if node not in seen:
            seen.add(node)
            pending.extend(adjacency[node])
    return seen == set(adjacency)


def check_disk(faces, red):
    # True original edges distinguish two polygons with the same endpoint materials.
    # The non-radial edge of a truncated triangle is private to its true face.
    edge_use = Counter()
    link = defaultdict(lambda: defaultdict(list))
    by_edge = defaultdict(list)
    polygons = []
    for face in faces:
        points = clipped_polygon(face, red)
        assert len(points) >= 3 and len(set(points)) == len(points)
        edges = []
        for a, b in cycle(points):
            if a[0] == b[0] == "e":
                key = ("trace", face.index())
            elif a[0] == "e" or b[0] == "e":
                key = ("old", a[1] if a[0] == "e" else b[1])
            else:
                old, = [face.edge(i) for i in range(3)
                        if {face.edge(i).vertex(j).index() for j in range(2)} == {a[1], b[1]}]
                key = ("old", old.index())
            edges.append(key)
            edge_use[key] += 1
            by_edge[key].append(face.index())
        for i, v in enumerate(points):
            a, b = edges[i - 1], edges[i]
            link[v][a].append(b)
            link[v][b].append(a)
        polygons.append(points)
    assert all(count == (1 if key[0] == "trace" else 2) for key, count in edge_use.items())
    adj = {f.index(): set() for f in faces}
    for ids in by_edge.values():
        for i in ids:
            adj[i].update(j for j in ids if i != j)
    assert connected(adj)
    assert len(link) - len(edge_use) + len(faces) == 1
    for point, graph in link.items():
        assert connected(graph)
        degrees = [len(neighbours) for neighbours in graph.values()]
        assert max(degrees) <= 2
        assert degrees.count(1) == (2 if point[0] == "e" else 0)
    return set(link)


def cut_disk(tri, names, history, row, red):
    x, y, _, _ = history[row]
    poles = [names[f"time{j}"] for j in range(row, min(row + 2, len(history)))]
    target = [names[q(y + k)] for k in range(3)]
    allowed = {names["m"], names["t"], names["v"], names["u"], names["k"], *target, *poles}
    allowed.update(names[q(x + k)] for k in range(3))
    allowed.update(names[key] for key in (f"h{row}", f"rear_{row}", f"d0_{row}", f"d1_{row}"))
    boundary = {e.index() for z in poles for e in true_edges(tri, names["t"], z)}
    assert len(boundary) == 2 * len(poles)
    faces = [f for f in tri.triangles() if set(material(f)) <= allowed and not (
        names["t"] in material(f) and any(
            em.simplex().vertex(em.face()).index() == names["k"] for em in f.embeddings()
        )
    )]
    model = cp_model.CpModel()
    chosen = {f.index(): model.new_bool_var(str(f.index())) for f in faces}
    incidence = defaultdict(list)
    for f in faces:
        for k in range(3):
            incidence[f.edge(k).index()].append(chosen[f.index()])
    assert boundary <= incidence.keys()
    for edge, variables in incidence.items():
        if edge in boundary:
            model.add(sum(variables) == 1)
        else:
            model.add(sum(variables) == 2 * model.new_bool_var(f"internal{edge}"))
    for a, b in cycle(target):
        model.add(sum(chosen[f.index()] for f in faces if set(material(f)) == {names["m"], a, b}) == 1)
    model.add(sum(chosen.values()) <= 12)
    model.minimize(sum(chosen.values()))
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    # A parity surface can be pinched; the direct checks certify a disk for the returned flags.
    while solver.solve(model) in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        found = [f for f in faces if solver.value(chosen[f.index()])]
        try:
            vertices = check_disk(found, red)
        except AssertionError:
            model.add(sum(chosen[f.index()] for f in found) < len(found))
            continue
        return found, vertices
    raise ValueError(f"No sheltered at-most-twelve-face disk in row {row}")


def template_disk(tri, names, history, row, red, *, allow_spare_spokes=False):
    """Resolve the fixed collar on the three sides of the blue h–P–Q disk."""
    x, y, _, printed = history[row]
    if isinstance(printed, str):
        printed = int(printed.removeprefix("q"))
    letters = {
        "m": names["m"], "t": names["t"], "h": names[f"h{row}"],
        "Z": names[f"time{row}"], "P": names[q(x + 1)], "Q": names[q(printed)],
        "C": names[q(2 * y + 2 - printed)],
    }
    terminal = row == len(history) - 1
    if not terminal:
        letters["N"] = names[f"time{row + 1}"]
    words = ["mCP", "mPQ", "mQC", "hCP", "hCQ", "thP", "thQ"]
    words.extend(["tPQ"] if terminal else ["NPQ", "tNP", "tNQ"])
    wanted = {word: frozenset(letters[a] for a in word) for word in [*words, "tZh"]}
    by_material = defaultdict(list)
    for face in tri.triangles():
        key = frozenset(material(face))
        if key in wanted.values():
            by_material[key].append(face)
    corner = by_material[wanted["tZh"]]
    assert len(corner) == 2
    boundary = {
        e.index() for key in ("Z", "N") if key in letters
        for e in true_edges(tri, letters["t"], letters[key])
    }
    boundary_size = 2 if terminal else 4
    if not allow_spare_spokes:
        assert len(boundary) == boundary_size
    for choice in product(*(by_material[wanted[word]] for word in words)):
        faces = [*choice, *corner]
        if not terminal and any(
            letters["t"] in material(face) and
            any(em.simplex().vertex(em.face()).index() == names["k"] for em in face.embeddings())
            for face in faces
        ):
            continue
        uses = Counter(f.edge(j).index() for f in faces for j in range(3))
        used_boundary = {i for i, n in uses.items() if n == 1}
        if len(used_boundary) != boundary_size or not used_boundary <= boundary or max(uses.values()) > 2:
            continue
        try:
            points = check_disk(faces, red)
        except AssertionError:
            continue
        sectors = sides(tri, letters["Q"], {f.index() for f in faces})
        first, second = true_edges(tri, letters["Q"], names["v"])
        assert sectors[first.index()].isdisjoint(sectors[second.index()])
        return faces, points
    raise ValueError(f"No true flags for the fixed collar in row {row}")


def check(width, seed, template=False):
    tri, names, history = construct(None, split=False, sites_jobs=independent_orders(width, seed))
    red = {names["t"], *(names[f"time{i}"] for i in range(len(history)))}
    red_edges = [e for e in tri.edges() if all(e.vertex(k).index() in red for k in (0, 1))]
    assert len(red_edges) == 2 * len(history)
    assert not any(set(material(f)) <= red for f in tri.triangles())
    vertices = set()
    lengths = []
    for i in range(len(history)):
        rule = template_disk if template else cut_disk
        disk, marked = rule(tri, names, history, i, red)
        assert marked & vertices <= {("v", names["m"])}
        assert ("v", names["m"]) in marked
        vertices.update(marked)
        lengths.append(len(disk))
    print(f"{len(history)} rows, {tri.size()} tetrahedra, disk supports {lengths}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=4)
    parser.add_argument("--seed", type=int, default=3)
    parser.add_argument("--template", action="store_true", help="use the fixed ear collar")
    args = parser.parse_args()
    check(args.width, args.seed, args.template)
