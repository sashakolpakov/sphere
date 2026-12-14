"""Verify native closed sphere tables for words priced by spatial variation."""

from argparse import ArgumentParser
from itertools import groupby, pairwise

from verify_earlier_time_packet_pointers import product_cells, pull_boundary_vertex
from verify_mirrored_ear_unlink import true_edges
from verify_printing_and_reopening_a_polygon import join_circles
from verify_repeated_radial_splices import bisect_map


def link_from_frame(edge, before, start):
    circle = [em.simplex().vertex(em.vertices()[2]).index() for em in edge.embeddings()]
    i = circle.index(start)
    direction, = [d for d in (1, -1) if circle[(i - d) % len(circle)] == before]
    return [circle[(i + d * direction) % len(circle)] for d in range(len(circle))]


def read_frame(tri, last_guard, first_guard, u, v):
    spatial_axis, = true_edges(tri, u, v)
    time_axis, = true_edges(tri, last_guard, first_guard)
    spatial = link_from_frame(spatial_axis, last_guard, first_guard)
    temporal = link_from_frame(time_axis, u, v)
    assert len(spatial) % 2 == 1
    times = temporal[2:-2]  # V, H, the indexed clock vertices, K, U
    reading = []
    for mid in spatial[1::2]:
        index, = [j for j, t in enumerate(times) if true_edges(tri, mid, t)]
        reading.append(index)
    return reading


def check(heights, alphabet):
    width = len(heights)
    if width < 2 or alphabet < 1 or any(not 0 <= h < alphabet for h in heights):
        raise ValueError('Use at least two heights from 0 through alphabet minus one.')
    guards = [f'g{i}' for i in range(width + 1)]
    times = [f'T{i}' for i in range(alphabet)]
    tri, names = join_circles(guards, ['H', *times, 'K', 'U', 'V'])
    roles = {name: {v} for name, v in names.items()}

    def vertex(tag):
        v, = roles[tag]
        return v

    variation = sum(abs(a - b) for a, b in pairwise(heights))
    pulls = 0
    for hub in ('H', 'K'):
        thresholds = range(1, alphabet) if hub == 'H' else range(alphabet - 1, 0, -1)
        for s in thresholds:
            active = [b >= s if hub == 'H' else b < s for b in heights]
            ends = [times[s - 1], times[s]] if hub == 'H' else [times[s], times[s - 1]]
            for selected, run in groupby(range(width), key=active.__getitem__):
                if not selected:
                    continue
                indices = list(run)
                spatial = [vertex(tag) for tag in guards[indices[0]:indices[-1] + 2]]
                temporal = [vertex(tag) for tag in [hub, *ends]]
                cells = product_cells(tri, spatial, temporal)
                old_size = tri.size()
                tri = pull_boundary_vertex(tri, cells, vertex(hub), roles)
                assert tri.size() == old_size + 2 - len(indices)
                pulls += 1
    assert pulls == alphabet - 1 + variation

    for i in range(width):
        e, = true_edges(tri, vertex(guards[i]), vertex(guards[i + 1]))
        assert e.degree() == 5
        tri, changed, mid = bisect_map(tri, e)
        roles = {tag: {changed[v] for v in vs} for tag, vs in roles.items()}
        roles[f'M{i}'] = {mid}
    assert tri.isValid() and tri.isClosed() and tri.isSphere()
    assert tri.size() == 10 * width + 3 * alphabet + 2 + 2 * variation
    for a, b in pairwise(times):
        assert true_edges(tri, vertex(a), vertex(b))
    frame = [vertex(tag) for tag in (guards[-1], guards[0], 'U', 'V')]
    frames = [tet for tet in tri.tetrahedra()
              if {tet.vertex(i).index() for i in range(4)} == set(frame)]
    assert len(frames) == 1
    reading = read_frame(tri, *frame)
    assert reading == heights
    print(f'{reading} in a closed sphere with {tri.size()} tetrahedra, '
          f'{pulls} interval pulls, variation {variation}.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('heights', help='Comma-separated zero-based heights')
    parser.add_argument('--alphabet', type=int)
    options = parser.parse_args()
    word = list(map(int, options.heights.split(',')))
    check(word, 1 + max(word) if options.alphabet is None else options.alphabet)
