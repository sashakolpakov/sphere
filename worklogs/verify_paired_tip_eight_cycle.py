"""Split two numerical shores and check the ear triangle's actual linking."""

from collections import defaultdict

from verify_mirrored_clock_disks import cochain
from verify_mirrored_ear_unlink import confirm_disk, face_index
from verify_on_demand_guarded_ear_wedges import construct, private_site
from verify_printed_pair_on_private_radial_pages import true_edges
from verify_repeated_radial_splices import R, blowup, images, link_data


def split_pair(tri, names, pair, row):
    tags = [private_site(s)[1] for s in pair]
    tip = names[tags[0]]
    assert tip == names[tags[1]]
    link, inclusion, labels = link_data(tri, tip)
    guards = {names[g] for s in pair for g in private_site(s)[::2]}
    turns = {names["front_mid"], names[f"h{row}"]}
    edges = set()
    neighbours = defaultdict(list)
    cut = set()
    for edge in link.edges():
        a, b = (edge.vertex(j).index() for j in (0, 1))
        colours = {labels[a], labels[b]}
        if not (colours & guards and colours & turns):
            continue
        edges.add(edge.index())
        neighbours[a].append(b)
        neighbours[b].append(a)
        em = edge.embedding(0)
        i = em.simplex().index()
        p = inclusion.facetPerm(i)
        cut.add((inclusion.simpImage(i), p[em.edge()], p[3]))

    start = next(iter(neighbours))
    pending = [start]
    seen = set()
    while pending:
        v = pending.pop()
        if v not in seen:
            seen.add(v)
            pending.extend(neighbours[v])
    assert len(edges) == len(seen) == len(cut) == 8
    assert all(len(v) == 2 for v in neighbours.values())

    side = {0}
    pending = [0]
    while pending:
        face = link.triangle(pending.pop())
        for j in range(3):
            if face.edge(j).index() in edges:
                continue
            other = face.adjacentTriangle(j).index()
            if other not in side:
                side.add(other)
                pending.append(other)
    interior = []
    for shore in (side, set(range(link.size())) - side):
        interior.append(
            {
                labels[link.triangle(i).vertex(j).index()]
                for i in shore
                for j in range(3)
                if link.triangle(i).vertex(j).index() not in seen
            }
        )
    front, back = sorted(interior, key=lambda s: names["m"] not in s)
    assert names["m"] in front and names["m"] not in back
    assert {names["rear_mid"], names["v"]} <= back
    assert not {names["rear_mid"], names["v"]} & front
    assert not {v for k, v in names.items() if k.startswith("centre")} & back

    out = R.Triangulation3(tri)
    blowup(out, tip, cut)
    moved = images(tri, out, {i: [(i, range(4))] for i in range(tri.size())})
    result = {k: next(iter(moved[v])) for k, v in names.items() if v != tip}
    (front,) = (v for v in moved[tip] if true_edges(out, v, result["m"]))
    (back,) = moved[tip] - {front}
    assert len(true_edges(out, back, result["rear_mid"])) == 2
    result[f"front{row}"], result[f"back{row}"] = front, back
    for tag in tags:
        result[tag] = back
    return out, result


def verify(wedges):
    tri, names, schedule, _, _ = construct([2, 0, 1], [1, 2, 0], wedges=wedges)
    for row, pair in enumerate(schedule):
        tri, names = split_pair(tri, names, pair, row)

    one = face_index(tri)
    count = 0
    for row, pair in enumerate(schedule):
        front, back, v = names[f"front{row}"], names[f"back{row}"], names["v"]
        meridian = cochain(tri, {back, names["rear_mid"]})
        for slot in pair:
            l, _, r = (names[tag] for tag in private_site(slot))
            faces = [
                one(v, l, r),
                one(v, l, back),
                one(v, back, r),
                one(l, back, front),
                one(r, back, front),
            ]
            confirm_disk(tri, faces, {l, front, r})
            boundary = []
            for a, b in ((l, front), (front, r), (r, l)):
                (e,) = true_edges(tri, a, b)
                boundary.append(e.index())
            assert sum(e in meridian for e in boundary) % 2 == 1
            count += 1
    assert tri.isSphere()
    return count


if __name__ == "__main__":
    for use_wedges in (False, True):
        print(f"wedges={use_wedges} linked_site_disks={verify(use_wedges)}")
