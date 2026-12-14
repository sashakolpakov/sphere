"""Print a guard into the vu order, split its rear routing copy, and read the surplus."""

import argparse
from collections import Counter
from functools import partial
from itertools import pairwise, product

from verify_crossed_ear_portal import carry, incident_faces, prepare_ear, switch_ears
from verify_crossing_ear_matchings import chart
from verify_linking_of_crossed_ear_hubs import reduce_boundary
from verify_mirrored_clock_disks import sides
from verify_mirrored_ear_unlink import confirm_disk, ear_disk, face_index, material, q
from verify_native_permutation_path_fillings import ends, face_flag
from verify_printed_pair_on_private_radial_pages import local_move, true_edges
from verify_repeated_radial_splices import R, blowup, cycle, images, link_data
from verify_single_cone_slit import insert_cone
from verify_twisted_rear_ear_transversals import fill


def schedule(permutation):
    b = len(permutation)
    assert sorted(permutation) == list(range(1, b + 1))
    heights = [b + 1, b + 2]
    for i, h in enumerate(permutation):
        heights.extend((h, b + 3 + i))
    p = len(heights)
    targets = [3 * (3 * p - h) for h in heights]
    jobs = []
    for i, y in enumerate(targets):
        x = 6 * (p - 1 - i)
        jobs.extend(
            (
                (12 * p - 3 - y, 12 * p - 3 - x),
                (targets[(i + 1) % p] - 6 * p, 12 * p - 6 - x),
            )
        )
    return 4 * p, jobs


def opposite(face):
    return {em.simplex().vertex(em.face()).index() for em in face.embeddings()}


def propagate(tri, names, source, printed, tip):
    for down, up in pairwise(("t", "k", "u", "v")):
        (face,) = (
            tri.triangle(i)
            for i in incident_faces(tri, names, (down, source, tip))
            if opposite(tri.triangle(i)) == {names[up], names[printed]}
        )
        names = local_move(tri, names, partial(tri.pachner, face))
        assert names is not None
    return names


def split_guard(tri, names, source, printed, tip, row):
    (face,) = incident_faces(tri, names, (source, printed, "k"))
    f = tri.triangle(face)
    corner = next(i for i in range(3) if f.vertex(i).index() == names[source])
    source_k = f.edge(corner).index()
    wanted = {names[tag] for tag in (printed, tip, "k", "t")}
    (tet,) = (
        cell
        for cell in tri.tetrahedra()
        if {cell.vertex(i).index() for i in range(4)} == wanted
        and source_k in {cell.edge(i).index() for i in range(6)}
    )
    before = {i: i for i in range(tri.countVertices())}
    after = local_move(tri, before, partial(tri.pachner, tet))
    assert after is not None
    names = {tag: after[v] for tag, v in names.items()}
    w = f"W{row}"
    (names[w],) = set(range(tri.countVertices())) - set(after.values())
    link, inc, labels = link_data(tri, names[printed])
    hexagon = [names[tag] for tag in ("t", "middle", tip, source, "k", w)]
    options = []
    for a, b in cycle(hexagon):
        choices = []
        for e in link.edges():
            x, y = [e.vertex(k).index() for k in (0, 1)]
            if (labels[x], labels[y]) == (a, b):
                choices.append((x, y, e))
            if (labels[y], labels[x]) == (a, b):
                choices.append((y, x, e))
        options.append(choices)
    for walk in product(*options):
        if any(a[1] != b[0] for a, b in cycle(walk)):
            continue
        slit = set()
        for _, _, edge in walk:
            em = edge.embedding(0)
            i = em.simplex().index()
            p = inc.facetPerm(i)
            slit.add((inc.simpImage(i), p[em.edge()], p[3]))
        out = R.Triangulation3(tri)
        blowup(out, names[printed], slit)
        moved = images(tri, out, {i: [(i, range(4))] for i in range(tri.size())})
        new = {
            tag: next(iter(moved[v])) for tag, v in names.items() if v != names[printed]
        }
        children = []
        for child in moved[names[printed]]:
            new[printed] = child
            children.append((len(incident_faces(out, new, (printed, "u", "v"))), child))
        if sorted(n for n, _ in children) != [0, 2]:
            continue
        routing = f"routing{row}"
        (_, new[routing]), (_, new[printed]) = sorted(children)
        if incident_faces(out, new, ("k", routing, source)):
            return out, new, routing, w
    raise ValueError(f"No separating hexagon for {printed}")


