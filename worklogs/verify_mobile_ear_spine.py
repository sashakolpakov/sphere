"""Move the posting pivot with the source and expose the chronological path in blue."""

from argparse import ArgumentParser
from collections import Counter, defaultdict

from verify_causal_ear_spine import construct, independent_orders, inner_guard
from verify_mirrored_ear_unlink import q
from verify_on_demand_numerical_clock import red_rank
from verify_printed_rose_exterior_disks import check_disk
from verify_repeated_radial_splices import R, bisect_map, blowup, images, link_data
from verify_split_guard_ear_sequence import true_edges


def mobile_sites(width, seed):
    _, original = independent_orders(width, seed)
    jobs, pivots = [], []
    for i, (x, _) in enumerate(original):
        # Each source has a permanent unused spacer on its inward flank.
        source = 3 * (3 + 2 * (x // 3) + 2 * (i % 2 == 0))
        target = 3 * (4 * width + 9 + (i ^ 1))
        jobs.append((source, target))
        pivots.append(q(source + (5 if i % 2 else -3)))
    return 6 * width + 12, pivots, jobs


def bisect_rung(tri, names, row):
    (edge,) = true_edges(tri, names[f"time{row}"], names[f"time{row + 1}"])
    assert edge.degree() == 4
    out, change, midpoint = bisect_map(tri, edge)
    new = {key: change[v] for key, v in names.items()}
    new[f"d{row}"] = midpoint
    return out, new


def daughter_region(tri, names, history, row):
    link, inclusion, labels = link_data(tri, names[f"time{row}"])
    guard, outgoing = names[inner_guard(history, row)], names[f"d{row}"]
    t_points = [v for v in link.vertices() if labels[v.index()] == names["t"]]
    options = []
    for v in t_points:
        around = {
            labels[em.simplex().vertex(j).index()]
            for em in v.embeddings()
            for j in range(3)
        }
        if {guard, outgoing} <= around:
            options.append(v)
    leaf = min(options, key=lambda v: v.degree())
    # The free spoke is the short daughter cut off in the unused source spacer.
    assert leaf.degree() == 4
    region = {em.simplex().index() for em in leaf.embeddings()}
    if row > 1:
        previous = names[f"d{row - 1}"]
        parent = dict.fromkeys(region)
        queue = sorted(region)
        for face in queue:
            f = link.triangle(face)
            if previous in {labels[f.vertex(j).index()] for j in range(3)}:
                while face is not None:
                    region.add(face)
                    face = parent[face]
                break
            for j in range(3):
                other = f.adjacentTriangle(j).index()
                if other not in parent:
                    queue.append(other)
                    parent[other] = face
        else:
            raise ValueError("Incoming midpoint missing from the cap link")
    assert (
        sum(
            all(e.simplex().index() in region for e in v.embeddings()) for v in t_points
        )
        == 1
    )
    return link, inclusion, region


def split_centre(tri, names, history, row):
    link, inc, region = daughter_region(tri, names, history, row)
    flags, rim = set(), defaultdict(list)
    for e in link.edges():
        if sum(em.simplex().index() in region for em in e.embeddings()) != 1:
            continue
        a, b = [e.vertex(j).index() for j in (0, 1)]
        rim[a].append(b)
        rim[b].append(a)
        em = e.embedding(0)
        i = em.simplex().index()
        perm = inc.facetPerm(i)
        flags.add((inc.simpImage(i), perm[em.edge()], perm[3]))
    assert set(map(len, rim.values())) == {2}
    seen, queue = set(), [next(iter(rim))]
    for node in queue:
        if node not in seen:
            seen.add(node)
            queue.extend(rim[node])
    assert seen == rim.keys()
    changed = R.Triangulation3(tri)
    tag = f"time{row}"
    blowup(changed, names[tag], flags)
    change = images(tri, changed, {i: [(i, range(4))] for i in range(tri.size())})
    new = {
        key: next(iter(change[v])) for key, v in names.items() if len(change[v]) == 1
    }
    f = next(iter(region))
    daughter = changed.tetrahedron(inc.simpImage(f)).vertex(inc.facetPerm(f)[3]).index()
    new[f"blue{row}"] = daughter
    (new[tag],) = change[names[tag]] - {daughter}
    roles = [f"d{row}", inner_guard(history, row)]
    if row > 1:
        roles.append(f"d{row - 1}")
    assert all(true_edges(changed, daughter, new[role]) for role in roles)
    return changed, new, (len(region), len(flags))


def expose(tri, names, history):
    for row in range(1, len(history) - 1):
        tri, names = bisect_rung(tri, names, row)
    sizes = []
    for row in range(1, len(history) - 1):
        tri, names, cost = split_centre(tri, names, history, row)
        sizes.append(cost)
    red = {names["t"], *(names[f"time{i}"] for i in range(len(history)))}
    assert red_rank(tri, red) == len(history)
    assert not any(
        all(f.vertex(j).index() in red for j in range(3)) for f in tri.triangles()
    )
    for row in range(len(history)):
        assert len(true_edges(tri, names["t"], names[f"time{row}"])) == 2
    assert tri.isValid() and tri.isClosed() and tri.homology().rank() == 0
    return tri, names, sizes


def four_write_cut(tri, names, history):
    """Certify the four marked proper disks and the untouched numerical path."""
    rows = [
        [164, 167, 747, 847, 875, 928, 930, 1043, 1045, 1046],
        [155, 158, 742, 938, 944, 951, 993, 1051, 1055, 1145, 1149, 1152],
        [182, 185, 757, 855, 1069, 1170, 1172, 1285, 1290, 1291],
        [173, 176, 468, 470, 605, 609, 752, 1169, 1295, 1297],
    ]
    assert len(history) == len(rows) and tri.size() == 663
    red = {names["t"], *(names[f"time{i}"] for i in range(len(rows)))}
    path = ["q17", "blue1", "d1", "blue2", "q27"]
    assert [inner_guard(history, j) for j in (1, 2)] == [path[0], path[-1]]
    for a, b in zip(["v", *path], [*path, "v"], strict=True):
        assert len(true_edges(tri, names[a], names[b])) == 1
    seen_points, seen_m_rays = set(), set()
    for i, ids in enumerate(rows):
        faces = [tri.triangle(f) for f in ids]
        points = check_disk(faces, red)
        assert not (seen_points & points) - {("v", names["m"])}
        seen_points.update(points)
        around_m = set()
        edge_uses = Counter()
        for face in faces:
            vertices = {face.vertex(j).index() for j in range(3)}
            assert vertices.isdisjoint(names[k] for k in ["v", *path])
            for j in range(3):
                edge = face.edge(j)
                edge_uses[edge.index()] += 1
                if names["m"] in {edge.vertex(k).index() for k in (0, 1)}:
                    around_m.add(edge.index())
        assert seen_m_rays.isdisjoint(around_m)
        seen_m_rays.update(around_m)
        boundary = {
            edge.index()
            for k in range(i, min(i + 2, len(rows)))
            for edge in true_edges(tri, names["t"], names[f"time{k}"])
        }
        assert {e for e, count in edge_uses.items() if count == 1} == boundary
    return list(map(len, rows))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=2)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--recognise", action="store_true")
    args = parser.parse_args()
    start, labels, rows, _ = construct(
        args.width, args.seed, sites_pivots_jobs=mobile_sites(args.width, args.seed)
    )
    output, labels, sizes = expose(start, labels, rows)
    if (args.width, args.seed) == (2, 1):
        print("Cut disk face counts", four_write_cut(output, labels, rows))
    if args.recognise:
        assert output.isSphere()
    print(
        f"{len(rows)} writes, red rank {len(rows)}, {output.size()} tetrahedra, "
        f"blue daughter areas and split lengths {sizes}"
    )
