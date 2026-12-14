"""Print a chronological path on the actual paired rear numerical materials."""

from functools import partial
from itertools import pairwise

from verify_crossed_ear_portal import carry, incident_faces
from verify_mirrored_ear_unlink import confirm_disk, face_index
from verify_on_demand_guarded_ear_wedges import construct, private_site
from verify_paired_tip_eight_cycle import split_pair
from verify_printed_pair_on_private_radial_pages import local_move, true_edges
from verify_repeated_radial_splices import R, bisect_map, blowup, images, link_data
from verify_split_guard_ear_sequence import rail


def exterior_print(tri, names, slot, row, count):
    left, _, right = private_site(slot)
    e, f, h = f"q{slot}", f"q{(slot + 1) % count}", f"h{row}"
    moves = [
        (("v", left, right), (h, "u")),
        (("u", left, right), (h, "m")),
        (("m", "u", left), (h, e)),
        (("m", "u", e), (h, f)),
        (("u", e, f), (h, "k")),
    ]
    for triangle, corners in moves:
        (face,) = (
            tri.triangle(i)
            for i in incident_faces(tri, names, triangle)
            if {
                em.simplex().vertex(em.face()).index()
                for em in tri.triangle(i).embeddings()
            }
            == {names[a] for a in corners}
        )
        names = local_move(tri, names, partial(tri.pachner, face))
        assert names is not None
    return names


def split_cap(tri, names, row, old):
    tag = f"centre{row}"
    link, inclusion, material = link_data(tri, names[tag])
    breaks = {names[old], names[f"h{row}"]}
    cut = set()
    for edge in link.edges():
        ends = {material[edge.vertex(j).index()] for j in (0, 1)}
        if names["m"] in ends and ends & breaks:
            em = edge.embedding(0)
            i = em.simplex().index()
            p = inclusion.facetPerm(i)
            cut.add((inclusion.simpImage(i), p[em.edge()], p[3]))
    assert len(cut) == 4
    out = R.Triangulation3(tri)
    first = blowup(out, names[tag], cut)
    moved = images(tri, out, {i: [(i, range(4))] for i in range(tri.size())})
    labels = {k: next(iter(moved[v])) for k, v in names.items() if k != tag}
    cell = out.tetrahedron(first)
    for j in (0, 1):
        labels[f"cap{row}.{j}"] = cell.vertex(j).index()
    assert cell.edge(0, 1).degree() == 4
    out, moved, mid = bisect_map(out, cell.edge(0, 1))
    labels = {k: moved[v] for k, v in labels.items()}
    labels[f"d{row}"] = mid
    assert out.size() == tri.size() + 8
    return out, labels


def rectangle(tri, names, pair, row):
    groups = [private_site(s)[::2] for s in pair]
    guards = {g for group in groups for g in group}
    sides = list(groups)
    for _ in range(2):
        faces = incident_faces(tri, names, ("m", f"h{row}", f"front{row}"))
        face = tri.triangle(faces[0])
        corners = {em.simplex().vertex(em.face()).index() for em in face.embeddings()}
        crossed = [g for g in guards if names[g] in corners]
        assert len(crossed) == 2 and all(set(group) & set(crossed) for group in groups)
        names = local_move(tri, names, partial(tri.pachner, face))
        assert names is not None
        sides.append(crossed)
    return names, sides


def check_rectangle(tri, names, row, sides):
    one = face_index(tri)
    faces = [one(names[f"h{row}"], names[a], names[b]) for a, b in sides]
    confirm_disk(tri, faces, {names[g] for pair in sides for g in pair})


def lookups(tri, names, row, sides, moves):
    if not moves:
        yield tri, names
        return
    x, y, a, b = moves[0]
    for edge in true_edges(tri, names[x], names[y]):
        around = [
            em.simplex().vertex(em.vertices()[2]).index() for em in edge.embeddings()
        ]
        for i, first in enumerate(around):
            if first != names[a]:
                continue
            for j, second in enumerate(around):
                if second != names[b]:
                    continue
                out = R.Triangulation3(tri)
                if out.move02(out.edge(edge.index()), i, j):
                    labels = carry(tri, out, names)
                    try:
                        check_rectangle(out, labels, row, sides)
                    except AssertionError:
                        continue
                    yield from lookups(out, labels, row, sides, moves[1:])


