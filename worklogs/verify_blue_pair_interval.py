"""Verify the relative interval exchange and the blue pair in a parameter ball."""

from collections import defaultdict
from itertools import combinations, pairwise

from verify_doubled_fan_pair_merger import R, join_named


def ball_boundary(cells):
    tri = R.Triangulation3()
    tri.newTetrahedra(len(cells))
    faces = defaultdict(list)
    for i, cell in enumerate(cells):
        for j in range(4):
            faces[frozenset(cell[:j] + cell[j + 1:])].append((i, j))
    for embeddings in faces.values():
        assert len(embeddings) in (1, 2)
        if len(embeddings) == 2:
            join_named(tri, cells, *embeddings)
    assert tri.isBall()
    return {face for face, embeddings in faces.items() if len(embeddings) == 1}


def split_centre(cells, a, b):
    rim = ["k", a, "bottom", b, "k"]
    barrier = {frozenset(edge) for edge in pairwise(rim)}
    link = [frozenset(cell) - {"Z"} for cell in cells if "Z" in cell]
    by_edge = defaultdict(list)
    for i, face in enumerate(link):
        for edge in combinations(face, 2):
            by_edge[frozenset(edge)].append(i)
    assert barrier <= by_edge.keys()
    assert all(len(sides) == 2 for sides in by_edge.values())
    components = {}
    for i in range(len(link)):
        if i in components:
            continue
        colour = len(set(components.values()))
        pending = [i]
        while pending:
            current = pending.pop()
            if current in components:
                continue
            components[current] = colour
            for edge in combinations(link[current], 2):
                key = frozenset(edge)
                if key not in barrier:
                    pending.extend(by_edge[key])
    assert set(components.values()) == {0, 1}
    out = [cell for cell in cells if "Z" not in cell]
    for i, face in enumerate(link):
        out.append((f"Z{components[i]}", *sorted(face)))
    for u, v in pairwise(rim):
        out.extend([("Z0", "w", u, v), ("Z1", "w", u, v)])
    return out


def induced(cells, vertices):
    return {
        frozenset(simplex)
        for cell in cells
        for size in range(1, 5)
        for simplex in combinations([v for v in cell if v in vertices], size)
    }


def check(n):
    names = [f"q{i}" for i in range(n)]
    run = names[:-1]
    edges = list(pairwise(names + names[:1]))
    outside = [("Z", "bottom", u, v) for u, v in edges]
    run_edges = set(pairwise(run))
    outside.extend(("Z", "top", u, v) for u, v in edges if (u, v) not in run_edges)
    old = list(outside)
    new = list(outside)
    for u, v in pairwise(run):
        old.extend([("Z", "top", u, v), ("top", "k", u, v)])
        new.append(("Z", "k", u, v))
    new.extend(("Z", "top", "k", q) for q in (run[0], run[-1]))
    boundary = ball_boundary(old)
    assert ball_boundary(new) == boundary
    blue = {"k", *names}
    initial = induced(old, blue)
    assert induced(new, blue) == initial
    tested = 0
    for a, b in combinations(run[1:-1], 2):
        final = split_centre(new, a, b)
        assert ball_boundary(final) == boundary
        extra = induced(final, blue | {"w"}) - initial
        assert extra == {
            frozenset(s) for s in (("w",), ("w", "k"), ("w", a), ("w", b),
                                  ("w", "k", a), ("w", "k", b))
        }
        assert initial <= induced(final, blue | {"w"})
        red = induced(final, {"top", "bottom", "Z0", "Z1"})
        assert sorted(map(len, red)) == [1, 1, 1, 1, 2, 2, 2]
        assert all(frozenset(("bottom", z)) in red for z in ("Z0", "Z1"))
        assert len(final) == len(new) + 8
        tested += 1
    return tested


if __name__ == "__main__":
    print(f"Verified {sum(check(n) for n in (7, 10, 15))} independent endpoint pairs.")
