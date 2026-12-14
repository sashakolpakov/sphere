"""Switch arbitrary disjoint original sites while renewing the entire working axis."""

from argparse import ArgumentParser
from functools import partial
from itertools import pairwise, product
from random import Random

from verify_compressed_radial_scar import rotation
from verify_crossed_ear_portal import (
    incident_faces,
    prepare_ear,
    sphere_chart,
    switch_ears,
)
from verify_four_letter_guard_resets import one, transport
from verify_mirrored_ear_unlink import q, true_edges
from verify_on_demand_numerical_clock import red_rank
from verify_repeated_radial_splices import R, bisect_map, blowup, cycle, link_data
from verify_shaved_epoch_disks import cell_sets, vertices
from verify_split_guard_ear_sequence import local_move, routes_with_pole
from verify_twisted_rear_ear_transversals import fill


def same_cycle(actual, expected):
    if len(actual) != len(expected):
        return False
    return any(
        all(actual[(i + d * j) % len(actual)] == v for j, v in enumerate(expected))
        for i, first in enumerate(actual)
        if first == expected[0]
        for d in (1, -1)
    )


def working_edge(tri, names, frontier):
    word = [names[z] for z in frontier]
    (edge,) = (
        edge
        for edge in true_edges(tri, names["oldpole"], names["mate"])
        if same_cycle(rotation(edge), word)
    )
    return edge


def prepare_site(tri, names, site):
    a, tip, b = [q(3 * site + d) for d in range(3)]
    (face,) = incident_faces(tri, names, ("m", "t", tip))
    f = tri.triangle(face)
    assert {e.simplex().vertex(e.face()).index() for e in f.embeddings()} == {
        names[a],
        names[b],
    }
    names = local_move(tri, names, partial(tri.pachner, f))
    assert names is not None
    return prepare_ear(tri, names, (a, tip, b))


def slit_face(tri, names, tip):
    poles = {names["m"], names["t"]}
    candidates = [tri.triangle(i) for i in incident_faces(tri, names, ("m", "t", tip))]
    (slit,) = (
        f
        for f in candidates
        if any(
            edge.degree() == 3 and set(vertices(edge, 1)) == poles
            for edge in (f.edge(i) for i in range(3))
        )
    )
    return slit.index()


def cap_rear(tri, names, source, target, frontier):
    for x, y in product((0, 2), repeat=2):
        a, b = q(3 * source + x), q(3 * target + y)
        for flags in routes_with_pole(tri, names, "t", ("middle", a, "previous", b)):
            out = R.Triangulation3(tri)
            carried, centre = fill(out, names, flags, True)
            carried["mate"] = carried["t"]
            if any(
                same_cycle(rotation(e), [carried[z] for z in frontier])
                for e in true_edges(out, carried["oldpole"], carried["mate"])
            ):
                return out, carried, centre
    raise AssertionError("No four-edge transverse preserved the working circle")


def renew_pair(tri, names, frontier, source, target, j):
    """Apply one pair switch and return its updated working rim."""
    old_size = tri.size()
    edge = working_edge(tri, names, frontier)
    cost = edge.degree()
    for tet in tri.tetrahedra():
        tet.setDescription("")
    tri, image, time = bisect_map(tri, edge)
    names = {tag: image[v] for tag, v in names.items()}
    names.update(m=names["oldpole"], t=time, previous=names["mate"])
    for s in (source, target):
        names = prepare_site(tri, names, s)
    tips = [q(3 * s + 1) for s in (source, target)]
    slits = [slit_face(tri, names, tip) for tip in tips]
    tri, names = switch_ears(tri, names, *tips, search_faces=slits)
    flags = next(routes_with_pole(tri, names, "m", ("middle", tips[0])))
    names, centre = fill(tri, names, flags, False)
    names[f"front{j}"] = centre
    frontier = [z for z in frontier if z not in tips]
    tri, names, centre = cap_rear(tri, names, source, target, frontier)
    names[f"rear{j}"] = centre
    names[f"fire{j}"] = names["t"]
    names[f"receipt{j}"] = names[tips[0]]
    assert tri.isValid() and tri.isClosed() and tri.isOrientable()
    assert tri.size() - old_size == cost + 30
    return tri, names, frontier


