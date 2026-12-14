"""Decode numbered source–target pairs after zero-span insertions and local receiver repairs."""

from argparse import ArgumentParser
from functools import partial

from verify_printed_pair_on_private_radial_pages import (
    local_move,
    native_repairs,
    opened,
    points,
    true_edges,
)
from verify_private_axis_radial_print import face_flag, material
from verify_private_radial_pages import check_suspended_star, stock, use_page, write
from verify_repeated_radial_splices import (
    R,
    blowup,
    finddisk,
    fix_duplicate,
    images,
    link_data,
    recontract,
    sew_disks,
)


def disk(state, site, via_tip, include_abh):
    tri, names = use_page(state, site)
    try:
        return finddisk(tri, names, site, via_tip=via_tip, include_abh=include_abh)
    except ValueError:
        return None


def edge_pattern(tri, v, faces, words):
    index = {}
    pattern = []
    for i, word in zip(faces, words):
        face = tri.triangle(i)
        corners = material(face)
        pattern.append(
            tuple(
                index.setdefault(face.edge(corners.index(v[name])).index(), len(index))
                for name in word
            )
        )
    return pattern


def on_opposite_shores(tri, v, faces, other):
    link, inclusion, labels = link_data(tri, v)
    cut = set()
    for e in link.edges():
        q = e.embedding(0)
        i = q.simplex().index()
        tet = tri.tetrahedron(inclusion.simpImage(i))
        if tet.triangle(inclusion.facetPerm(i)[q.face()]).index() in faces:
            cut.add(e.index())
    inside = {0}
    queue = [0]
    while queue:
        f = link.triangle(queue.pop())
        for j in range(3):
            nxt = f.adjacentTriangle(j).index()
            if nxt not in inside and f.edge(j).index() not in cut:
                inside.add(nxt)
                queue.append(nxt)
    hits = [
        lv.embedding(0).simplex().index() in inside
        for lv in link.vertices()
        if labels[lv.index()] == other
    ]
    return sorted(hits) == [False, True]


def print_on_one_face(host, v, gate):
    faces, words, _ = gate
    pos = next(i for i, w in enumerate(words) if set(w) == {"tip", "v", "a"})
    flags = [face_flag(host.triangle(i)) for i in faces]
    pattern = edge_pattern(host, v, faces, words)
    tri = R.Triangulation3(host)
    f = tri.triangle(faces[pos])
    corner = material(f).index(v["tip"])
    first = tri.size()
    assert tri.move02(f, corner, f, corner)
    change = images(host, tri, {i: [(i, range(4))] for i in range(first)})
    v = {name: next(iter(change[x])) for name, x in v.items()}
    fs = [tri.tetrahedron(i).triangle(j).index() for i, j in flags]
    cap_names = {v[s] for s in ("tip", "v", "a")}
    for face in tri.triangles():
        if set(material(face)) != cap_names:
            continue
        fs[pos] = face.index()
        if edge_pattern(tri, v, fs, words) != pattern:
            continue
        if not all(
            on_opposite_shores(tri, v["tip"], fs, x) for x in (v["tip"], v["k"])
        ):
            continue
        ends = [
            i for i, x in enumerate(points(tri.tetrahedron(first))) if x == v["tip"]
        ]
        assert len(ends) == 2
        return (tri, v), (fs, words), (first, ends)
    return None


def split_guard(tri, v, direction):
    link, inclusion, _ = link_data(tri, v["a"])
    cut = set()
    for flag in link.vertex(direction).embeddings():
        q = flag.simplex().edge(flag.vertex()).embedding(0)
        i = q.simplex().index()
        p = inclusion.facetPerm(i)
        cut.add((inclusion.simpImage(i), p[q.edge()], p[3]))
    new = R.Triangulation3(tri)
    blowup(new, v["a"], cut)
    mapping = images(tri, new, {i: [(i, range(4))] for i in range(tri.size())})
    names = {n: next(iter(mapping[x])) for n, x in v.items() if len(mapping[x]) == 1}
    names["a0"], names["a1"] = sorted(mapping[v["a"]])
    return new, names


