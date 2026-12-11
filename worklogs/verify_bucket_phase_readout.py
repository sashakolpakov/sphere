"""Decode the time interval of every spatial station from an unordered set of path edges."""

from collections import defaultdict
from itertools import pairwise

from verify_green_gap_limb_linking import boundary_vertices
from verify_repeated_registered_rear_clasps import repeated_clasps


def route_between(mesh, circle, start, end):
    walk = boundary_vertices(mesh, circle)
    k = next(i for i, (x, _) in enumerate(walk) if x == start)
    rotated = circle[k:] + circle[:k]
    j = next(i for i, (x, _) in enumerate(boundary_vertices(mesh, rotated)) if x == end)
    return rotated[:j], rotated[j:]


def check_phases(n, starts, order, cuts):
    """Test the compressed record on a schedule with at least two writes per bucket."""
    stats = []
    mesh, p, rows, rings, sizes, _, _ = repeated_clasps(
        n,
        starts,
        order,
        detach_mount=False,
        bucket_splits=cuts,
        report_split=stats.append,
    )
    w = p["w"]
    groups = [sum(c <= i for c in cuts) for i in range(len(order))]
    mounts = []
    # Both selectable paths pass through the same two poles. Their common
    # spatial segment contains the three original green cuff edges.
    for k in sorted(set(groups)):
        indices = [i for i, g in enumerate(groups) if g == k]
        if len(indices) > 1:
            occupied = [
                {a for a, b in boundary_vertices(mesh, rings[3 * i + 1])}
                for i in indices
            ]
            (m,) = set.intersection(*occupied) - {w}
        else:
            raise ValueError("This fixture uses two donor circuits to locate a bucket.")
        mounts.append(m)
    assert mounts[-1] == p["m"] and len(set(mounts)) == len(mounts)
    union = set()
    for i, k in enumerate(groups):
        zero, one = [
            route_between(mesh, rings[3 * i + j], w, mounts[k]) for j in (1, 2)
        ]
        (common,) = [a for a, b in zip(zero, one, strict=True) if a == b]
        assert not union.intersection(e for e, _ in common)
        union.update(e for e, _ in common)
    # Only these edge IDs, the two rails, and the green station marks are used below.
    adjacency = defaultdict(set)
    for e in union:
        a, b = [mesh.edge(e).vertex(i).index() for i in (0, 1)]
        adjacency[a].add(b)
        adjacency[b].add(a)
    hubs = {w, *mounts}
    unvisited = set(adjacency) - hubs
    pieces = []
    while unvisited:
        first = unvisited.pop()
        part, stack = {first}, [first]
        while stack:
            a = stack.pop()
            assert len(adjacency[a]) == 2
            others = adjacency[a] & unvisited
            stack.extend(others)
            part.update(others)
            unvisited.difference_update(others)
        ends = set.union(*(adjacency[a] for a in part)) & hubs
        assert w in ends and len(ends) == 2
        (m,) = ends - {w}
        pieces.append((mounts.index(m), part))
    assert len(pieces) == len(order)
    lo, hi = min(order), max(order)
    rail = []
    for j in range(lo, hi):
        t = mesh.tetrahedron(rows[f"front {j}"])
        pair = [t.vertex(i).index() for i in (2, 3)]
        if rail:
            assert rail[-1] == pair[0]
        else:
            rail.append(pair[0])
        rail.append(pair[1])
    assert len(set(rail)) == len(rail)
    graph = defaultdict(set)
    for e in mesh.edges():
        a, b = [e.vertex(i).index() for i in (0, 1)]
        graph[a].add(b)
        graph[b].add(a)
    rank = {rail[j - lo] for j in order}
    assert len(rank) == len(order)
    answer = []
    for vertex in rail:
        if vertex in rank:
            matches = [k for k, part in pieces if graph[vertex] & part]
            assert len(matches) == 1
            answer.extend(matches)
    assert answer == [groups[order.index(j)] for j in sorted(order)]
    chain = [b in graph[a] for a, b in pairwise(mounts)]
    assert all(chain)
    print(
        "milestones",
        sizes,
        "refunded splits",
        stats,
        "spatial order of bucket IDs",
        answer,
        "consecutive material pole edges",
        chain,
        flush=True,
    )
    return mesh, sizes, stats, answer, chain


if __name__ == "__main__":
    check_phases(
        104,
        tuple(1 + 8 * i for i in range(8)),
        (81, 73, 69, 85, 89, 77, 97, 93),
        (2, 4, 6),
    )
