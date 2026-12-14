"""Read an arbitrary permutation on one original sphere edge after binary radix passes."""

from argparse import ArgumentParser
from functools import partial
from random import Random

from verify_compressed_radial_scar import rotation
from verify_crossed_ear_portal import incident_faces, sphere_chart, switch_ears
from verify_mirrored_ear_unlink import q, true_edges
from verify_renewed_axis_original_ears import same_cycle, slit_face
from verify_repeated_radial_splices import R, bisect_map, cycle
from verify_shaved_epoch_disks import vertices
from verify_split_guard_ear_sequence import local_move, routes_with_pole
from verify_twisted_rear_ear_transversals import fill


def site(i):
    return tuple(q(3 * i + d) for d in range(3))


def radix_classes(permutation):
    """Yield increasing source/destination pairs for the two stable classes of each bit."""
    current = list(range(len(permutation)))
    for bit in range((len(permutation) - 1).bit_length()):
        classes = [
            [
                i
                for i, label in enumerate(current)
                if (permutation[label] >> bit) & 1 == digit
            ]
            for digit in (0, 1)
        ]
        following = [current[i] for group in classes for i in group]
        destination = {label: i for i, label in enumerate(following)}
        yield [[(i, destination[current[i]]) for i in group] for group in classes]
        current = following
    assert [permutation[k] for k in current] == list(range(len(permutation)))


def wedge_face(tri, names, side, opposite):
    wanted = {names[z] for z in opposite}
    (face,) = (
        tri.triangle(i)
        for i in incident_faces(tri, names, side)
        if {
            em.simplex().vertex(em.face()).index()
            for em in tri.triangle(i).embeddings()
        }
        == wanted
    )
    return face


def flip(tri, names, side, opposite):
    face = wedge_face(tri, names, side, opposite)
    carried = local_move(tri, names, partial(tri.pachner, face))
    assert carried is not None
    return carried


def new_target(tri, names, frontier, station):
    a, tip, b = site(station)
    assert (
        tip not in frontier and frontier[(frontier.index(a) + 1) % len(frontier)] == b
    )
    corners = {names[z] for z in (a, b, "old", "outside")}
    (tet,) = (t for t in tri.tetrahedra() if set(vertices(t, 3)) == corners)
    image = local_move(
        tri, {i: i for i in range(tri.countVertices())}, partial(tri.pachner, tet)
    )
    assert image is not None
    (new,) = set(range(tri.countVertices())) - set(image.values())
    names = {tag: image[v] for tag, v in names.items()}
    names[tip] = new
    frontier.insert(frontier.index(b), tip)
    return names


def split_axis(tri, names, left, right, mid):
    for tet in tri.tetrahedra():
        tet.setDescription("")
    (edge,) = true_edges(tri, names[left], names[right])
    tri, image, v = bisect_map(tri, edge)
    names = {tag: image[k] for tag, k in names.items()}
    names[mid] = v
    return tri, names


def recognise(tri):
    compact = R.Triangulation3(tri)
    compact.simplify()
    assert compact.isSphere()


