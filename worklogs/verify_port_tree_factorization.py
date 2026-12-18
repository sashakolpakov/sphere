"""Read a transposition tree on the actual cosets of the free registered chart."""

from verify_detached_sextuple_returns import (
    add_returns, check_action, cyclic_reduce, cycles, detached, eliminate_short_rows, site, then,
)
from verify_registered_permutation_returns import add_boundaries


def spine_paths(original, registration):
    k = len(registration)
    j = then(original[1], original[2])
    paths = []
    for i in range(k):
        def dart(role, colour, sign):
            d = 3 * site(role, i, registration) + colour
            return d if sign > 0 else j[d]

        stem = [dart(17, 0, -1), dart(1, 2, -1)]
        back = [dart(22, 2, -1), dart(1, 1, -1), 168*k + 14*i + 5,
                dart(1, 0, -1), dart(17, 2, -1), dart(7, 2, -1)]
        paths.append((stem, back, dart(13, 2, 1)))
    return paths


def install(source, names, factors):
    e, r, t, labels = source
    j = then(r, t)
    tree = {d for stem, back, _ in names for edge in stem + back for d in (edge, j[edge])}
    rotation = {}
    for face in cycles(then(r, e)):
        active = [d for d in face if d in tree]
        rotation.update(zip(active, active[1:] + active[:1]))
    stations = [stem[0] for stem, _, _ in names]
    assert len(factors) == len(stations)-1
    return install_contour_units(source, rotation, stations, factors)


def install_contour_units(source, rotation, stations, factors):
    j = then(source[1], source[2])
    cut = add_boundaries(source, rotation)
    e, r, t, labels = cut
    offset = len(source[0])
    out = {d: offset + 2*i for i, d in enumerate(sorted(rotation))}
    station_at = {d: i for i, d in enumerate(stations)}
    tour, visited, d = [], set(), stations[0]
    while d not in visited:
        visited.add(d)
        if d in station_at:
            tour.append(station_at[d])
        d = j[rotation[d]]
    k = len(stations)
    assert len(visited) == len(rotation) and tour == list(range(k))

    # Store the native interval at an active station as (alpha0, alpha1, beta0, beta1).
    inventories = []
    tracks = [[] for _ in stations]
    last_label = max(labels)
    permutation = list(range(k))
    for u, v in factors:
        permutation = [v if i == u else u if i == v else i for i in permutation]
        intervals = {}
        for i in (u, v):
            a0, a1, b0, b1 = interval = tuple(range(len(e), len(e) + 4))
            intervals[i] = interval
            tracks[i].append(interval)
            r.extend((a1, a0, b1, b0))
            e.extend((b0, None, a0, None))
            t.extend((None,) * 4)
            labels.extend((None,) * 4)
        for i, h in ((u, v), (v, u)):
            last_label += 1
            for a, b in zip(intervals[i][:2], intervals[h][2:]):
                t[a], t[b] = b, a
                labels[a], labels[b] = last_label, -last_label
        inventories.append(intervals)
    assert permutation == [(i-1) % k for i in range(k)]
    for i, d in enumerate(stations):
        tail = out[d] + 1
        for _, a1, _, b1 in tracks[i]:
            e[tail], e[a1] = a1, tail
            tail = b1
        head = out[rotation[d]]
        e[tail], e[head] = head, tail
    return cut, inventories


def verify(registration, factors):
    k = len(registration)
    original = detached(registration)
    source = add_returns(original, registration)
    paths = spine_paths(original, registration)
    result, inventories = install(source, paths, factors)
    e, r, t, labels = result
    check_action(result)
    assert len(e) == 222*k - 8
    j = then(r, t)
    pos = {d: (i, h) for i, face in enumerate(cycles(then(r, e))) for h, d in enumerate(face)}
    exposed = [None] * k
    for i, (_, _, x) in enumerate(paths):
        exposed[registration[i]] = pos[j[x]][0]
    assert len(set(exposed)) == k
    ports = [[] for _ in range(k)]
    for (u, v), intervals in zip(factors, inventories):
        for i, h in ((u, v), (v, u)):
            candidates = [d for d in intervals[i][:2]
                          if (pos[d][0], pos[j[d]][0]) == (exposed[i], exposed[h])]
            assert len(candidates) == 1
            ports[i].append((pos[candidates[0]][1], h))
    if all(u == 0 for u, _ in factors):
        assert [h for _, h in sorted(ports[0])] == list(range(1, k))

    old_limit = max(source[-1])
    old_rows = [cyclic_reduce(source[-1][d] for d in orbit)
                for orbit in cycles(then(source[2], source[0]))]
    images, residual = eliminate_short_rows(old_limit, old_rows)
    assert not residual

    def evaluate(d):
        name = labels[d]
        if abs(name) > old_limit:
            return name
        return images[abs(name)] * (1 if name > 0 else -1)

    for i, (_, _, x) in enumerate(paths):
        # Reverse access through the original opposite stem corners.
        a, b = 18*i + 5, 168*k + 14*i + 7
        assert pos[x][0] == pos[a][0] and pos[j[a]][0] == pos[b][0]
        assert pos[j[b]][0] == exposed[i] and evaluate(a) == -evaluate(b)

    new_rows = [cyclic_reduce(evaluate(d) for d in orbit)
                for orbit in cycles(then(t, e)) if orbit[0] >= len(source[0])]
    assert all(all(abs(letter) > old_limit for letter in row) for row in new_rows)
    images, residual = eliminate_short_rows(max(labels), new_rows)
    assert not residual and not any(images[old_limit+1:])


if __name__ == "__main__":
    for pi in ([0], [1, 0], [3, 2, 0, 4, 1], [5, 0, 9, 3, 4, 8, 7, 2, 1, 6]):
        verify(pi, [(0, i) for i in range(len(pi)-1, 0, -1)])
        verify(pi, [(i, i+1) for i in range(len(pi)-1)])
    print("Verified both neutral factorization trees, the basis, and the accessed corners.")