def routes(tri, names, word):
    options = []
    for a, b in cycle(word):
        roles = ("t", a, b)
        vertices = tuple(names[tag] for tag in roles)
        faces = incident_faces(tri, names, roles)
        options.append([face_flag(tri, i, vertices) for i in faces])

    def visit(i, flags, used):
        if i == len(options):
            faces = {tri.tetrahedron(t).triangle(f).index() for t, f, _ in flags}
            if (
                len(faces) == len(flags)
                and ends(tri, flags[-1])[1] == ends(tri, flags[0])[0]
            ):
                yield flags
            return
        for flag in options[i]:
            start, _ = ends(tri, flag)
            if start in used or (flags and start != ends(tri, flags[-1])[1]):
                continue
            yield from visit(i + 1, [*flags, flag], used | {start})

    yield from visit(0, [], set())


def rail(tri, names, first, second):
    (edge,) = true_edges(tri, names[first], names[second])
    corners, spokes = [], []
    for em in edge.embeddings():
        cell, p = em.simplex(), em.vertices()
        j = p[0] if cell.vertex(p[0]).index() == names[first] else p[1]
        corners.append(cell.vertex(p[2]).index())
        spokes.append(cell.edge(j, p[2]).index())
    return corners, spokes


def circular_equal(a, b):
    return len(a) == len(b) and any(
        all(a[(i + d * j) % len(a)] == x for j, x in enumerate(b))
        for i in range(len(a))
        for d in (1, -1)
        if a[i] == b[0]
    )


def numerical_arms(jobs, row, used):
    x, y = jobs[row]
    if not row:
        return [[q(x), "H", q(y)], [q(x), "H", q(y + 2)]]
    a, b = jobs[row - 1]
    left = range(x, a, -1) if a < x else range(x + 2, a + 2)
    right = range(b + 2, y + 1) if b < y else range(b, y + 1, -1)
    return [[q(k) for k in (*left, *right) if k % 3 != 1 or k in used]]


def choose_row(tri, names, jobs, row, used, insertions, split, *, rewrite_word=None):
    x, y = jobs[row]
    tip = q(x + 1)
    for arm in numerical_arms(jobs, row, used):
        for i in incident_faces(tri, names, ("t", "middle", tip)):
            out = R.Triangulation3(tri)
            f = out.triangle(i)
            corners = opposite(f)
            source = next(q(k) for k in (x, x + 2) if names[q(k)] in corners)
            printed = next(q(k) for k in (y, y + 2) if names[q(k)] in corners)
            new = local_move(out, names, partial(out.pachner, f))
            assert new is not None
            new = propagate(out, new, source, printed, tip)
            if split:
                out, new, routing, w = split_guard(out, new, source, printed, tip, row)
                detour = (routing, w)
            else:
                detour = (printed,)
            inserts = {
                **insertions,
                (source, tip): detour,
                (tip, source): detour[::-1],
            }
            word = ["middle"]
            for a, b in pairwise(arm):
                word.append(a)
                word.extend(inserts.get((a, b), ()))
            word.append(arm[-1])
            if rewrite_word is not None:
                word = rewrite_word(word)
            for flags in routes(out, new, word):
                capped = R.Triangulation3(out)
                base = capped.size()
                panels = [("pole", j, (j + 1) % len(flags)) for j in range(len(flags))]
                insert_cone(capped, panels, flags, check_closed=False)
                try:
                    labels = carry(out, capped, new)
                except AssertionError:
                    continue
                corners, spokes = rail(capped, labels, "t", "k")
                repeated = {s for s in spokes if spokes.count(s) != 1}
                expected = {labels[tip]} if split else {labels[tip], labels[printed]}
                if (
                    len(repeated) == len(expected)
                    and {corners[spokes.index(s)] for s in repeated} == expected
                    and all(spokes.count(s) == 2 for s in repeated)
                ):
                    if not split:
                        faces = incident_faces(capped, labels, ("t", tip, printed))
                        if not any(
                            opposite(capped.triangle(f)) == {labels["k"]} for f in faces
                        ):
                            continue
                    labels[f"time{row}"] = capped.tetrahedron(base).vertex(0).index()
                    return capped, labels, inserts, source, printed, len(flags)
    raise ValueError(f"No embedded numerical rear route at row {row}")


def construct(permutation, recognise_each=False, split=True, *, sites_jobs=None):
    sites, jobs = schedule(permutation) if sites_jobs is None else sites_jobs
    tri, names, _ = chart(sites)
    used, insertions, history = set(), {}, []
    numerical = [q(i) for i in range(3 * sites)]
    for row, (x, y) in enumerate(jobs):
        before = tri.size()
        for root in (x, y):
            names = prepare_ear(tri, names, tuple(q(root + j) for j in range(3)))
        tri, names = switch_ears(tri, names, q(x + 1), q(y + 1))
        base = tri.size()
        front_flags = next(routes_with_pole(tri, names, "m", ("middle", q(x + 1))))
        names, _ = fill(tri, names, front_flags, direct=False)
        names[f"h{row}"] = names["middle"]
        for tag, offset in (("d0", 0), ("d1", 2), ("rear", 4)):
            names[f"{tag}_{row}"] = tri.tetrahedron(base + offset).vertex(0).index()
        tri, names, insertions, gs, qb, length = choose_row(
            tri, names, jobs, row, used, insertions, split
        )
        at = numerical.index(gs)
        numerical.insert(at + (gs == q(x)), qb)
        assert circular_equal(
            rail(tri, names, "v", "u")[0], [names[k] for k in numerical]
        )
        assert tri.size() == before + (33 if split else 24) + 2 * length
        assert tri.isValid() and tri.isClosed() and tri.homology().rank() == 0
        if recognise_each:
            assert tri.isSphere()
        used.update((x + 1, y + 1))
        history.append((x, y, gs, qb))
    assert tri.isSphere()
    return tri, names, history


