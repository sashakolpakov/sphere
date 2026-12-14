"""Discharge one earlier numerical identification through its true ray in a second sphere join."""

from argparse import ArgumentParser
from collections import defaultdict
from functools import partial
from itertools import accumulate, pairwise, product

from verify_compressed_radial_scar import rotation
from verify_native_permutation_path_fillings import cap, ends, face_flag
from verify_printed_pair_on_private_radial_pages import local_move, true_edges
from verify_private_axis_radial_print import material
from verify_repeated_radial_splices import R, bisect_map, cycle, glue, images, link_data


def incident_faces(tri, names, word):
    vertices = {names[k] for k in word}
    return [face.index() for face in tri.triangles() if set(material(face)) == vertices]


def chart(n, roots):
    rim = [f"q{i}" for i in range(n)]
    tips = {(i + 1) % n for i in roots}
    triangles = [(rim[i - 1], rim[i], rim[(i + 1) % n]) for i in sorted(tips)]
    for a, b in cycle(roots):
        gap = (b - a) % n
        assert gap >= 3
        wing = [rim[(a + j) % n] for j in range(gap + 1) if (a + j) % n not in tips]
        triangles.extend((wing[0], x, y) for x, y in pairwise(wing[1:]))
    a, b, c, d = (rim[i] for i in roots)
    triangles.extend(((a, b, c), (a, c, d)))
    tri, names = sphere_chart(rim, triangles)
    assert tri.size() == 6 * n - 4
    return tri, names, triangles


def sphere_chart(rim, triangles):
    cells = [p + e for p in zip("mvuk", "vukt") for e in cycle(rim)]
    cells.extend((p, *f) for p in ("m", "t") for f in triangles)
    tri = R.Triangulation3()
    words, faces = {}, defaultdict(list)
    for word in cells:
        i = tri.newTetrahedron().index()
        words[i] = (0, word)
        for j in range(4):
            faces[frozenset(word[:j] + word[j + 1 :])].append((i, j))
    for first, second in faces.values():
        glue(tri, words, first, second)
    names = {
        x: tri.tetrahedron(i).vertex(j).index()
        for i, (_, w) in words.items()
        for j, x in enumerate(w)
    }
    assert tri.isSphere()
    return tri, names


def carry(before, after, names):
    change = images(before, after, {i: [(i, range(4))] for i in range(before.size())})
    assert all(len(change[v]) == 1 for v in names.values())
    return {name: next(iter(change[v])) for name, v in names.items()}


def prepare_ear(tri, names, word):
    (face,) = incident_faces(tri, names, word)
    result = local_move(tri, names, partial(tri.pachner, tri.triangle(face)))
    assert result is not None
    return result


def shores(tri, names, site, face_id=None):
    word = tuple(names[z] for z in ("m", "t", site))
    if face_id is None:
        (face_id,) = incident_faces(tri, names, ("m", "t", site))
    sides = {}
    for emb in tri.triangle(face_id).embeddings():
        tet, facet = emb.simplex(), emb.face()
        p = tuple(
            next(j for j in range(4) if j != facet and tet.vertex(j).index() == v)
            for v in word
        ) + (facet,)
        sides[tet.orientation() * R.Perm4(*p).sign()] = (tet.index(), p)
    assert set(sides) == {-1, 1}
    return sides


def switch_ears(tri, names, x, y, *, search_faces=(None, None)):
    left, right = (
        shores(tri, names, site, face_id)
        for site, face_id in zip((x, y), search_faces, strict=True)
    )
    for sign in (-1, 1):
        changed = R.Triangulation3(tri)
        for sides in (left, right):
            i, p = sides[1]
            changed.tetrahedron(i).unjoin(p[3])
        for j in (-1, 1):
            i, p = left[j]
            k, r = right[sign * j]
            changed.tetrahedron(i).join(
                p[3],
                changed.tetrahedron(k),
                R.Perm4(*(r[p.index(h)] for h in range(4))),
            )
        if changed.isOrientable():
            break
    assert changed.isValid() and changed.countBoundaryComponents() == 2
    labels = carry(tri, changed, names)
    # Follow the surgery edge through a participating tetrahedron. Other
    # true edges can have the same material endpoints as this one.
    i, p = left[1]
    axis = changed.tetrahedron(i).edge(p[0], p[1])
    assert {axis.vertex(j).index() for j in range(2)} == {labels["m"], labels["t"]}
    out, transport, mid = bisect_map(changed, axis)
    labels = {k: transport[v] for k, v in labels.items()}
    labels["middle"] = mid
    return out, labels


