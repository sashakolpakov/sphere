"""Build the compressed branched annulus itself and check its station cuffs."""

from itertools import product

import regina


REVERSE = regina.Perm3(0, 2, 1)


def bank_segments(degree, batches):
    successor = [(i + 1) % degree for i in range(degree)]
    predecessor = [(i - 1) % degree for i in range(degree)]
    start = [0] * degree
    segments = []
    events = []
    retired = set()
    for time, batch in enumerate(batches, 1):
        selected = set(batch)
        assert selected and len(selected) == len(batch) and not retired & selected
        assert all(predecessor[i] not in selected for i in batch)
        assert degree - len(retired) - len(batch) >= 2
        swaps = [(predecessor[i], i, successor[i]) for i in batch]
        for previous, site, following in swaps:
            for x in (previous, site):
                segments.append((x, successor[x], start[x], time))
                start[x] = time
            successor[previous] = following
            predecessor[following] = previous
            successor[site] = predecessor[site] = site
            events.append((time, previous, site))
        retired.update(selected)
    end = len(batches) + 1
    segments.extend((x, successor[x], start[x], end) for x in range(degree))
    return segments, events, retired


def cone_polygon(surface, rim):
    fan = [surface.newTriangle() for _ in rim]
    for i, triangle in enumerate(fan):
        triangle.join(1, fan[(i + 1) % len(fan)], REVERSE)
    return dict(zip(rim, fan, strict=True))


def check(degree, batches):
    segments, events, retired = bank_segments(degree, batches)
    left = [[] for _ in range(degree)]
    right = [[] for _ in range(degree)]
    for x, y, lo, hi in segments:
        left[y].append((lo, hi))
        right[x].append((lo, hi))
    surface = regina.Triangulation2()
    left_charts = []
    right_charts = []
    for a, b in zip(left, right, strict=True):
        # Counterclockwise traversal of each half of a cut sheet rectangle.
        lhs = cone_polygon(surface, ["bottom", "station", "top", *sorted(a, reverse=True)])
        rhs = cone_polygon(surface, ["bottom", *sorted(b), "top", "station"])
        lhs["station"].join(0, rhs["station"], REVERSE)
        left_charts.append(lhs)
        right_charts.append(rhs)
    for x, y, lo, hi in segments:
        right_charts[x][lo, hi].join(0, left_charts[y][lo, hi], REVERSE)

    assert surface.isValid() and surface.isConnected() and surface.isOrientable()
    assert surface.eulerChar() == -len(retired)
    assert surface.countBoundaryComponents() == 2 + len(retired)
    assert surface.size() == 8 * degree + 4 * len(retired)
    roots = [chart["station"] for chart in left_charts]
    bottom = {triangle.vertex(1).boundaryComponent().index() for triangle in roots}
    tops = [triangle.vertex(2).boundaryComponent().index() for triangle in roots]
    assert len(bottom) == 1 and bottom.isdisjoint(tops)
    assert len({tops[i] for i in retired}) == len(retired)
    active = {tops[i] for i in range(degree) if i not in retired}
    assert len(active) == 1 and active.isdisjoint(tops[i] for i in retired)

    ends = {(x, hi): right_charts[x][lo, hi].vertex(2).index()
            for x, _, lo, hi in segments}
    branched = set()
    for time, previous, site in events:
        vertex = ends[previous, time]
        assert vertex == ends[site, time] and vertex not in branched
        branched.add(vertex)
    return surface.size()


def main():
    count = largest = 0
    for m in range(2, 7):
        for word in product(range(3), repeat=m):
            batches = [[2 * i for i, value in enumerate(word) if value == colour]
                       for colour in range(3)]
            largest = max(largest, check(2 * m, [batch for batch in batches if batch]))
            count += 1
    print(f"{count} branched annulus covers checked; largest surface: {largest} triangles")


if __name__ == "__main__":
    main()
