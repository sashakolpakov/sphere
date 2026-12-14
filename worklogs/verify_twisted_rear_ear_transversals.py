"""Subdivide one spent strip face and test transverse fillings at both poles."""

import argparse
from functools import partial
from itertools import pairwise, product

from verify_crossed_ear_portal import (
    carry,
    check_numerical_rail,
    incident_faces,
    prepare_ear,
    switch_ears,
)
from verify_crossing_ear_matchings import chart, ear, factorial_jobs, lower_slope, tip
from verify_native_permutation_path_fillings import cap, ends, face_flag
from verify_printed_pair_on_private_radial_pages import local_move, true_edges
from verify_repeated_radial_splices import R, cycle
from verify_single_cone_slit import insert_cone


def subdivide_strip_face(tri, names, site, row):
    labels = ("t", "k", tip(site))
    source_guard = names[ear(site)[0]]
    faces = [tri.triangle(i) for i in incident_faces(tri, names, labels)]
    (face,) = (
        f
        for f in faces
        if source_guard
        in {em.simplex().vertex(em.face()).index() for em in f.embeddings()}
    )
    vertices = {i: i for i in range(tri.countVertices())}
    moved = local_move(tri, vertices, partial(tri.pachner, face.embedding(0).simplex()))
    assert moved is not None
    names = {tag: moved[v] for tag, v in names.items()}
    (w,) = set(range(tri.countVertices())) - set(moved.values())
    w_tag = f"w{row}"
    names[w_tag] = w
    (face,) = (
        tri.triangle(i)
        for i in incident_faces(tri, names, labels)
        if w
        in {
            em.simplex().vertex(em.face()).index()
            for em in tri.triangle(i).embeddings()
        }
    )
    names = local_move(tri, names, partial(tri.pachner, face))
    assert names is not None
    return names, w_tag


def rear_slope(tri, names, current, previous, unused, w):
    swapped = dict(names, m=names["t"], t=names["m"], v=names["k"])
    left, _, right = ear(current[0])
    for other, guard in ((left, right), (right, left)):
        try:
            pure = lower_slope(
                tri, swapped, current, previous, unused, {names[w], names[other]}
            )
        except AssertionError:
            continue
        options = []
        for a, b in pairwise(("middle", other, w, guard)):
            labels = ("t", a, b)
            roles = tuple(names[z] for z in labels)
            options.append(
                [face_flag(tri, i, roles) for i in incident_faces(tri, names, labels)]
            )
        for detour in product(*options):
            if ends(tri, detour[0])[0] != ends(tri, pure[0])[0]:
                continue
            if ends(tri, detour[-1])[1] != ends(tri, pure[0])[1]:
                continue
            result = [*detour, *pure[1:]]
            if len({ends(tri, f)[0] for f in result}) != len(result):
                continue
            if all(ends(tri, a)[1] == ends(tri, b)[0] for a, b in cycle(result)):
                return result
    raise ValueError(f"no simple shaved rear route for {current} after {previous}")


def fill(tri, names, flags, direct):
    before = R.Triangulation3(tri)
    base = tri.size()
    if direct:
        faces = [("pole", i, (i + 1) % len(flags)) for i in range(len(flags))]
        insert_cone(tri, faces, flags, check_closed=False)
        centre = base
    else:
        cap(tri, flags, False, False)
        centre = base + 2 * len(flags)
    return carry(before, tri, names), tri.tetrahedron(centre).vertex(0).index()


def construct(sites, jobs, direct=False):
    tri, names, _ = chart(sites)
    unused = set(range(sites))
    previous = None
    pairs = []
    report = []
    for row, current in enumerate(jobs):
        assert set(current) <= unused and current[0] != current[1]
        if previous is not None:
            a, b = sorted(previous)
            assert (a < current[0] < b) != (a < current[1] < b)
        unused.difference_update(current)
        original_size = tri.size()
        for site in current:
            names = prepare_ear(tri, names, ear(site))
        tri, names = switch_ears(tri, names, *(tip(site) for site in current))
        names, w = subdivide_strip_face(tri, names, current[0], row)
        names[f"h{row}"] = names["middle"]
        front = lower_slope(tri, names, current, previous, unused)
        rear = rear_slope(tri, names, current, previous, unused, w)
        names, names_front = fill(tri, names, front, direct)
        names[f"front{row}"] = names_front
        names, names_rear = fill(tri, names, rear, direct)
        names[f"rear{row}"] = names_rear
        pairs.append(tuple(3 * i + 1 for i in current))
        check_numerical_rail(tri, names, 3 * sites, pairs, pairs[-1])
        assert len(true_edges(tri, names["t"], names["k"])) == 1
        assert len(true_edges(tri, names["t"], names[tip(current[0])])) == 1
        assert all(
            len(true_edges(tri, names["t"], names[f"q{x}"])) >= 2 for x, _ in pairs[:-1]
        )
        assert tri.isValid() and tri.isClosed() and tri.isSphere()
        factor = 2 if direct else 6
        assert tri.size() == original_size + 12 + factor * (len(front) + len(rear))
        report.append((len(front), len(rear), tri.size()))
        previous = current
    return tri, names, report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("width", nargs="?", type=int, default=2)
    parser.add_argument("--seed", type=int, default=13)
    parser.add_argument("--direct", action="store_true")
    args = parser.parse_args()
    schedule = factorial_jobs(args.width, args.seed)
    _, _, rows = construct(4 * args.width, schedule, args.direct)
    print(f"Sites={4 * args.width} jobs={schedule} (front, rear, size)={rows}")
