"""Order the crossing ends of a two-coloured planar rotation system."""


def _orbits(successor):
    seen = set()
    for first in successor:
        if first in seen:
            continue
        cycle = []
        dart = first
        while dart not in seen:
            seen.add(dart)
            cycle.append(dart)
            dart = successor[dart]
        yield cycle


def _connected_parts(across, rotate):
    seen = set()
    for first in across:
        if first in seen:
            continue
        stack = [first]
        part = []
        seen.add(first)
        while stack:
            dart = stack.pop()
            part.append(dart)
            for other in (across[dart], rotate[dart]):
                if other not in seen:
                    seen.add(other)
                    stack.append(other)
        yield part


def _join_colour(across, rotate, pole, selected):
    """Insert bookkeeping edges inside faces until this colour is connected."""
    parent = {p: p for p in pole.values() if selected(p)}

    def root(p):
        while p != parent[p]:
            parent[p] = parent[parent[p]]
            p = parent[p]
        return p

    for a, b in across.items():
        if selected(pole[a]) and selected(pole[b]):
            parent[root(pole[a])] = root(pole[b])
    while len({root(p) for p in parent}) > 1:
        faces = {d: rotate[across[d]] for d in across}
        for face in _orbits(faces):
            corners = (d for d in face if selected(pole[d]))
            a = next(corners, None)
            if a is None:
                continue
            b = next((d for d in corners if root(pole[d]) != root(pole[a])), None)
            if b is not None:
                break
        else:
            return False
        before = {v: k for k, v in rotate.items()}
        u, v = object(), object()
        across[u], across[v] = v, u
        pole[u], pole[v] = pole[a], pole[b]
        rotate[before[a]], rotate[u] = u, a
        rotate[before[b]], rotate[v] = v, b
        parent[root(pole[a])] = root(pole[b])
    return True


def crossing_order(across, rotate, pole, shore, ends):
    """Return the cyclic order of the crossing ends on the zero shore.

    'ends' has one dart at the zero pole of each bichromatic edge. Rotations
    of separate spherical components may be placed independently. The
    auxiliary arcs never become sites of the signed array.
    """
    answer = []
    for part in _connected_parts(across, rotate):
        first = next((d for d in part if d in ends), None)
        if first is None:
            continue
        adj = {d: across[d] for d in part}
        rot = {d: rotate[d] for d in part}
        at = {d: pole[d] for d in part}
        for selected in (lambda p: p not in shore, lambda p: p in shore):
            if not _join_colour(adj, rot, at, selected):
                return None
        dart = first
        order = []
        while not order or dart != first:
            order.append(dart)
            dart = rot[dart]
            while (at[dart] in shore) == (at[adj[dart]] in shore):
                dart = rot[adj[dart]]
        assert set(order) == set(part).intersection(ends)
        answer.extend(order)
    return answer
