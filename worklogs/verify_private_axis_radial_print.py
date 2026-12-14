"""Print through a private Ra edge and read the two resulting numerical ka wings."""

from argparse import ArgumentParser
from collections import defaultdict
from functools import partial

from verify_printed_pair_on_private_radial_pages import (
    gate,
    local_move,
    native_repairs,
    opened,
    points,
    stock,
    true_edges,
    use_page,
    write,
)
from verify_repeated_radial_splices import R, finddisk, fix_duplicate, images, sew_disks


def material(face):
    return [face.vertex(i).index() for i in range(3)]


def side(face, x, y):
    return face.edge(
        next(i for i, v in enumerate(material(face)) if v not in (x, y))
    ).index()


def triangles(tri, materials):
    return [f for f in tri.triangles() if set(material(f)) == materials]


def face_flag(face):
    emb = face.embedding(0)
    return emb.simplex().index(), emb.face()


def replace_k_corner(tri, vertices, disk, site, preferred):
    faces, words = disk
    s, t, u = (vertices[x] for x in (site, "t", "u"))
    numerical_sides = {
        pole: side(tri.triangle(faces[i]), pole, s) for i, pole in [(4, t), (5, u)]
    }
    occupied = {vertices[c] for w in words for c in w}
    corners = defaultdict(dict)
    for face in tri.triangles():
        names = set(material(face))
        for pole, needed in numerical_sides.items():
            if {pole, s} <= names and side(face, pole, s) == needed:
                (p,) = names - {pole, s}
                if p not in occupied:
                    corners[p, side(face, s, p)][pole] = face.index()
    choices = [(p, pair) for (p, _), pair in corners.items() if set(pair) == {t, u}]
    p, pair = min(choices, key=lambda item: item[0] not in preferred)
    vertices["p"] = p
    faces[4:6] = [pair[t], pair[u]]
    words[4:6] = [("t", "p", site), ("p", "u", site)]


def private_print(
    state, site, donor=False, source_age=2, preferred=frozenset(), include_abh=True
):
    tri, v = use_page(state, site)
    if donor:
        target = {v[c] for c in ("v", "m", "a", "tip")}
        (tet,) = [t for t in tri.tetrahedra() if set(points(t)) == target]
        old_count = tri.countVertices()
        tracked = {**v, **{i: i for i in range(old_count)}}
        tracked = local_move(tri, tracked, partial(tri.pachner, tet))
        (new,) = set(range(tri.countVertices())) - {
            tracked[i] for i in range(old_count)
        }
        v = {name: tracked[name] for name in v}
        v["dust"] = new

    faces, words, _ = finddisk(tri, v, site, via_tip=True, include_abh=include_abh)
    k, a, tip = (v[c] for c in ("k", "a", "tip"))
    pages = triangles(tri, {k, a, tip})
    if donor:
        (extra,) = triangles(tri, {v["dust"], a, tip})
        pages.append(extra)
    else:

        def reads_source(face):
            for flag in face.embeddings():
                tet = flag.simplex()
                if v["t"] in points(tet):
                    cap = tet.adjacentTetrahedron(points(tet).index(tip))
                    return cap.description() == f"receipt-{source_age}"
            return False

        pages.sort(key=lambda face: not reads_source(face))
        assert reads_source(pages[0])
    assert len(pages) == 2
    sides = [
        next(i for i, x in enumerate(material(page)) if x not in (a, tip))
        for page in pages
    ]
    assert pages[0].edge(sides[0]) == pages[1].edge(sides[1])
    flags = [face_flag(tri.triangle(f)) for f in faces]
    i, j = face_flag(pages[0])
    first = tri.size()
    old = R.Triangulation3(tri)
    assert tri.move02(pages[0], sides[0], pages[1], sides[1])
    moved = images(old, tri, {i: [(i, range(4))] for i in range(first)})
    v = {name: next(iter(moved[x])) for name, x in v.items()}
    preferred = {next(iter(moved[x])) for x in preferred}
    k, a, tip = (v[c] for c in ("k", "a", "tip"))
    faces = [tri.tetrahedron(t).triangle(f).index() for t, f in flags]
    first_copy = tri.tetrahedron(i).triangle(j)
    ka, kr = side(first_copy, k, a), side(first_copy, k, tip)
    halves = {
        side(face, a, tip): face.index()
        for face in triangles(tri, {k, a, tip})
        if side(face, k, a) == ka and side(face, k, tip) == kr
    }
    assert len(halves) == 2
    for x in ("m", "v"):
        pos = next(i for i, word in enumerate(words) if set(word) == {x, "tip", "a"})
        faces.append(halves[side(tri.triangle(faces[pos]), a, tip)])
        words = [*words, ("tip", "a", "k")]
    assert faces[-1] != faces[-2]
    replace_k_corner(tri, v, (faces, words), site, preferred)
    return (tri, v), (faces, words), first


