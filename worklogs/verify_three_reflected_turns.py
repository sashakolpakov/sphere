"""Verify local rotations and the deletion rule for three reflected turns."""

from collections import defaultdict


def local(m, t, side):
    """Return the endpoint index for a supplementary turn, or None."""
    return tuple(j if j != i else None for i in range(m) for j in [(t - i - side) % m])


def check_chart(m, t, keep):
    # At B_i read K, extra K, main, extra M, M. At C_i read M, main, K.
    edges = {}
    orders = [[] for _ in range(2 * m)]

    def join(a, b):
        assert a not in edges and b not in edges and a != b
        edges[a], edges[b] = b, a
        for v, slot in (a, b):
            orders[v].append(slot)

    for i in range(m):
        join((i, 0), (m + i, 4))
        join((i, 4), (m + (i + 1) % m, 0))
        join((i, 2), (m + (t - i) % m, 2))
    for side, slot in enumerate((1, 3)):
        for i, j in enumerate(local(m, t, side)):
            if j is None:
                assert i not in keep[side]
                continue
            assert (i in keep[side]) == (j in keep[side])
            if i < j and i in keep[side]:
                join((i, slot), (j, slot))

    rotation = {}
    for v, slots in enumerate(orders):
        slots.sort()
        for a, b in zip(slots, slots[1:] + slots[:1]):
            rotation[v, a] = (v, b)
    remaining = set(edges)
    faces = 0
    while remaining:
        start = x = next(iter(remaining))
        faces += 1
        while x in remaining:
            remaining.remove(x)
            x = rotation[edges[x]]
        assert x == start
    assert 2 * m - len(edges) // 2 + faces == 2


def closed(vertices, turns):
    # Parallel edges of different types are retained separately.
    graph = defaultdict(list)
    for turn in turns:
        for x, y in turn.items():
            assert x != y and turn[y] == x
            graph[x].append(y)
    keep = set()
    pending = set(vertices)
    while pending:
        comp = set()
        stack = [next(iter(pending))]
        while stack:
            x = stack.pop()
            if x in comp:
                continue
            comp.add(x)
            pending.remove(x)
            stack.extend(graph[x])
        if all(len(graph[x]) == 2 for x in comp):
            keep.update(comp)
    return keep


def check_layer(m, compatible):
    vertices = {(a, b) for a in range(m) for b in range(m)}
    schedules = []
    # Row index b, column index -a. Choose either common diagonal
    # K omissions or all local K omissions at index zero.
    for chart in range(2):
        for v in range(m):
            t = ((-1) ** chart * 2 * v if compatible else 0) % m
            line = [(v, i) if not chart else ((-i) % m, v) for i in range(m)]
            schedules.append((chart, line, t))
    kept = []
    for side in range(2):
        turns = [{}, {}]
        for chart, line, t in schedules:
            for i, j in enumerate(local(m, t, side)):
                if j is not None:
                    turns[chart][line[i]] = line[j]
        keep = closed(vertices, turns)
        assert (len(keep) == m * (m - 1)) == compatible
        kept.append(keep)
    orders = {}
    for chart, line, t in schedules:
        selected = [{i for i, x in enumerate(line) if x in group} for group in kept]
        check_chart(m, t, selected)
        for i, x in enumerate(line):
            slots = ["L", "K"]
            if i in selected[0]:
                slots.append("k")
            slots.append("main")
            if i in selected[1]:
                slots.append("m")
            slots.append("M")
            orders[x, chart] = slots if not chart else slots[::-1]
    assert all(orders[x, 0] == orders[x, 1][::-1] for x in vertices)


def main():
    charts = 0
    for m in range(1, 32, 2):
        for t in range(m):
            check_chart(
                m,
                t,
                [
                    {i for i, j in enumerate(local(m, t, s)) if j is not None}
                    for s in range(2)
                ],
            )
            charts += 1
        if m > 1:
            check_layer(m, True)
            check_layer(m, False)
    digon = {0: 1, 1: 0}
    assert closed({0, 1}, [digon, digon]) == {0, 1}
    print(f"Verified {charts} full charts, 30 layers and the digon rule.")


if __name__ == "__main__":
    main()
