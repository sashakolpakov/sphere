"""Move the two guard-spoke transfers at each even site onto its spent diagonal."""

from argparse import ArgumentParser
from functools import partial

from verify_mirrored_ear_unlink import q, true_edges
from verify_printed_pair_on_private_radial_pages import local_move
from verify_seed_red_normal_disk import (
    collapse_augmented,
    disk_families,
    fan,
    retired,
    shaved,
)


def tube_weight(edge, red):
    return sum(
        sum(v in red for v in shaved.vertices(embedding.simplex(), 3)) == 2
        for embedding in edge.embeddings()
    )


def edge_ring(edge):
    return {em.simplex().vertex(em.vertices()[2]).index() for em in edge.embeddings()}


def shift_site(tri, roles, guard, red, root, *, source):
    left, right = (guard[q(root + offset)] for offset in (0, 2))
    k, u, hub = (retired.reset.one(roles, name) for name in ('k', 'u', 'H'))
    def weights(left, right, k, hub, red):
        diagonal_face, = retired.faces(tri, (left, right, hub))
        old = shaved.base_edge(diagonal_face, hub)
        new, = (e for e in true_edges(tri, left, right) if e.index() != old)
        spokes = [tube_weight(true_edges(tri, k, v)[0], red) for v in (left, right)]
        return (*spokes, tube_weight(tri.edge(old), red), tube_weight(new, red))

    before = weights(left, right, k, hub, red)
    steps = 2 if source else 1
    for step in range(steps):
        # G is the numerical tip at a target and the printed guard daughter
        # at a source. Both are adjacent to the left guard in the k-link.
        g, = edge_ring(true_edges(tri, k, left)[0]) - red - {u}
        kg, = true_edges(tri, k, g)
        if source and step == 0:
            other, = edge_ring(kg) - {left, right, u}
            edge, = true_edges(tri, k, other)
            assert edge_ring(edge) == {right, u, g}
        else:
            edge = kg
            assert edge_ring(edge) == {left, right, u}
        assert edge.degree() == 3
        carry = local_move(tri, {v: v for v in range(tri.countVertices())}, partial(tri.pachner, edge))
        assert carry is not None
        left, right, k, u, hub = (carry[v] for v in (left, right, k, u, hub))
        red = {carry[v] for v in red}
        roles = {tag: {carry[v] for v in vs} for tag, vs in roles.items()}
        guard = {tag: carry[v] for tag, v in guard.items()}
    after = weights(left, right, k, hub, red)
    assert before[:2] == (1, 2 if source else 1)
    assert after == (0, 0, before[2], before[3] + 1)
    return roles, guard, red



def check(width, seed):
    tri, roles, guards, records, guard, red = fan(width, seed)
    start = tri.size()
    for source, target, *_ in records[::2]:
        roles, guard, red = shift_site(tri, roles, guard, red, target, source=False)
        roles, guard, red = shift_site(tri, roles, guard, red, source, source=True)
    assert tri.size() == start - 3 * width and tri.isClosed() and tri.isValid()
    source, target, clock = disk_families(tri, roles, guards, records, guard)
    for bank in (source, target):
        collapse_augmented(tri, red, bank + clock)
    print(f'{3 * width} legal moves at {2 * width} sites. All {4 * width} guard-spoke weights are zero. '
          'Both spatial choices still give a complete blue disk system.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--width', type=int, default=3)
    parser.add_argument('--seed', type=int, default=6)
    options = parser.parse_args()
    check(options.width, options.seed)