def guard_disk(tri, v):
    centres = {v["a0"], v["a1"]}
    link, inclusion, lab = link_data(tri, v["v"])
    stars = [
        {
            f.index()
            for f in link.triangles()
            if c in {lab[f.vertex(j).index()] for j in range(3)}
        }
        for c in centres
    ]
    region = stars[0] | stars[1]
    eds = [
        {link.triangle(i).edge(j).index() for i in fs for j in range(3)} for fs in stars
    ]
    pts = [
        {link.triangle(i).vertex(j).index() for i in fs for j in range(3)}
        for fs in stars
    ]
    if len(eds[0] & eds[1]) != 1:
        return None
    if len(pts[0] & pts[1]) != 2:
        # A third common direction can pinch the boundary at a point. Close
        # a complementary singleton only if the augmented region is a disk.
        holes = [
            f.index()
            for f in link.triangles()
            if f.index() not in region
            and all(f.adjacentTriangle(j).index() in region for j in range(3))
        ]
        if len(holes) != 1:
            return None
        region.add(holes[0])
    face_keys = set()
    edge_keys = {}
    boundary = {}
    for i in region:
        f = link.triangle(i)
        key = frozenset(lab[f.vertex(j).index()] for j in range(3))
        if len(key) != 3 or key in face_keys or centres <= key:
            return None
        face_keys.add(key)
        for j in range(3):
            x, y = [lab[f.vertex(h).index()] for h in range(3) if h != j]
            side = frozenset([x, y])
            eid = f.edge(j).index()
            if edge_keys.setdefault(side, eid) != eid:
                return None
            if f.adjacentTriangle(j).index() not in region:
                boundary.setdefault(x, []).append(y)
                boundary.setdefault(y, []).append(x)
    if (
        not boundary
        or centres & boundary.keys()
        or any(len(n) != 2 for n in boundary.values())
    ):
        return None
    reached = {next(iter(boundary))}
    pending = list(reached)
    while pending:
        for y in boundary[pending.pop()]:
            if y not in reached:
                reached.add(y)
                pending.append(y)
    if reached != boundary.keys():
        return None
    # The connected union of stars is a subsurface of a sphere with one
    # boundary circle. Check its Euler characteristic in its material chart.
    if len(set.union(*(set(f) for f in face_keys))) - len(edge_keys) + len(region) != 1:
        return None
    return {inclusion.simpImage(i) for i in region}


def repair_guard(tri, v):
    _, _, labels = link_data(tri, v["a"])
    for direction, end in labels.items():
        if end != v["v"]:
            continue
        mesh, names = split_guard(tri, v, direction)
        while dup := fix_duplicate(mesh, names["v"]):
            mesh, change, _ = dup
            names = {n: change[x] for n, x in names.items()}
        centres = {names["a0"], names["a1"]}
        for face in mesh.triangles():
            p = set(material(face))
            if not {names["u"], names["v"]} <= p or not p & centres:
                continue
            other = R.Triangulation3(mesh)
            target = other.triangle(face.index())
            next_names = local_move(other, names, partial(other.pachner, target))
            if next_names is None:
                continue
            region = guard_disk(other, next_names)
            if not region:
                continue
            other, change, _ = recontract(
                other,
                next_names["v"],
                None,
                next_names["a0"],
                next_names["a1"],
                region=region,
            )
            next_names = {n: change[x] for n, x in next_names.items()}
            next_names["a"] = next_names["a0"]
            (edge,) = true_edges(other, next_names["rx"], next_names["ry"])
            tet = next(
                (
                    p.simplex()
                    for p in edge.embeddings()
                    if next_names["v"] not in points(p.simplex())
                ),
                None,
            )
            if tet is not None:
                a, b = [points(tet).index(next_names[n]) for n in ("rx", "ry")]
                tet.setDescription(f"pair {a} {b}")
                yield from native_repairs(other, next_names, 3)


def candidates(state, source, target, dummy, age, include_abh, source_sign):
    state = write(
        state, source, age, True, include_abh=include_abh, bank_sign=source_sign
    )
    state[1]["tip"] = state[1]["tail_" + source]
    for sign in [1, -1]:
        tri, v, tips = opened(state, target, age + 1, sign, include_abh=include_abh)
        small = [i for i in tips if tri.vertex(i).degree() == 2]
        if len(small) == 1:
            break
    else:
        return
    (v["tip"],) = tips - set(small)
    v = local_move(tri, v, partial(tri.move20, tri.vertex(small[0])))
    for mesh, names in native_repairs(tri, v, 2):
        cap = disk((mesh, names), dummy, True, include_abh)
        if not cap:
            continue
        printed = print_on_one_face(mesh, use_page((mesh, names), dummy)[1], cap)
        if not printed:
            continue
        host, first_disk, (i, ends) = printed
        fresh = use_page(stock(["D", "don", "E"], age + 2), "don")
        fresh[1]["tip"] = fresh[1]["tail"]
        second_disk = finddisk(*fresh, "don", via_tip=True, include_abh=include_abh)
        alternatives = []
        for sign in [-1, 1]:
            sewn = sew_disks(host, fresh, first_disk, second_disk, sign)
            change = images(
                host[0], sewn, {j: [(j, range(4))] for j in range(host[0].size())}
            )
            names = {
                n: next(iter(change[x]))
                for n, x in host[1].items()
                if len(change[x]) == 1
            }
            names["m0"], names["m1"] = sorted(change[host[1]["m"]])
            names["rx"], names["ry"] = [
                sewn.tetrahedron(i).vertex(j).index() for j in ends
            ]
            assert names["rx"] != names["ry"]
            caps = [set(material(f)) for f in sewn.triangles()]
            two_banks = all(
                {names[m], names["v"], names["a"]} in caps for m in ("m0", "m1")
            )
            alternatives.append((not two_banks, sewn, names))
        for _, sewn, names in sorted(alternatives, key=lambda entry: entry[0]):
            yield from repair_guard(sewn, names)


