"""Shift the chronological tube passages of an individual pointer section to its ends."""

from argparse import ArgumentParser
from functools import partial
from itertools import pairwise
from random import Random

from verify_earlier_time_packet_pointers import build, faces, q, shaved, true_edges
from verify_numerical_target_transfers import tube_weight
from verify_on_demand_numerical_clock import red_rank
from verify_printed_pair_on_private_radial_pages import local_move
from verify_repeated_radial_splices import bisect_map


def direction_ring(edge):
    return [em.simplex().vertex(em.vertices()[2]).index() for em in edge.embeddings()]


def extend_section(red_edges, red_faces, subdivision, initial, end_spokes, start, stop):
    # Triangle parity and one anchored direction determine the bits on each
    # connected red fan. The red tetrahedra made by the flips then determine
    # the new red-red edges joining successive temporal subdivision vertices.
    bits = {e: int(e in initial) for e, ends in red_edges.items() if not ends & subdivision}
    bits.update({e: int(start <= j < stop) for j, e in enumerate(end_spokes)})
    pending = list(red_faces)
    while pending:
        unresolved = []
        for face in pending:
            unknown = set(face) - bits.keys()
            parity = sum(bits[e] for e in face if e in bits) % 2
            if len(unknown) > 1:
                unresolved.append(face)
            elif unknown:
                e, = unknown
                bits[e] = parity
            else:
                assert parity == 0
        assert len(unresolved) < len(pending)
        pending = unresolved
    assert bits.keys() == red_edges.keys()
    return {e for e, value in bits.items() if value}


def check(width, seed, choices):
    rng = Random(seed)
    order = list(range(width))
    rng.shuffle(order)
    if choices is None:
        choices = [0] + [rng.randrange(j) for j in range(1, width)]
    tri, roles, guards, records = build(order, choices)

    def one(name):
        return shaved.reset.one(roles, name)

    def carry(image):
        nonlocal roles, red
        roles = {name: {image[v] for v in vs} for name, vs in roles.items()}
        red = {image[v] for v in red}

    def flip(cell):
        image = local_move(tri, {v: v for v in range(tri.countVertices())}, partial(tri.pachner, cell))
        assert image is not None
        carry(image)

    names = ['belt_' + name for name in guards]
    y, x, a, b = names[-4:]
    times = [f'archived{j}' for j in range(width)] + ['t']
    red = {one(name) for name in names[:-2]} | {one('H')}
    red.update(one(f'suffix{j}') for j in range(width))
    for first, second in pairwise(times):
        edge, = true_edges(tri, one(first), one(second))
        red.update(set(direction_ring(edge)) - {one(a), one(b)})
    assert red_rank(tri, red) == 3 * width

    for j, (first, second) in enumerate(pairwise(times)):
        edge, = true_edges(tri, one(first), one(second))
        ring = [v in red for v in direction_ring(edge)]
        assert sum(v > w for v, w in pairwise(ring + ring[:1])) == 1
        tri, image, mid = bisect_map(tri, edge)
        carry(image)
        roles[f'tau{j}'] = {mid}
        red.add(mid)

    for j in range(1, width):
        first, second = f'tau{j - 1}', f'tau{j}'
        time = times[j]
        edge, = true_edges(tri, one(time), one(x))
        assert set(direction_ring(edge)) == {one(a), one(y), one(first), one(second)}
        assert edge.degree() == 4 and not true_edges(tri, one(first), one(second))
        face, = faces(tri, (one(x), one(y), one(time)))
        before = [tube_weight(true_edges(tri, one(x), one(s))[0], red) for s in (first, second)]
        flip(face)
        edge, = true_edges(tri, one(x), one(time))
        assert edge.degree() == 3 and set(direction_ring(edge)) == {one(a), one(first), one(second)}
        flip(edge)
        after = [tube_weight(true_edges(tri, one(x), one(s))[0], red) for s in (first, second)]
        assert after == [weight - 1 for weight in before]
        shortcut, = true_edges(tri, one(first), one(second))
        assert tube_weight(shortcut, red) == 1
    assert red_rank(tri, red) == 3 * width

    subdivision = {one(f'tau{j}') for j in range(width)}
    end_spokes = [true_edges(tri, one(x), one(f'tau{j}'))[0].index() for j in range(width)]
    red_edges = {e.index(): set(shaved.vertices(e, 1)) for e in tri.edges() if set(shaved.vertices(e, 1)) <= red}
    red_faces = [tuple(f.edge(k).index() for k in range(3)) for f in tri.triangles()
                 if set(shaved.vertices(f, 2)) <= red]
    weights = {e: tube_weight(tri.edge(e), red) for e in red_edges}
    results = []
    for j, rec in enumerate(records[1:], 1):
        costs = []
        for side, root in enumerate(rec[:2]):
            left, right = (one('belt_' + q(root + t)) for t in (0, 2))
            inner = right if side == 0 else left
            for apex in (one('H'), one(f'suffix{j}')):
                face, = faces(tri, (apex, left, right))
                diagonal = shaved.base_edge(face, apex)
                spoke, = true_edges(tri, apex, inner)
                section = extend_section(red_edges, red_faces, subdivision, {diagonal, spoke.index()},
                                         end_spokes, choices[j], j)
                costs.append(sum(weights[e] for e in section))
        assert costs == [6, 7, 7, 7]
        results.append(costs)
    print(f'{width - 1} seam flips followed by edge removals. Red rank {3 * width}. '
          f'Individual weights for rows 1 through {width - 1} are {results}.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--width', type=int, default=5)
    parser.add_argument('--seed', type=int, default=3)
    parser.add_argument('--choices', type=lambda s: [int(x) for x in s.split(',')])
    args = parser.parse_args()
    check(args.width, args.seed, args.choices)
