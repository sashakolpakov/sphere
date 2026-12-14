"""Compress both passive intervals after a paired write and apply a supplied filling."""

from argparse import ArgumentParser
from functools import partial
from itertools import pairwise

from verify_compressed_radial_scar import rotation
from verify_crossed_ear_portal import carry, incident_faces, sphere_chart
from verify_earlier_time_packet_pointers import pull_boundary_vertex
from verify_mirrored_ear_unlink import q, true_edges
from verify_renewed_axis_original_ears import renew_pair, same_cycle, working_edge
from verify_repeated_radial_splices import R, cycle
from verify_shaved_epoch_disks import vertices
from verify_single_cone_slit import insert_cone
from verify_split_guard_ear_sequence import local_move, routes_with_pole
from verify_two_face_pool_drilling import switch_pool_faces


def passive_layers(tri, m, r, old, arc):
    """Locate both time layers by actual face incidence at each rim edge."""
    intervals = {frozenset(pair) for pair in pairwise(arc)}
    assert len(intervals) == len(arc) - 1 and intervals
    choices = []
    for edge in true_edges(tri, m, r):
        region = set()
        for emb in edge.embeddings():
            cell, order = emb.simplex(), emb.vertices()
            flank = frozenset(cell.vertex(order[i]).index() for i in (2, 3))
            if flank not in intervals:
                continue
            side, = [i for i in range(4) if cell.vertex(i).index() == m]
            other = cell.adjacentTetrahedron(side)
            if set(vertices(other, 3)) != flank | {old, r}:
                break
            region.update((cell.index(), other.index()))
        else:
            if len(region) == 2 * len(intervals):
                choices.append(region)
    region, = choices
    return region


def compress(tri, names, frontier, pair, index):
    tips = [q(3 * s + 1) for s in pair]
    i, j = sorted(frontier.index(tip) for tip in tips)
    arcs = [frontier[i+1:j], frontier[j+1:] + frontier[:i]]
    old_size = tri.size()
    tri, names, remaining = renew_pair(tri, names, frontier, *pair, index)
    names['r'] = names['t']
    for arc in arcs:
        old, r, m = [names[z] for z in ('previous', 't', 'm')]
        region = passive_layers(tri, m, r, old, [names[z] for z in arc])
        roles = {key: {v} for key, v in names.items()}
        tri = pull_boundary_vertex(tri, region, old, roles)
        names = {key: next(iter(values)) for key, values in roles.items()}

    assert tri.size() == old_size + 38
    tri, names = switch_pool_faces(tri, names, 'previous', 'm', 't')
    assert names['previous'] == next(v.index() for v in tri.vertices() if v.isIdeal())
    for _ in range(2):
        face = next(iter(incident_faces(tri, names, ('m', 'previous', 't'))))
        names = local_move(tri, names, partial(tri.pachner, tri.triangle(face)))
        assert names is not None
    names['mate'] = names['previous']
    working_edge(tri, names, remaining)
    assert tri.size() == old_size + 40
    return tri, names, remaining


def fill_sphere(tri, names, word):
    """Find a closed sphere among the true simple ways to follow these materials."""
    polygon = [('apex', i, (i + 1) % len(word)) for i in range(len(word))]
    assert names['m'] not in {names[tag] for tag in word}
    for flags in routes_with_pole(tri, names, 'previous', word):
        result = R.Triangulation3(tri)
        insert_cone(result, polygon, flags, check_closed=False)
        if not result.isValid() or not result.isClosed():
            continue
        compact = R.Triangulation3(result)
        compact.simplify()
        if compact.isSphere():
            return result, carry(tri, result, names)
    raise AssertionError(f'No sphere cap with the supplied boundary word {word}')


def check(sites, jobs, cap_words):
    rim = [q(i) for i in range(3 * sites)]
    tri, names = sphere_chart(rim, [('H', a, b) for a, b in cycle(rim)])
    names.update(oldpole=names['m'], mate=names['v'])
    remaining = rim
    for j, (pair, word) in enumerate(zip(jobs, cap_words, strict=True)):
        old_size = tri.size()
        tri, names, remaining = compress(tri, names, remaining, pair, j)
        tri, names = fill_sphere(tri, names, word)
        assert tri.size() == old_size + 40 + 2 * len(word)
        working_edge(tri, names, remaining)
        uk, = true_edges(tri, names['u'], names['k'])
        angular = rotation(uk)
        assert same_cycle(angular, [names[z] for z in rim])
        assert len(set(angular)) == len(rim) - j - 1
        assert all(names[q(3 * a + 1)] == names[q(3 * b + 1)] for a, b in jobs[:j + 1])
    print(f'{len(jobs)} sphere fillings, lengths {[len(w) for w in cap_words]}, '
          f'{tri.size()} tetrahedra, final working degree {len(remaining)}.')


def crossing(sites, stations):
    i, j, k, l = stations
    assert 0 <= i < j < k < l < sites
    return check(sites, [(j, l), (i, k)], [
        ('r', q(3*j), 'u', q(3*l)),
        ('u', q(3*k), 'r', q(3*i+2), 'u', q(3*j), q(3*j+2)),
    ])


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--sites', type=int, default=8)
    parser.add_argument('--stations', type=int, nargs=4, default=(0, 2, 4, 6))
    parser.add_argument('--four-writes', action='store_true')
    args = parser.parse_args()
    if args.four_writes:
        check(10, [(2, 6), (0, 4), (3, 5), (1, 7)], [
            ('r', 'q6', 'u', 'q18'),
            ('u', 'q12', 'r', 'q2', 'u', 'q6', 'q8'),
            ('q14', 'q12', 'q11', 'r', 'q15'),
            ('u', 'q0', 'q2', 'q3', 'r', 'q21'),
        ])
    else:
        crossing(args.sites, args.stations)