def finite_marked_copy(tri):
    marked = R.Triangulation3(tri)
    for tet in marked.tetrahedra():
        tag = tet.description()
        if tag.startswith("receipt-"):
            age = int(tag.removeprefix("receipt-"))
            if age < 2:
                role = ("origin", "last")[age]
            else:
                role = ("source", "target", "return")[(age - 2) % 3]
            tet.setDescription(role)
        elif not tag.startswith("pair "):
            tet.setDescription("")
    return marked


def decode(marked, k, t, a):
    """Read source ranks in target order using only finite marks and three vertices."""
    (clock,) = true_edges(marked, k, t)
    roles = {"origin", "last", "source", "target", "return"}
    caps = [e.simplex() for e in clock.embeddings() if e.simplex().description() in roles]
    (origin,) = (i for i, cap in enumerate(caps) if cap.description() == "origin")
    caps = caps[origin + 1 :] + caps[:origin]
    if caps[0].description() == "last":
        caps.reverse()
    assert [cap.description() for cap in caps].count("last") == 1
    assert caps[-1].description() == "last"
    n = sum(cap.description() == "source" for cap in caps)
    assert [cap.description() for cap in caps] == ["target", "return"] * n + ["source"] * n + ["last"]

    ends = {"target": [], "source": []}
    for cap in caps:
        role = cap.description()
        if role in ends:
            (opposite,) = (i for i, end in enumerate(points(cap)) if end not in {k, t, a})
            wing = cap.adjacentTetrahedron(opposite)
            tip = wing.vertex(cap.adjacentGluing(opposite)[opposite]).index()
            ends[role].append(tip)
    assert len(set(ends["target"] + ends["source"])) == 2 * n
    partner = {}
    for tet in marked.tetrahedra():
        if tet.description().startswith("pair "):
            _, i, j = tet.description().split()
            edge = tet.edge(int(i), int(j))
            x, y = (edge.vertex(h).index() for h in (0, 1))
            assert x != y and x not in partner and y not in partner
            partner[x], partner[y] = y, x
    assert set(partner) == set(ends["target"] + ends["source"])
    rank = {tip: i for i, tip in enumerate(ends["source"])}
    return [rank[partner[tip]] for tip in ends["target"]]


def verify(permutation):
    d = len(permutation)
    assert sorted(permutation) == list(range(d))
    width = 3 * d + 4
    jobs = [(2 * d + 2 + s, 2 * i + 1, 2 * i + 2) for i, s in enumerate(permutation)]
    sites = [f"x{i}" for i in range(width)]
    state = write(stock(sites), sites[-1], 1, True)
    active = {j for job in jobs for j in job}
    for i, job in enumerate(jobs):
        active.difference_update(job)
        age = 2 + 3 * i
        chosen = None
        for source_sign in (-1, 1):
            for candidate in candidates(
                state, *(sites[j] for j in job), age, i == 0, source_sign
            ):
                if all(disk(candidate, sites[j], False, False) for j in active):
                    chosen = candidate
                    break
            if chosen:
                break
        if chosen is None:
            raise ValueError(f"no working chart for job {job} in this replay")
        state = chosen
        check_suspended_star(state, active)
        visited = permutation[: i + 1]
        rank = {site: j for j, site in enumerate(sorted(visited))}
        marked = finite_marked_copy(state[0])
        assert decode(marked, *(state[1][p] for p in "kta")) == [rank[site] for site in visited]
        print(f"{i + 1} retained pairs, {state[0].size()} tetrahedra")
    return state[0]


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--permutation", nargs="+", type=int, default=[2, 3, 4, 0, 1])
    verify(parser.parse_args().permutation)
