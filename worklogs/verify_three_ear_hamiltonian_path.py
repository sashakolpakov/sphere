"""Read a prescribed path of blocks from actual material pairs on the numerical rail."""

from argparse import ArgumentParser
from itertools import pairwise

from verify_crossed_ear_portal import check_numerical_rail
from verify_crossing_ear_matchings import (
    chart,
    ear,
    link_graph,
    prepare_ear,
    switch_ears,
    tip,
)
from verify_native_permutation_path_fillings import reverse
from verify_repeated_radial_splices import R
from verify_split_guard_ear_sequence import rail, routes
from verify_twisted_rear_ear_transversals import fill


def jobs(order):
    assert len(order) >= 2 and sorted(order) == list(range(len(order)))
    result = []
    for old, new in pairwise(order):
        departure = 3 * old
        arrival = 3 * new + 1
        if result:
            lo, hi = sorted(result[-1])
            if (lo < departure < hi) == (lo < arrival < hi):
                departure += 2
            assert (lo < departure < hi) != (lo < arrival < hi)
        result.append((departure, arrival))
    return result


def until(length, start, direction, stops):
    positions = []
    at = start
    while at not in stops:
        at = (at + direction) % length
        positions.append(at)
    return positions


def true_rail(tri, names, length):
    corners, spokes = rail(tri, names, "m", "v")
    rim = [names[f"q{i}"] for i in range(length)]
    (indices,) = (
        [(start + step * j) % length for j in range(length)]
        for start in range(length)
        for step in (-1, 1)
        if all(corners[(start + step * j) % length] == v for j, v in enumerate(rim))
    )
    return [spokes[i] for i in indices]


def slope(tri, names, length, current, previous, virgin):
    graph = link_graph(tri, names["m"], set())
    spokes = true_rail(tri, names, length)
    new = [3 * s + 1 for s in current]
    middle = [
        e
        for e in graph
        if any(tri.edge(e).vertex(k).index() == names["middle"] for k in (0, 1))
    ]
    (h,) = middle

    def edge(a, b, witness=None):
        choices = [flag for nxt, flag in graph[a] if nxt == b]
        if witness is not None:
            choices = [
                flag
                for flag in choices
                if any(
                    em.simplex().vertex(em.face()).index() == witness
                    for em in tri.tetrahedron(flag[0]).triangle(flag[1]).embeddings()
                )
            ]
        assert choices
        return choices[0]

    def arm(positions):
        steps = [z for z in positions if z % 3 != 1 or z // 3 not in virgin]
        flags = [edge(h, spokes[steps[0]])]
        for a, b in pairwise(steps):
            gap = (b - a) % length
            if gap in (1, length - 1):
                witness = names["v"]
            else:
                assert gap in (2, length - 2)
                skipped = (a + (1 if gap == 2 else -1)) % length
                assert skipped // 3 in virgin and skipped % 3 == 1
                witness = names[f"q{skipped}"]
            flags.append(edge(spokes[a], spokes[b], witness))
        return flags

    if previous is None:
        segment = min((until(length, new[0], d, {new[1]}) for d in (-1, 1)), key=len)
        flags = arm(segment[:-1])
        return [*flags, edge(spokes[segment[-2]], h)], None
    old = {3 * s + 1 for s in previous}
    near = min((until(length, new[0], d, old) for d in (-1, 1)), key=len)
    far = min((until(length, new[1], d, old) for d in (-1, 1)), key=len)
    short, long = arm(near), arm(far)
    assert len(short) == 3 and near[-1] == 3 * previous[1] + 1
    assert spokes[near[-1]] == spokes[far[-1]]
    return [*short, *(reverse(f) for f in reversed(long))], len(long)


def verify(order):
    total = 3 * len(order)
    tri, names, _ = chart(total)
    fresh = set(range(total))
    previous = None
    expected = []
    lengths = []
    schedule = jobs(order)
    for x, y in schedule:
        assert {x, y} <= fresh
        fresh.difference_update((x, y))
        for site in (x, y):
            names = prepare_ear(tri, names, ear(site))
        tri, names = switch_ears(tri, names, tip(x), tip(y))
        front, far = slope(tri, names, 3 * total, (x, y), previous, fresh)
        names, _ = fill(tri, names, front, True)
        back = next(routes(tri, names, ("middle", tip(x))))
        names, _ = fill(tri, names, back, False)
        expected.append((3 * x + 1, 3 * y + 1))
        check_numerical_rail(tri, names, 3 * total, expected, expected[-1])
        compact = R.Triangulation3(tri)
        compact.simplify()
        assert compact.isSphere()
        lengths.append((len(front), far))
        previous = (x, y)

    # Recover the outgoing arc of each spatial block from the numerical materials.
    arrivals = {names[tip(3 * i + 1)]: i for i in range(len(order))}
    outgoing = {}
    for i in range(len(order)):
        for s in (3 * i, 3 * i + 2):
            val = names[tip(s)]
            if val in arrivals:
                assert i not in outgoing
                outgoing[i] = arrivals[val]
    (start,) = set(range(len(order))) - set(outgoing.values())
    decoded = [start]
    while decoded[-1] in outgoing:
        nxt = outgoing[decoded[-1]]
        assert nxt not in decoded
        decoded.append(nxt)
    assert decoded == order
    return tri.size(), lengths, decoded


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("order", nargs="*", type=int, default=[0, 2, 4, 1, 3])
    tetrahedra, routes_used, path = verify(parser.parse_args().order)
    print(f"Tetrahedra={tetrahedra} route_and_far_lengths={routes_used} decoded={path}")
