"""Print spatial pairs using separators on the two ordinary vertex-link spheres."""

from argparse import ArgumentParser
from collections import defaultdict
from functools import partial
from itertools import pairwise, permutations

import networkx as nx
from verify_compressed_radial_scar import rotation
from verify_crossed_ear_portal import carry, incident_faces, shores, sphere_chart
from verify_mirrored_ear_unlink import q, true_edges
from verify_native_permutation_path_fillings import face_flag
from verify_renewed_axis_original_ears import same_cycle
from verify_repeated_radial_splices import R, cycle, link_data
from verify_shaved_epoch_disks import vertices
from verify_single_cone_slit import insert_cone
from verify_split_guard_ear_sequence import local_move


def seed(width):
    rim = [q(i) for i in range(3 * (width + 2))]
    tri, names = sphere_chart(rim, [("H", a, b) for a, b in cycle(rim)])
    names.update(K=names["v"], a=names["k"])
    for site in range(1, width + 1):
        (edge,) = true_edges(tri, names["a"], names[q(3 * site)])
        assert edge.degree() == 4
        names = local_move(tri, names, partial(tri.collapseEdge, edge))
        assert names is not None
    assert tri.size() == 14 * width + 36
    return tri, names, rim


def gate(tri, names, site):
    private = {names[q(3 * site + x)] for x in (-1, 1)}
    (face,) = (
        tri.triangle(i)
        for i in incident_faces(tri, names, ("K", "u", "a"))
        if {
            em.simplex().vertex(em.face()).index()
            for em in tri.triangle(i).embeddings()
        }
        == private
    )
    return face


def launch(tri, names, s, d):
    (rail,) = true_edges(tri, names["u"], names["a"])
    word = rotation(rail)
    first, second = [q(3 * site + 1) for site in (s, d)]
    old = R.Triangulation3(tri)
    assert tri.move02(rail, word.index(names[first]), word.index(names[second]))
    names = carry(old, tri, names)
    assert true_edges(tri, names[first], names[second])
    return names, (first, second)


def trace_cycle(link, edges, bands, first, last):
    """Extract a simple separating circle from the even boundary of a dual cut."""
    incident = defaultdict(set)
    for e in edges:
        for v in vertices(link.edge(e), 1):
            incident[v].add(e)
    remaining = set(edges)
    while remaining:
        start = vertices(link.edge(next(iter(remaining))), 1)[0]
        seen = {start: 0}
        path = []
        v = start
        while True:
            e = next(iter(incident[v] & remaining))
            x, y = vertices(link.edge(e), 1)
            w = y if v == x else x
            path.append((v, w, e))
            remaining.remove(e)
            if w in seen:
                cut = path[seen[w] :]
                remaining.update(step[2] for step in path[: seen[w]])
                break
            seen[w] = len(path)
            v = w
        blocked = {step[2] for step in cut}
        dual = nx.Graph()
        dual.add_nodes_from(range(link.size()))
        dual.add_edges_from(ends for ed, ends in bands.items() if ed not in blocked)
        if not nx.has_path(dual, first, last):
            return cut
    raise AssertionError("No simple component separates the selected gates")


def separating_circle(tri, names, pole, gates):
    link, inc, mat = link_data(tri, names[pole])
    assert link.eulerChar() == 2
    taboo = {names["u"], names["a" if pole == "K" else "K"]}
    numerical = {names["t"], names["H"]}
    bands, flags, slit = {}, {}, {}
    dual = nx.DiGraph()
    infinity = link.countEdges() + 1
    for edge in link.edges():
        eid = edge.index()
        i, j = [emb.simplex().index() for emb in edge.embeddings()]
        bands[eid] = i, j
        em = edge.embedding(0)
        p = inc.facetPerm(i)
        tet = tri.tetrahedron(inc.simpImage(i))
        face = tet.triangle(p[em.edge()]).index()
        flags[eid] = face
        if face in gates:
            slit[face] = i
        x, y = vertices(edge, 1)
        pair = {mat[x], mat[y]}
        forbidden = bool(pair & taboo) or len(pair) < 2 or pair == numerical
        if i == j:
            continue
        weight = infinity if forbidden else 1
        for f, g in ((i, j), (j, i)):
            old = dual.get_edge_data(f, g, default={}).get("capacity", 0)
            dual.add_edge(f, g, capacity=weight + old)
    first, last = [slit[f] for f in gates]
    if first == last:
        return None
    size, (left, _) = nx.minimum_cut(dual, first, last)
    if size >= infinity:
        return None
    boundary = {ed for ed, (i, j) in bands.items() if (i in left) != (j in left)}
    cut = trace_cycle(link, boundary, bands, first, last)
    return [
        face_flag(tri, flags[ed], (names[pole], mat[x], mat[y])) for x, y, ed in cut
    ]


