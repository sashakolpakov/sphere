"""Build a native sentinel ear stock and check its small mixed boundary graph."""

from collections import defaultdict, deque
from functools import partial

from verify_crossed_ear_portal import (
    cap_word,
    check_numerical_rail,
    prepare_ear,
    switch_ears,
)
from verify_crossing_ear_matchings import chart, ear, tip
from verify_linking_of_terminal_ear_centres import cap_boundary
from verify_printed_pair_on_private_radial_pages import local_move, true_edges
from verify_private_axis_radial_print import material
from verify_terminal_ear_centre_split import q, split_centre


def sentinel_fixture(width, heights):
    """Return the split history and the numerical roots of all its writes."""
    tri, names, _ = chart(4 * width)
    jobs = []
    for i, height in enumerate(heights):
        jobs.extend(((width - 1 - i, 3 * width - height), (width + i, 3 * width + i)))
    spent = set()
    previous = None
    roots = [(3 * a, 3 * b) for a, b in jobs]
    for i, ((a, b), (x, y)) in enumerate(zip(jobs, roots, strict=True)):
        if previous is None:
            arc = list(range(x + 2, y + 1))
        elif i % 2:
            arc = [*range(x, previous[0], -1), *range(previous[1] + 2, y + 1)]
        else:
            arc = [*range(x + 2, previous[0] + 2), *range(previous[1], y + 1, -1)]
        route = [q(k) for k in arc if k % 3 != 1 or k in spent]
        for site in (a, b):
            names = prepare_ear(tri, names, ear(site))
        tri, names = switch_ears(tri, names, tip(a), tip(b))
        names[f"h{i}"] = names["middle"]

        def opposite(first, second, chart_names=names):
            if not first.startswith("q") or not second.startswith("q"):
                return None
            lo, hi = sorted((int(first[1:]), int(second[1:])))
            if hi == lo + 2 and lo % 3 == 0 and lo + 1 not in spent:
                return chart_names[q(lo + 1)]
            return chart_names["v"]

        tri, names, centre = cap_boundary(
            tri, names, ["middle", *route], opposite=opposite
        )
        names[f"z{i}"] = centre
        tri, names = cap_word(tri, names, "t", ("middle", tip(a)))
        spent.update((x + 1, y + 1))
        previous = (x, y)
    for i in range(1, len(jobs)):
        tri, names = split_centre(
            tri,
            names,
            i,
            old=roots[i - 1][0] + 1,
            bank_guards=(3 * width - 1, 9 * width - 1),
        )
    return tri, names, roots


def edge_ends(edge):
    return tuple(edge.vertex(j).index() for j in (0, 1))


def common_sectors(tri, names, centres):
    """The true numerical m-face sectors with different centres on their two sides."""
    out = defaultdict(list)
    for face in tri.triangles():
        rim = set(material(face))
        if names["m"] not in rim:
            continue
        shores = {em.simplex().vertex(em.face()).index() for em in face.embeddings()}
        if len(shores) != 2 or not shores <= centres.keys():
            continue
        rays = tuple(
            edge.index()
            for edge in (face.edge(j) for j in range(3))
            if names["m"] in edge_ends(edge)
        )
        assert len(rays) == 2
        pair = tuple(sorted(centres[x] for x in shores))
        out[pair].append((face.index(), rays))
    return out


def exchange_runs(tri, names, count, bank):
    """Exchange each actual common m-fan disk using one 2–3 then successive 3–2 moves."""
    tags = [f"z{i}{bank}" for i in range(1, count)]
    centres = {names[tag]: tag for tag in tags}
    numerical = {v: k for k, v in names.items() if k.startswith("q")}
    runs = []
    for pair, items in common_sectors(tri, names, centres).items():
        adjacency = defaultdict(list)
        for face, (a, b) in items:
            adjacency[a].append((face, b))
            adjacency[b].append((face, a))
        seen = set()
        for start, choices in adjacency.items():
            if len(choices) == 2 and tri.edge(start).degree() == 4:
                continue
            for face, other in choices:
                if face in seen:
                    continue
                path = [start]
                while face not in seen:
                    seen.add(face)
                    path.append(other)
                    if len(adjacency[other]) != 2 or tri.edge(other).degree() != 4:
                        break
                    face, other = next(
                        item for item in adjacency[other] if item[0] != face
                    )
                names_on_path = []
                for edge in path:
                    (v,) = set(edge_ends(tri.edge(edge))) - {names["m"]}
                    names_on_path.append(numerical[v])
                runs.append((pair, names_on_path))
        assert seen == {face for face, _ in items}
    for pair, path in runs:
        centres = {names[tag]: tag for tag in pair}
        required = {names["m"], names[path[0]], names[path[1]]}
        (face,) = [
            f
            for f, _ in common_sectors(tri, names, centres)[pair]
            if set(material(tri.triangle(f))) == required
        ]
        names = local_move(tri, names, partial(tri.pachner, tri.triangle(face)))
        assert names is not None
        for guard in path[1:-1]:
            wanted = {names[tag] for tag in pair}
            candidates = []
            for edge in true_edges(tri, names["m"], names[guard]):
                if edge.degree() != 3:
                    continue
                neighbours = {
                    em.simplex().vertex(em.vertices()[k]).index()
                    for em in edge.embeddings()
                    for k in (2, 3)
                }
                if wanted <= neighbours:
                    candidates.append(edge)
            (edge,) = candidates
            names = local_move(tri, names, partial(tri.pachner, edge))
            assert names is not None
    return names