def construct(sites, jobs, *, recognise=False):
    """Return the native sphere and current material label map before any tip splits."""
    jobs = tuple(jobs)
    used = [s for pair in jobs for s in pair]
    assert sites >= 2 and len(set(used)) == len(used) and set(used) <= set(range(sites))
    rim = [q(i) for i in range(3 * sites)]
    tri, names = sphere_chart(rim, [("H", a, b) for a, b in cycle(rim)])
    names.update(
        oldpole=names["m"],
        mate=names["v"],
        num1=names["u"],
        num2=names["k"],
        seedH=names["H"],
        last0=names["t"],
    )
    frontier = list(rim)
    for j, (source, target) in enumerate(jobs):
        tri, names, frontier = renew_pair(tri, names, frontier, source, target, j)
        (rail,) = true_edges(tri, names["num1"], names["num2"])
        numeric = rotation(rail)
        assert same_cycle(numeric, [names[z] for z in rim])
        for k, (s, u) in enumerate(jobs[: j + 1]):
            p = names[f"receipt{k}"]
            assert names[q(3 * s + 1)] == names[q(3 * u + 1)] == p
            assert numeric.count(p) == 2 and true_edges(tri, p, names[f"fire{k}"])
        if recognise:
            compact = R.Triangulation3(tri)
            compact.simplify()
            assert compact.isSphere()
    return tri, names


def split_history(tri, roles, site, core, times):
    a, b = [one(roles, q(3 * site + d)) for d in (0, 2)]
    link, inclusion, mats = link_data(tri, core)
    target = {frozenset((g, u, v)) for u, v in pairwise(times) for g in (a, b)}
    inside = {
        f.index()
        for f in link.triangles()
        if frozenset(mats[v] for v in vertices(f, 2)) in target
    }
    assert len(inside) == len(target) == 2 * (len(times) - 1)
    cut = set()
    ends = set()
    for e in link.edges():
        if sum(em.simplex().index() in inside for em in e.embeddings()) != 1:
            continue
        em = e.embedding(0)
        i = em.simplex().index()
        perm = inclusion.facetPerm(i)
        cut.add((inclusion.simpImage(i), perm[em.edge()], perm[3]))
        ends.update(mats[v] for v in vertices(e, 1))
    assert len(cut) == 4 and ends == {a, b, times[0], times[-1]}
    old = R.Triangulation3(tri)
    blowup(tri, core, cut)
    transport(old, tri, roles)
    assert tri.size() == old.size() + 4


def split_histories(tri, names, jobs):
    """Modify tri in place. Return daughter labels and check original receipt incidences."""
    roles = {tag: {v} for tag, v in names.items()}

    def numeric():
        (rail,) = true_edges(tri, one(roles, "num1"), one(roles, "num2"))
        return rotation(rail)

    for j, (source, target) in enumerate(jobs):
        if j < 2:
            continue
        for site in (source, target):
            (core,) = roles[f"receipt{j}"] & set(numeric())
            times = [one(roles, "v")] + [one(roles, f"fire{i}") for i in range(j)]
            split_history(tri, roles, site, core, times)
            (core,) = roles[f"receipt{j}"] & set(numeric())
            a = one(roles, q(3 * site))
            (history,) = (
                v for v in roles[f"receipt{j}"] - {core} if true_edges(tri, v, a)
            )
            roles[f"history{site}"] = {history}
    word = numeric()
    clocks = [one(roles, "v")] + [one(roles, f"fire{i}") for i in range(len(jobs))]
    assert all(true_edges(tri, x, y) for x, y in pairwise(clocks))
    for j, (s, t) in enumerate(jobs):
        (p,) = roles[f"receipt{j}"] & set(word)
        roles[f"blue{j}"] = {p}
        assert word.count(p) == 2 and p in roles[q(3 * s + 1)] & roles[q(3 * t + 1)]
        neighbours = {i for i, u in enumerate(clocks) if true_edges(tri, u, p)}
        assert j + 1 in neighbours and neighbours <= {0, j, j + 1}
    return roles


def check(sites, jobs):
    tri, names = construct(sites, jobs, recognise=True)
    raw = tri.size()
    roles = split_histories(tri, names, jobs)
    used = {s for pair in jobs for s in pair}
    red = {one(roles, q(3 * s + d)) for s in range(sites) for d in (0, 2)}
    red.update(one(roles, q(3 * s + 1)) for s in set(range(sites)) - used)
    red.update(one(roles, k) for k in roles if k.startswith("history"))
    red.add(one(roles, "oldpole"))
    blue = set(range(tri.countVertices())) - red
    compact = R.Triangulation3(tri)
    compact.simplify()
    assert compact.isSphere()
    print(
        f"{len(jobs)} writes on {sites} sites, {raw} raw tetrahedra, {tri.size()} after splits"
    )
    print(
        f"red first Betti number {red_rank(tri, red)}, blue cells {[len(s) for s in cell_sets(tri, blue)]}"
    )


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--width", type=int, default=4, help="size of each of two site banks"
    )
    parser.add_argument("--seed", type=int, default=31)
    args = parser.parse_args()
    assert args.width > 0
    first, second = list(range(args.width)), list(range(args.width, 2 * args.width))
    rng = Random(args.seed)
    rng.shuffle(first)
    rng.shuffle(second)
    check(2 * args.width + 2, list(zip(first, second)))