def monotone_batch(tri, names, frontier, width, jobs, *, fresh, check_each):
    if not jobs:
        return tri, names
    first = [a for a, _ in jobs]
    second = [b for _, b in jobs]
    assert first == sorted(set(first)) and second == sorted(set(second))
    size = tri.size()
    if fresh:
        for destination in second:
            names = new_target(tri, names, frontier, destination)

    degree = len(frontier)
    # old--reserve is left untouched until the spent source positions are removed.
    for left, right, middle in (
        ("old", "outside", "reserve"),
        ("reserve", "outside", "m"),
        ("m", "outside", "t"),
    ):
        tri, names = split_axis(tri, names, left, right, middle)

    for station in (*first, *second):
        a, tip, b = site(station)
        names = flip(tri, names, ("m", "t", tip), (a, b))
        names = flip(tri, names, (a, tip, b), ("m", "t"))

    for i, (source, destination) in enumerate(jobs):
        a, x, _ = site(source)
        b, y, _ = site(destination)
        slits = [slit_face(tri, names, tip) for tip in (x, y)]
        tri, names = switch_ears(tri, names, x, y, search_faces=slits)
        front = next(routes_with_pole(tri, names, "m", ("middle", x)))
        names, _ = fill(tri, names, front, False)
        pivot, _, _ = site(3 * width + len(jobs) - 1 - i)
        (rear,) = routes_with_pole(
            tri, names, "t", ("middle", a, "outside", pivot, "m", b)
        )
        names, _ = fill(tri, names, rear, True)
        assert tri.isValid() and tri.isClosed() and tri.isOrientable()
        if check_each:
            recognise(tri)

    for source in first:
        a, tip, b = site(source)
        names = flip(tri, names, ("old", "reserve", tip), (a, b))
        frontier.remove(tip)
    names["outside"] = names["reserve"]
    word = [names[z] for z in frontier]
    assert len(word) == len(set(word))
    (edge,) = true_edges(tri, names["old"], names["outside"])
    assert same_cycle(rotation(edge), word)
    assert tri.size() - size == 3 * degree + (38 if fresh else 35) * len(jobs)
    return tri, names


def construct(permutation, *, check_each=False):
    p = len(permutation)
    assert p > 0 and sorted(permutation) == list(range(p))
    initial = [
        q(i) for i in range(3 * (4 * p + 2)) if i % 3 != 1 or not p <= i // 3 < 2 * p
    ]
    tri, names = sphere_chart(initial, [("H", a, b) for a, b in cycle(initial)])
    names.update(old=names["m"], outside=names["v"])
    originals = [f"original{i}" for i in range(len(initial))]
    names.update({z: names[w] for z, w in zip(originals, initial, strict=True)})
    source_positions = [initial.index(site(i)[1]) for i in range(p)]
    target_positions = [initial.index(site(2 * p + i)[1]) for i in range(p)]
    frontier = list(initial)

    def check_original_circle():
        (rail,) = true_edges(tri, names["u"], names["k"])
        word = [names[z] for z in originals]
        assert same_cycle(rotation(rail), word)
        return word

    source_bank, target_bank = 0, p
    for groups in radix_classes(permutation):
        for group in groups:
            jobs = [(source_bank + a, target_bank + b) for a, b in group]
            tri, names = monotone_batch(
                tri, names, frontier, p, jobs, fresh=True, check_each=check_each
            )
            check_original_circle()
        source_bank, target_bank = target_bank, source_bank
    jobs = [(source_bank + i, 2 * p + i) for i in range(p)]
    tri, names = monotone_batch(
        tri, names, frontier, p, jobs, fresh=False, check_each=check_each
    )

    word = check_original_circle()
    output = {word[pos]: j for j, pos in enumerate(target_positions)}
    assert len(output) == p
    decoded = [output[word[pos]] for pos in source_positions]
    assert decoded == list(permutation)
    bits = (p - 1).bit_length()
    assert len(initial) == 11 * p + 6
    assert tri.size() == (9 + 6 * bits) * len(initial) + (35 + 41 * bits) * p
    recognise(tri)
    return tri, decoded


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=4)
    parser.add_argument("--seed", type=int, default=31)
    parser.add_argument(
        "--permutation",
        type=int,
        nargs="+",
        help="explicit zero-based destination list",
    )
    parser.add_argument(
        "--all-spheres",
        action="store_true",
        help="also recognise the sphere after each switch",
    )
    args = parser.parse_args()
    if args.permutation:
        perm = args.permutation
    else:
        assert args.width > 0
        perm = list(range(args.width))
        Random(args.seed).shuffle(perm)
    triangulation, recovered = construct(perm, check_each=args.all_spheres)
    print(f"{triangulation.size()} tetrahedra, decoded {recovered}")
