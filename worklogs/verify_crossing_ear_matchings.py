"""Construct sphere triangulations with a prescribed succession of crossing pairs."""

from argparse import ArgumentParser
from collections import defaultdict, deque
from itertools import chain, pairwise, product
from random import Random

from verify_crossed_ear_portal import (
    cap_word,
    carry,
    check_clean_top,
    check_numerical_rail,
    incident_faces,
    prepare_ear,
    residual_disks,
    sphere_chart,
    switch_ears,
)
from verify_native_permutation_path_fillings import cap, ends, face_flag, reverse
from verify_printed_pair_on_private_radial_pages import true_edges
from verify_repeated_radial_splices import R, cycle


def tip(site):
    return f"q{3 * site + 1}"


def ear(site):
    return tuple(f"q{3 * site + k}" for k in range(3))


def chart(sites):
    rim = [f"q{i}" for i in range(3 * sites)]
    guards = [vertex for i, vertex in enumerate(rim) if i % 3 != 1]
    disk = [ear(site) for site in range(sites)]
    disk.extend(("H", a, b) for a, b in cycle(guards))
    tri, names = sphere_chart(rim, disk)
    assert tri.size() == 6 * len(rim)
    return tri, names, disk


def link_graph(tri, pole, forbidden):
    """Retain the true incidences of faces with three distinct materials."""
    graph = defaultdict(list)
    for face in tri.triangles():
        emb = face.embedding(0)
        tet = emb.simplex()
        corners = tuple(emb.vertices()[j] for j in range(3))
        materials = [tet.vertex(j).index() for j in corners]
        if len(set(materials)) != 3 or not forbidden.isdisjoint(materials):
            continue
        for j, vertex in enumerate(materials):
            if vertex == pole:
                order = corners[j:] + corners[:j]
                flag = (tet.index(), emb.face(), order)
                a, b = ends(tri, flag)
                graph[a].append((b, flag))
                graph[b].append((a, reverse(flag)))
    return graph


def path(graph, start, end):
    parent = {start: None}
    queue = deque([start])
    while queue and end not in parent:
        node = queue.popleft()
        for neighbour, flag in graph[node]:
            if neighbour not in parent:
                parent[neighbour] = (node, flag)
                queue.append(neighbour)
    if end not in parent:
        return None
    flags = []
    while end != start:
        end, flag = parent[end]
        flags.append(flag)
    return flags[::-1]


def guard_flags(tri, names, site):
    for guard in (ear(site)[0], ear(site)[2]):
        roles = ("m", "middle", guard)
        for face in incident_faces(tri, names, roles):
            yield face_flag(tri, face, tuple(names[k] for k in roles))


def lower_slope(tri, names, current, previous, unused, extra_forbidden=()):
    forbidden = {names[k] for k in ("v", "t", "middle")}
    forbidden.update(extra_forbidden)
    forbidden.update(names[tip(site)] for site in unused | set(current))
    graph = link_graph(tri, names["m"], forbidden)
    if previous is not None:
        (portal,) = true_edges(tri, names["m"], names[tip(previous[0])])
    left, right = (guard_flags(tri, names, site) for site in current)
    best = None
    for first, other in product(left, right):
        a, b = ends(tri, first)[1], ends(tri, other)[1]
        via = [a, b] if previous is None else [a, portal.index(), b]
        arms = [path(graph, u, v) for u, v in pairwise(via)]
        if any(arm is None for arm in arms):
            continue
        slope = [first, *chain.from_iterable(arms), reverse(other)]
        if len({ends(tri, f)[0] for f in slope}) != len(slope):
            continue
        if best is None or len(slope) < len(best):
            best = slope
    assert best is not None, f"No embedded slope for {current} following {previous}"
    return best


def construct(sites, jobs, recognise=True):
    tri, names, disk = chart(sites)
    previous = None
    pairs, costs = [], []
    unused = set(range(sites))
    for current in jobs:
        i, j = current
        assert i != j and {i, j} <= unused
        if previous is not None:
            a, b = sorted(previous)
            assert (a < i < b) != (a < j < b)
        unused.difference_update(current)
        initial = tri.size()
        for site in current:
            triangle = ear(site)
            names = prepare_ear(tri, names, triangle)
            disk.remove(triangle)
        tri, names = switch_ears(tri, names, tip(i), tip(j))
        slope = lower_slope(tri, names, current, previous, unused)
        filled = R.Triangulation3(tri)
        cap(filled, slope, False, False)
        names = carry(tri, filled, names)
        tri, names = cap_word(filled, names, "t", ("middle", tip(i)))
        pairs.append((3 * i + 1, 3 * j + 1))
        costs.append(len(slope))
        assert tri.size() == initial + 20 + 6 * len(slope)
        assert tri.isValid() and tri.isClosed()
        check_numerical_rail(tri, names, 3 * sites, pairs, pairs[-1])
        residual_disks(tri, names)
        check_clean_top(tri, names, disk)
        if recognise:
            compact = R.Triangulation3(tri)
            compact.simplify()
            assert compact.isSphere()
        previous = current
    return tri, costs


def factorial_jobs(width, seed):
    rng = Random(seed)
    blocks = [list(range(i * width, (i + 1) * width)) for i in range(4)]
    for block in blocks[2:]:
        rng.shuffle(block)
    return list(
        chain.from_iterable(zip(zip(blocks[0], blocks[2]), zip(blocks[1], blocks[3])))
    )


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("width", type=int, nargs="?", default=3)
    parser.add_argument("--seed", type=int, default=13)
    parser.add_argument("--skip-recognition", action="store_true")
    args = parser.parse_args()
    if args.width < 1:
        parser.error("width must be positive")
    jobs = factorial_jobs(args.width, args.seed)
    tri, costs = construct(4 * args.width, jobs, not args.skip_recognition)
    print(f"Pairs {jobs}\nLower slope lengths {costs}\nTetrahedra {tri.size()}")