def print_on_faces(tri, names, face_ids, flanks, *, preferred=None):
    """Print one flank from each gate after capping their switched shores."""
    fs = [tri.triangle(i) for i in face_ids]
    sets = [{f.edge(k).index() for k in range(3)} for f in fs]
    common = sets[0] & sets[1]
    if len(common) != 1:
        raise ValueError(
            f"Gates {face_ids} share {len(common)} true sides instead of one"
        )
    (shared,) = common
    ends = set(vertices(tri.edge(shared), 1))
    assert names["u"] in ends
    (pole,) = [z for z in ("K", "a") if names[z] not in ends]
    flags = separating_circle(tri, names, pole, face_ids)
    if flags is None:
        raise ValueError(f"No admissible separator for gates {face_ids} at {pole}")
    roles = {"m": names["K"], "t": names["a"], "u": names["u"]}
    a, b = [shores(tri, roles, "u", i) for i in face_ids]
    out = R.Triangulation3(tri)
    for sides in (a, b):
        i, p = sides[1]
        out.tetrahedron(i).unjoin(p[3])
    for sign in (-1, 1):
        i, p = a[sign]
        j, pr = b[-sign]
        out.tetrahedron(i).join(
            p[3], out.tetrahedron(j), R.Perm4(*(pr[p.index(z)] for z in range(4)))
        )
    names = carry(tri, out, names)
    assert out.vertex(names[pole]).linkEulerChar() == 0
    length = len(flags)
    polygon = [("apex", k, (k + 1) % length) for k in range(length)]
    drilled = R.Triangulation3(out)
    cap_tet, corner = insert_cone(out, polygon, flags)
    names = carry(drilled, out, names)
    names["last_cap"] = out.tetrahedron(cap_tet).vertex(corner).index()
    for sign in (-1, 1):
        i, p = a[sign]
        seam = out.tetrahedron(i).triangle(p[3])
        opposite = {em.simplex().vertex(em.face()).index() for em in seam.embeddings()}
        read = tuple(z for z in flanks if names[z] in opposite)
        if len(read) == 2 and (preferred is None or preferred in read):
            break
    else:
        raise ValueError("No seam has the requested opposite flanks")
    names = local_move(out, names, partial(out.pachner, seam))
    assert names is not None and out.size() == tri.size() + 1 + 2 * length
    return out, names, read, pole, length


def step(tri, names, s, d):
    ids = [gate(tri, names, site).index() for site in (s, d)]
    flanks = [q(3 * z + h) for z in (s, d) for h in (-1, 1)]
    return print_on_faces(tri, names, ids, flanks)


def check(width, jobs, *, report=True):
    assert len({x for pair in jobs for x in pair}) == 2 * len(jobs)
    assert all(1 <= x <= width for pair in jobs for x in pair)
    tri, names, rim = seed(width)
    names, first = launch(tri, names, *jobs[0])
    matches = [first]
    steps = []
    for s, d in jobs[1:]:
        tri, names, read, pole, length = step(tri, names, s, d)
        steps.append((pole, length))
        matches.append(read)
        (rail,) = true_edges(tri, names["t"], names["H"])
        assert same_cycle(rotation(rail), [names[z] for z in rim])
        assert all(true_edges(tri, names[x], names[y]) for x, y in matches)
        small = R.Triangulation3(tri)
        small.simplify()
        assert small.isSphere()
    if report:
        print(
            f"{len(matches)} printed pairs, separators {steps}, {tri.size()} tetrahedra"
        )
    return tri, steps


def check_three_block_orders():
    sigs = {}
    for order in permutations(range(3)):
        jobs = [(1, 11)]
        for i in order:
            jobs.extend(((3 * i + 3, 14 - i), (3 * i + 2, 3 * i + 4)))
        tri, steps = check(14, jobs, report=False)
        assert tri.size() == 276 and all(length == 3 for _, length in steps)
        sig = tri.isoSig()
        assert sigs.setdefault(order[-1], sig) == sig
    assert len(set(sigs.values())) == 3
    print("Six schedules, three unmarked spheres, 276 tetrahedra each.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=16)
    parser.add_argument(
        "--sites", type=int, nargs="+", default=(1, 9, 5, 13, 4, 12, 7, 15)
    )
    parser.add_argument("--three-block-orders", action="store_true")
    args = parser.parse_args()
    if args.three_block_orders:
        check_three_block_orders()
        raise SystemExit
    assert len(args.sites) >= 2 and len(args.sites) % 2 == 0
    check(args.width, list(pairwise(args.sites))[::2])
