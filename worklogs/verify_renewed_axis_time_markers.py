"""Read ordered pairs of original spatial sites from a second, chronological edge."""

from argparse import ArgumentParser
from collections import defaultdict
from functools import partial
from random import Random

from verify_compressed_radial_scar import rotation
from verify_four_letter_guard_resets import one, transport
from verify_mirrored_ear_unlink import q, true_edges
from verify_on_demand_numerical_clock import red_rank
from verify_printed_pair_on_private_radial_pages import local_move
from verify_renewed_axis_original_ears import construct, split_histories
from verify_repeated_radial_splices import R
from verify_shaved_epoch_disks import vertices


def directed(word, start, following):
    """Root and orient a circular link by two consecutive directions."""
    (pos,) = [i for i, v in enumerate(word) if v == start]
    (step,) = [d for d in (1, -1) if word[(pos + d) % len(word)] == following]
    return [word[(pos + step * i) % len(word)] for i in range(len(word))]


def print_time_markers(tri, roles, count):
    for j in range(count):
        previous = one(roles, "v" if j == 0 else f"fire{j - 1}")
        current = one(roles, f"fire{j}")
        left, right = [one(roles, tag) for tag in ("left", "right")]
        receipt = one(roles, f"receipt{j}")
        (cell,) = [
            tet
            for tet in tri.tetrahedra()
            if set(vertices(tet, 3)) == {left, right, previous, current}
        ]
        size = tri.size()
        change = local_move(
            tri, {v: v for v in range(tri.countVertices())}, partial(tri.pachner, cell)
        )
        assert change is not None
        for tag, values in roles.items():
            roles[tag] = {change[v] for v in values}
        (marker,) = set(range(tri.countVertices())) - set(change.values())
        roles[f"marker{j}"] = {marker}
        (incoming,) = [
            e
            for e in true_edges(tri, change[previous], change[current])
            if marker in rotation(e)
        ]
        ring = rotation(incoming)
        assert ring.count(change[receipt]) == 1
        before = R.Triangulation3(tri)
        assert tri.move02(incoming, ring.index(marker), ring.index(change[receipt]))
        transport(before, tri, roles)
        assert tri.size() == size + 5


def flag(tri, values):
    """Specify an ordered tetrahedron by its four distinct corners in this chart."""
    (cell,) = [tet for tet in tri.tetrahedra() if set(vertices(tet, 3)) == set(values)]
    local = vertices(cell, 3)
    return cell.index(), tuple(local.index(v) for v in values)


def rail(tri, flag):
    cell, order = flag
    tet = tri.tetrahedron(cell)
    edge = tet.edge(order[0], order[1])
    return directed(
        rotation(edge), tet.vertex(order[2]).index(), tet.vertex(order[3]).index()
    )


def slot_positions(space):
    slots = defaultdict(list)
    for position, site in enumerate(space[1::3]):
        slots[site].append(position)
    return slots


def decode(tri, time_flag, space_flag, count):
    chronology = rail(tri, time_flag)
    slots = slot_positions(rail(tri, space_flag))
    degree_two = defaultdict(list)
    for edge in tri.edges():
        if edge.degree() == 2:
            a, b = vertices(edge, 1)
            degree_two[a].append(b)
            degree_two[b].append(a)
    result = []
    for marker in chronology[1 : 2 * count : 2]:
        (receipt,) = degree_two[marker]
        first, second = slots[receipt]
        result.append((first, second))
    return result


def decode_histories(tri, time_flag, space_flag, count):
    dates = rail(tri, time_flag)[1 : count + 1]
    slots = slot_positions(rail(tri, space_flag))
    neighbours = defaultdict(set)
    for edge in tri.edges():
        x, y = vertices(edge, 1)
        neighbours[x].add(y)
        neighbours[y].add(x)
    result = [None] * count
    for vertex, positions in slots.items():
        if len(positions) == 2:
            j = max(i for i, date in enumerate(dates) if date in neighbours[vertex])
            assert result[j] is None
            result[j] = tuple(positions)
    return result


def rail_flags(tri, roles, next_date):
    clock = flag(tri, [one(roles, tag) for tag in ("left", "right", "v", next_date)])
    u, k = one(roles, "num1"), one(roles, "num2")
    (axis,) = true_edges(tri, u, k)
    (first_tip,) = roles[q(1)] & set(rotation(axis))
    return clock, flag(tri, [u, k, one(roles, q(0)), first_tip])


def check(width, seed):
    jobs_a, jobs_b = list(range(width)), list(range(width, 2 * width))
    rng = Random(seed)
    rng.shuffle(jobs_a)
    rng.shuffle(jobs_b)
    jobs = list(zip(jobs_a, jobs_b))
    sites = 2 * width + 2
    tri, names = construct(sites, jobs)
    roles = {k: {v} for k, v in names.items()}
    left_guard, right_guard = q(3 * (sites - 1) - 1), q(3 * (sites - 1))
    roles["left"], roles["right"] = roles[left_guard].copy(), roles[right_guard].copy()
    red = {names[q(3 * i + d)] for i in range(sites) for d in (0, 2)}
    red.update(names[q(3 * i + 1)] for i in range(2 * width, sites))
    red.update(
        [names["oldpole"], names["v"], *(names[f"fire{j}"] for j in range(width))]
    )
    roles["red"] = red - roles["left"] - roles["right"]
    history = R.Triangulation3(tri)
    split_roles = split_histories(history, names, jobs)
    split_roles["left"], split_roles["right"] = (
        split_roles[left_guard],
        split_roles[right_guard],
    )
    assert (
        decode_histories(history, *rail_flags(history, split_roles, "fire0"), width)
        == jobs
    )
    before = red_rank(tri, roles["red"])
    print_time_markers(tri, roles, width)
    assert decode(tri, *rail_flags(tri, roles, "marker0"), width) == jobs
    after = red_rank(tri, roles["red"])
    assert tri.isValid() and tri.isClosed() and tri.isOrientable()
    compact = R.Triangulation3(tri)
    compact.simplify()
    assert compact.isSphere()
    print(
        f"Read {width} ordered pairs on the two marked edges in {tri.size()} tetrahedra. "
        f"Red first Betti number {before} before printing, {after} afterwards."
    )


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=5)
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()
    assert args.width > 0
    check(args.width, args.seed)
