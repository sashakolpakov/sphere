"""Expand the fixed three-root forest and read the four angular track words."""

from collections import defaultdict, deque

from verify_factorial_three_corner_registrations import compose, verify_caps
from verify_phase_port_cyclic_repair import eliminate_short_rows, setup


def verify():
    _, _, corners, face_words = setup([0])
    p, minus, _ = verify_caps([0])
    h = compose(p, minus)
    rotation = defaultdict(list)
    vertex = {}
    for (i, colour, sign), (face, position) in corners.items():
        physical = i if sign == 1 else h[i]
        visit = 'P' if physical < 24 and physical % 6 < 2 else 'Q'
        edge = sign * (3 * i + colour + 1)
        vertex[edge] = face, visit
        rotation[face, visit].append((position, edge))
    order = {v: [e for _, e in sorted(darts)] for v, darts in rotation.items()}
    source, pivot, packed = (14, 'P'), (21, 'P'), (21, 'Q')
    first_position = {source: 15, pivot: 0, packed: 6}
    forest = {2, 3, 4, 18, 22, 35, 69, 72}
    selected = [5, -54, -6, 53]
    selected_track = {edge: i for i, e in enumerate(selected) for edge in (e, -e)}
    paths, terminal_orders = {}, {}
    for start in (source, pivot, packed):
        paths[start] = []
        queue = deque([start])
        while queue:
            v = queue.popleft()
            for edge in order[v]:
                if abs(edge) in forest:
                    w = vertex[-edge]
                    if w not in paths:
                        paths[w] = paths[v] + [edge]
                        queue.append(w)
                    else:
                        assert paths[w] == paths[v] + [edge] or paths[v] == paths[w] + [-edge]
        visits = []

        def contour(v, begin, stop=None):
            darts = order[v]
            seam = darts.index(begin)
            for edge in darts[seam:] + darts[:seam]:
                if edge == stop:
                    break
                if edge in selected_track:
                    visits.append(selected_track[edge])
                elif abs(edge) in forest:
                    w = vertex[-edge]
                    remaining = order[w]
                    enter = remaining.index(-edge)
                    contour(w, remaining[(enter + 1) % len(remaining)], -edge)

        begin = next(e for pos, e in rotation[start] if pos == first_position[start])
        contour(start, begin)
        terminal_orders[start] = visits

    assert terminal_orders == {source: [0, 1, 2, 3], pivot: [1, 3], packed: [2, 0]}
    routes = [paths[vertex[e]] + [e] + [-x for x in reversed(paths[vertex[-e]])]
              for e in selected]
    assert routes == [[5, 72], [2, -35, -4, -54, 18, -3],
                      [2, -35, -4, 22, -6, -69, 72], [2, -35, 53]]
    images, _ = eliminate_short_rows(28, face_words)
    a, b, c = [images[i] for i in (1, 2, 18)]
    readings = []
    for route in routes:
        word = [images[(abs(e) - 1) // 3 + 1] * (1 if e > 0 else -1) for e in route]
        readings.append([x for x in word if x])
    assert readings == [[b], [a, -b, -c, -a], [a, -b, a, -b, a], [a, c]]
    print('Verified all tree turns, terminal orders and four unreduced track words.')


if __name__ == '__main__':
    verify()