def components(graph):
    unseen = set(graph)
    while unseen:
        seed = unseen.pop()
        component = {seed}
        queue = deque([seed])
        while queue:
            for v in graph[queue.popleft()]:
                if v in unseen:
                    unseen.remove(v)
                    component.add(v)
                    queue.append(v)
        yield component


def port_test(tri, names, roots):
    """Compute the actual surface rank by cutting its dual graph at the marked mixed edges."""
    last = len(roots) - 1
    centres = {names[f"z{i}C"]: i for i in range(1, last + 1)}
    numerical = {v for tag, v in names.items() if tag.startswith("q")}
    cgraph = {
        tuple(sorted(centres[v] for v in edge_ends(edge)))
        for edge in tri.edges()
        if set(edge_ends(edge)) <= centres.keys()
    }
    lows = range(2, last, 4)
    assert cgraph == {(i, i + 1) for i in range(1, last)} | {
        (i - 1, i + 2) for i in lows
    }
    labels = {}
    for edge in tri.edges():
        verts = set(edge_ends(edge))
        if len(verts & centres.keys()) == len(verts - centres.keys()) == 1:
            (c,), (y,) = verts & centres.keys(), verts - centres.keys()
            labels[edge.index()] = (centres[c], y)
    disks = []
    inner = set()
    tails = {}
    for i in lows:
        x = roots[i][1]
        far, tip_vertex, near = (names[q(x + j)] for j in range(3))
        disks.append(
            {
                (i - 1, near),
                (i, near),
                (i + 1, near),
                (i + 2, near),
                (i + 2, tip_vertex),
                (i + 2, far),
                (i - 1, far),
            }
        )
        inner.add(frozenset(((i, near), (i, names[f"h{i}"]))))
        tails[near] = i + 2
    outer = frozenset(((last, names[f"h{last}"]), (last, names[q(roots[last][1])])))
    mixed = {}
    marked = set()
    crossed = set()
    for face in tri.triangles():
        ends = tuple(
            face.edge(j).index() for j in range(3) if face.edge(j).index() in labels
        )
        if not ends:
            continue
        assert len(ends) == 2
        (a, x), (b, y) = (labels[k] for k in ends)
        side = frozenset(((a, x), (b, y)))
        mixed[face.index()] = (
            ends,
            tuple(em.simplex().index() for em in face.embeddings()),
        )
        private_page = x not in numerical and y not in numerical
        final_bar = a == b == last and x in numerical and y in numerical
        guard_tail = x == y and x in tails and min(a, b) >= tails[x]
        event = any(side <= disk for disk in disks)
        if (
            private_page
            or final_bar
            or guard_tail
            or event
            or side in inner
            or side == outer
        ):
            marked.add(face.index())
        if side in inner or side == outer:
            assert side not in crossed
            crossed.add(side)
    assert crossed == inner | {outer}
    for include_outer in (False, True):
        primal, dual = defaultdict(list), defaultdict(list)
        size = 0
        for face, ((a, b), (r, s)) in mixed.items():
            dual.setdefault(r, [])
            dual.setdefault(s, [])
            if face in marked and (
                include_outer or frozenset((labels[a], labels[b])) != outer
            ):
                primal[a].append(b)
                primal[b].append(a)
                size += 1
            else:
                dual[r].append(s)
                dual[s].append(r)
        assert len(list(components(primal))) == 1
        regions = len(list(components(dual)))
        image_rank = size - len(primal) + 2 - regions
        print(
            f"outside port {include_outer}: rank {image_rank}, {regions} regions, {size} native edges"
        )
        assert image_rank == 2 * len(lows) - int(not include_outer)


def verify():
    width, heights = 7, (4, 2, 5, 1, 6, 3, 7)
    tri, names, roots = sentinel_fixture(width, heights)
    for bank in ("A", "C"):
        names = exchange_runs(tri, names, len(roots), bank)
    pairs = [(a + 1, b + 1) for a, b in roots]
    assert tri.isValid() and tri.isClosed()
    check_numerical_rail(tri, names, 12 * width, pairs, pairs[-1])
    port_test(tri, names, roots)


if __name__ == "__main__":
    verify()