def cap_word(tri, names, pole, word):
    candidates = []
    for a, b in cycle(word):
        roles = (pole, a, b)
        candidates.append(
            [
                face_flag(tri, f, tuple(names[k] for k in roles))
                for f in incident_faces(tri, names, roles)
            ]
        )
    for flags in product(*candidates):
        face_ids = {tri.tetrahedron(i).triangle(j).index() for i, j, _ in flags}
        if len(face_ids) != len(flags) or len({ends(tri, f)[0] for f in flags}) != len(
            flags
        ):
            continue
        if all(ends(tri, f)[1] == ends(tri, g)[0] for f, g in cycle(flags)):
            out = R.Triangulation3(tri)
            cap(out, flags, False, False)
            return out, carry(tri, out, names)
    raise AssertionError(f"No embedded true cycle for {pole}, {word}")


def partition(word):
    return {
        frozenset(i for i, v in enumerate(word) if v == x)
        for x in set(word)
        if word.count(x) > 1
    }


def check_numerical_rail(tri, names, n, pairs, latest):
    (rail,) = true_edges(tri, names["m"], names["v"])
    corners, rays = rotation(rail), []
    assert len(corners) == n
    for emb in rail.embeddings():
        tet, p = emb.simplex(), emb.vertices()
        m = p[0] if tet.vertex(p[0]).index() == names["m"] else p[1]
        rays.append(tet.edge(m, p[2]).index())
    word = [names[f"q{i}"] for i in range(n)]
    for direction in (1, -1):
        for first in range(n):
            clock = [(first + direction * i) % n for i in range(n)]
            if [corners[j] for j in clock] == word:
                assert partition([corners[j] for j in clock]) == set(
                    map(frozenset, pairs)
                )
                assert partition([rays[j] for j in clock]) == {frozenset(latest)}
                return
    raise AssertionError("The numerical edge lost the original cyclic slot order")


def residual_disks(tri, names):
    link, _, labels = link_data(tri, names["m"])
    (hub,) = [j for j, v in labels.items() if v == names["v"]]
    residual = R.Triangulation2()
    copies = {}
    for t in link.triangles():
        if hub not in {t.vertex(i).index() for i in range(3)}:
            copies[t.index()] = residual.newTriangle()
    for i, copy in copies.items():
        old = link.triangle(i)
        for j in range(3):
            neighbour = old.adjacentTriangle(j)
            if neighbour.index() in copies and copy.adjacentTriangle(j) is None:
                copy.join(j, copies[neighbour.index()], old.adjacentGluing(j))
    components = residual.triangulateComponents()
    assert len(components) == 2 and all(
        piece.isValid()
        and piece.isOrientable()
        and piece.eulerChar() == 1
        and piece.countBoundaryComponents() == 1
        for piece in components
    )
    return sorted(piece.size() for piece in components)


def check_clean_top(tri, names, remaining):
    by_vertices = defaultdict(list)
    for tet in tri.tetrahedra():
        by_vertices[frozenset(tet.vertex(j).index() for j in range(4))].append(tet)
    by_sides = defaultdict(list)
    for f in remaining:
        word = tuple(names[z] for z in ("t", *f))
        (tet,) = by_vertices[frozenset(word)]
        for j, root in enumerate(f):
            edge = frozenset(f[:j] + f[j + 1 :])
            idx = next(k for k in range(4) if tet.vertex(k).index() == names[root])
            by_sides[edge].append(tet.triangle(idx).index())
    assert all(len(flags) <= 2 and len(set(flags)) == 1 for flags in by_sides.values())


def verify(n, roots):
    tri, names, remaining = chart(n, roots)

    def q(i):
        return f"q{i % n}"

    a, b, c, d = roots
    pairs = []
    for x, y, path in (
        (a, c, (q(a), q(c))),
        (b, d, (q(b), q(c), q(a + 1), q(a), q(d))),
    ):
        for z in (x, y):
            ear = (q(z), q(z + 1), q(z + 2))
            names = prepare_ear(tri, names, ear)
            remaining.remove(ear)
        tri, names = switch_ears(tri, names, q(x + 1), q(y + 1))
        tri, names = cap_word(tri, names, "m", ("middle", *path))
        tri, names = cap_word(tri, names, "t", ("middle", q(x + 1)))
        pairs.append(((x + 1) % n, (y + 1) % n))
        assert tri.isValid() and tri.isClosed()
        compact = R.Triangulation3(tri)
        compact.simplify()
        assert compact.isSphere()
        check_numerical_rail(tri, names, n, pairs, pairs[-1])
        check_clean_top(tri, names, remaining)
        pieces = residual_disks(tri, names)
        print(
            f"joined {pairs[-1]}, m-slope length {len(path) + 1}, {tri.size()} tetrahedra, "
            f"complementary link disks {pieces}"
        )
    assert tri.size() == 6 * n + 90


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--gaps", type=int, nargs=4, default=(3, 3, 3, 3), metavar="GAP"
    )
    args = parser.parse_args()
    assert all(gap >= 3 for gap in args.gaps)
    roots = tuple(accumulate(args.gaps[:3], initial=0))
    verify(sum(args.gaps), roots)