def routes_with_pole(tri, names, pole, word):
    swapped = dict(names, t=names[pole])
    yield from routes(tri, swapped, word)


def check_surplus(tri, names, history, split=True):
    red = {names[q(i)] for i in range(3 * len(history))}
    if split:
        for j in range(len(history)):
            red.update((names[f"routing{j}"], names[f"W{j}"]))
    else:
        red.add(names["t"])
        red.update(names[f"time{j}"] for j in range(len(history)))
    faces = {f.index() for f in tri.triangles() if set(material(f)) <= red}
    edges = {
        e.index()
        for e in tri.edges()
        if all(e.vertex(k).index() in red for k in (0, 1))
    }
    vertices = set(red)
    if split:
        # Check the free faces used when both kinds of ear disk are adjoined.
        ordered = [q(i) for i in range(3 * len(history))]
        expected_edges = list(pairwise(ordered))
        expected_faces = []
        for j, (a, _, g, _) in enumerate(history):
            tip, r, w = q(a + 1), f"routing{j}", f"W{j}"
            expected_edges.extend(
                ((q(a), q(a + 2)), (r, g), (r, tip), (w, r), (w, tip))
            )
            expected_faces.append((g, tip, r))
        actual_edges = Counter(
            tuple(sorted(tri.edge(e).vertex(k).index() for k in (0, 1))) for e in edges
        )
        actual_faces = Counter(tuple(sorted(material(tri.triangle(f)))) for f in faces)
        assert actual_edges == Counter(
            tuple(sorted(names[a] for a in e)) for e in expected_edges
        )
        assert actual_faces == Counter(
            tuple(sorted(names[a] for a in f)) for f in expected_faces
        )
    one = face_index(tri)
    for j, (root, _, _, qb) in enumerate(history):
        disk = ear_disk(one, names, j, root)
        confirm_disk(tri, disk, {names[q(root + i)] for i in range(3)})
        for f in disk:
            vertices.update(material(f))
            faces.add(f.index())
            edges.update(f.edge(i).index() for i in range(3))
        if not split:
            continue
        rim = (f"routing{j}", f"W{j}", q(root + 1))
        candidates = [incident_faces(tri, names, (qb, a, b)) for a, b in cycle(rim)]
        witnessed = False
        for indices in product(*candidates):
            try:
                confirm_disk(
                    tri, [tri.triangle(i) for i in indices], {names[k] for k in rim}
                )
            except AssertionError:
                continue
            components = sides(tri, names[qb], set(indices))
            rays = true_edges(tri, names[qb], names["v"])
            assert len(rays) == 2
            if components[rays[0].index()].isdisjoint(components[rays[1].index()]):
                witnessed = True
                break
        assert witnessed, (j, qb, rim)
    parent = {v: v for v in vertices}

    def root(v):
        while parent[v] != v:
            v = parent[v]
        return v

    for e in edges:
        a, b = [tri.edge(e).vertex(k).index() for k in (0, 1)]
        parent[root(a)] = root(b)
    components = len({root(v) for v in vertices})
    pivots = {}
    for i in faces:
        f = tri.triangle(i)
        boundary = 0
        for k in range(3):
            boundary ^= 1 << f.edge(k).index()
        boundary = reduce_boundary(boundary, pivots)
        if boundary:
            pivots[boundary.bit_length() - 1] = boundary
    rank = len(edges) - len(vertices) + components - len(pivots)
    return rank


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("permutation", type=int, nargs="*", default=[1])
    parser.add_argument("--recognise-each", action="store_true")
    parser.add_argument(
        "--unsplit", action="store_true", help="keep the common doubled rear segment"
    )
    args = parser.parse_args()
    tri, names, history = construct(
        args.permutation, args.recognise_each, not args.unsplit
    )
    rank = check_surplus(tri, names, history, not args.unsplit)
    assert rank == len(history), (rank, len(history))
    print(f"Rows={len(history)} tetrahedra={tri.size()} b1_after_front_disks={rank}")