def print_contact(tri, names, row, pair, sides, successor):
    h, front, back = f"h{row}", f"front{row}", f"back{row}"
    d = f"d{row + successor}"
    for slot in pair:
        for guard in private_site(slot)[::2]:
            if successor:
                moves = [("m", front, d, guard)]
            else:
                moves = [("m", h, d, guard), ("m", guard, d, front)]
            moves.append((guard, front, d, back))
            result = next(lookups(tri, names, row, sides, moves), None)
            if result is not None:
                out, labels = result
                assert len(true_edges(out, labels[d], labels[back])) == 1
                return result
    raise AssertionError(f"No chronological contact to {back} from {d}")


def red_rank(tri, vertices):
    edges = {
        e.index(): (e.vertex(0).index(), e.vertex(1).index())
        for e in tri.edges()
        if all(e.vertex(j).index() in vertices for j in (0, 1))
    }
    reached = {next(iter(vertices))}
    while True:
        following = reached | {
            v for ends in edges.values() if reached.intersection(ends) for v in ends
        }
        if following == reached:
            break
        reached = following
    assert reached == vertices
    columns = {e: j for j, e in enumerate(edges)}
    basis = {}
    for face in tri.triangles():
        if not all(face.vertex(i).index() in vertices for i in range(3)):
            continue
        chain = 0
        for i in range(3):
            chain ^= 1 << columns[face.edge(i).index()]
        while chain:
            pivot = chain.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = chain
                break
            chain ^= basis[pivot]
    return len(edges) - len(vertices) + 1 - len(basis)


def ranks(tri, names, nrows):
    caps = {names["m"], *(names[f"cap{i}.{j}"] for i in range(nrows) for j in (0, 1))}
    return tuple(
        red_rank(tri, caps | extra)
        for extra in (
            set(),
            {names[f"d{i}"] for i in range(nrows)},
            {names[f"h{i}"] for i in range(nrows)},
        )
    )


def check():
    tri, names, jobs, _, _ = construct([2, 0, 1], [1, 2, 0])
    base = tri.size()
    rows = len(jobs)
    for row, pair in enumerate(jobs):
        for slot in pair:
            names = exterior_print(tri, names, slot, row, 2 * rows)
    for row in range(rows):
        if row:
            old = private_site(jobs[row - 1][0])[1]
        else:
            old = next(
                k
                for k, v in names.items()
                if k.startswith("q") and true_edges(tri, names["centre0"], v)
            )
        tri, names = split_cap(tri, names, row, old)
    for row, pair in enumerate(jobs):
        tri, names = split_pair(tri, names, pair, row)
    rectangles = []
    for row, pair in enumerate(jobs):
        names, sides = rectangle(tri, names, pair, row)
        rectangles.append(sides)
    before_ranks = ranks(tri, names, rows)
    assert before_ranks == (2 * rows, rows, 3 * rows)
    print(f"Before clock, red first Betti numbers {before_ranks}")
    before_clock = tri.size()
    for row, pair in enumerate(jobs):
        tri, names = print_contact(tri, names, row, pair, rectangles[row], False)
        if row + 1 < rows:
            tri, names = print_contact(tri, names, row, pair, rectangles[row], True)
    assert tri.size() - before_clock == 10 * rows - 4
    clock = [names[tag] for i in range(rows) for tag in (f"d{i}", f"back{i}")]
    assert len(set(clock)) == len(clock)
    assert all(len(true_edges(tri, a, b)) == 1 for a, b in pairwise(clock))
    for row, sides in enumerate(rectangles):
        check_rectangle(tri, names, row, sides)
    rim, _ = rail(tri, names, "rear_mid", "v")
    remote, _ = rail(tri, names, "u", "k")
    assert all(
        rim.count(names[f"back{i}"]) == remote.count(names[f"h{i}"]) == 2
        for i in range(rows)
    )
    assert tri.isValid() and tri.isClosed() and tri.isSphere()
    print(
        f"{rows} contacts, {len(clock) - 1} clock edges, {base} to {tri.size()} tetrahedra"
    )
    after_ranks = ranks(tri, names, rows)
    assert after_ranks == (2 * rows, rows, 4 * rows)
    assert tri.size() - base == 38 * rows - 4
    print(f"After clock, red first Betti numbers {after_ranks}")


if __name__ == "__main__":
    check()