def ka_readings(tri, a, edge):
    x, y = [edge.vertex(i).index() for i in (0, 1)]
    assert x != y
    rails = set()
    for f in triangles(tri, {a, x, y}):
        if side(f, x, y) == edge.index():
            rails.update((side(f, a, x), side(f, a, y)))
    assert len(rails) == 2
    result = set()
    for tet in tri.tetrahedra():
        if not tet.description().startswith("receipt-"):
            continue
        word = points(tet)
        for p in {x, y}.intersection(word):
            if tet.edge(word.index(a), word.index(p)).index() in rails:
                result.add(int(tet.description()[8:]))
    return result


def verify(width, first_site, source, target, dummy):
    site = lambda i: f"x{i}"
    state = stock([site(i) for i in range(width)])
    state = write(state, site(first_site), 1, True)
    state = write(state, site(source), 2, True)
    state[1]["tip"] = state[1]["tail_" + site(source)]
    tri, v, tips = opened(state, site(target), 3, 1)
    (small,) = [p for p in tips if tri.vertex(p).degree() == 2]
    (v["tip"],) = tips - {small}
    v = local_move(tri, v, partial(tri.move20, tri.vertex(small)))
    for repaired, names in native_repairs(tri, v, 2):
        if gate((repaired, names), site(dummy), True) and not gate(
            (repaired, names), site(dummy), False
        ):
            tri, v = repaired, names
            break
    else:
        raise AssertionError("no tip-based gate for the crossing")
    preferred = (
        {v[n] for n in (site(source), site(source) + "new")} if width > 8 else set()
    )
    (host, v), disk, first = private_print((tri, v), site(dummy), preferred=preferred)
    ends = [i for i, p in enumerate(points(host.tetrahedron(first))) if p == v["k"]]
    assert len(ends) == 2
    host.tetrahedron(first).setDescription("private-arch")
    fresh, w = stock(["D", "don", "E"], 4)
    w["tip"] = w["tail"]
    (fresh, w), donor_disk, _ = private_print((fresh, w), "don", donor=True)
    out = sew_disks((host, v), (fresh, w), disk, donor_disk, -1)
    host_map = images(host, out, {i: [(i, range(4))] for i in range(host.size())})
    k_copies = host_map[v["k"]]
    ordinary = {
        name: next(iter(host_map[j])) for name, j in v.items() if len(host_map[j]) == 1
    }
    ordinary["m0"], ordinary["m1"] = sorted(host_map[v["m"]])
    old_cap = next(t for t in out.tetrahedra() if t.description() == "receipt-0")
    (ordinary["k"],) = k_copies.intersection(points(old_cap))
    (ordinary["private_k"],) = k_copies - {ordinary["k"]}
    while result := fix_duplicate(out, ordinary["v"]):
        out, change, _ = result
        ordinary = {name: change[i] for name, i in ordinary.items()}

    remaining = set(range(width)) - {first_site, source, target, dummy}
    expected_missing = remaining.intersection(
        range(min(target, dummy) + 1, max(target, dummy))
    )
    for tri, v in native_repairs(out, ordinary, 3):
        missing = {i for i in remaining if not gate((tri, v), site(i), False)}
        if missing == expected_missing:
            break
    else:
        raise AssertionError("unexpected set of accessible sites")
    (arch,) = [t for t in tri.tetrahedra() if t.description() == "private-arch"]
    assert ka_readings(tri, v["a"], arch.edge(*ends)) == {3, 4}
    (large,) = true_edges(tri, v["k"], v["t"])
    (little,) = true_edges(tri, v["private_k"], v["t"])
    assert len(true_edges(tri, v["k"], v["u"])) == 1
    for rail in [large, little]:
        directions = {
            em.simplex().vertex(em.vertices()[2]).index() for em in rail.embeddings()
        }
        assert v["p"] in directions
    for k, rail in [(v["k"], large), (v["private_k"], little)]:
        caps = {
            int(em.simplex().description()[8:])
            for em in rail.embeddings()
            if em.simplex().description().startswith("receipt-")
        }
        assert caps == ({0, 1, 2, 3} if k == v["k"] else {4})
    assert tri.isValid() and tri.isClosed() and tri.isSphere()
    return tri.size(), sorted(missing)


if __name__ == "__main__":
    options = ArgumentParser(description=__doc__)
    options.add_argument("--wide", action="store_true")
    wide = options.parse_args().wide
    args = (21, 20, 14, 3, 13) if wide else (8, 6, 4, 2, 3)
    size, missing = verify(*args)
    print(
        f"{size} tetrahedra, registered slots {args[3:5]}, missing ordinary gates {missing}"
    )
