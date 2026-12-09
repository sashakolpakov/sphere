"""Recognize closed 3-manifold face pairings in linear time on an explicit input."""
import json
import sys
from itertools import combinations

# Each face slot 4*t + f contains the target tetrahedron and a permutation p of
# (0,1,2,3). The opposite face is p[f]. No consistent choice of orientation is needed.
EDGES = tuple(combinations(range(4), 2))
EDGE_ID = {edge: i for i, edge in enumerate(EDGES)}


def recognize(gluing):
    """Return the link Euler characteristics and edge reversals of a complete pairing."""
    if not gluing or len(gluing) % 4:
        raise ValueError("Expected four face records for each tetrahedron.")
    size = len(gluing) // 4
    for i, (u, p) in enumerate(gluing):
        if not isinstance(u, int) or not 0 <= u < size or sorted(p) != [0, 1, 2, 3]:
            raise ValueError(f"Invalid target or vertex map at face slot {i}.")
        other = 4 * u + p[i % 4]
        if other == i:
            raise ValueError(f"Face slot {i} is paired to itself.")
        v, q = gluing[other]
        if v != i // 4 or len(q) != 4 or any(q[p[k]] != k for k in range(4)):
            raise ValueError(f"Nonreciprocal pairing at face slot {i}.")

    components = 0
    visited = bytearray(size)
    for seed in range(size):
        if visited[seed]:
            continue
        components += 1
        visited[seed] = 1
        stack = [seed]
        while stack:
            t = stack.pop()
            for u, _ in gluing[4*t:4*t+4]:
                if not visited[u]:
                    visited[u] = 1
                    stack.append(u)

    # Each tetrahedral corner supplies one triangular link face. Connected
    # components of the corner adjacency graph are the primal vertices.
    vertex = [-1] * (4 * size)
    link_faces = []
    for first in range(len(vertex)):
        if vertex[first] >= 0:
            continue
        index = len(link_faces)
        vertex[first] = index
        stack = [first]
        faces = 0
        while stack:
            t, v = divmod(stack.pop(), 4)
            faces += 1
            for f in range(4):
                if f != v:
                    u, p = gluing[4 * t + f]
                    corner = 4 * u + p[v]
                    if vertex[corner] < 0:
                        vertex[corner] = index
                        stack.append(corner)
        link_faces.append(faces)

    # Follow a choice of direction around each primal edge, keeping its two
    # endpoints ordered. A full circuit exchanges them exactly for a reversal.
    seen = bytearray(6 * size)
    link_vertices = [0] * len(link_faces)
    reversed_edges = []
    edges = 0
    for start in range(size):
        for edge_id, (a, b) in enumerate(EDGES):
            slot = 6 * start + edge_id
            if seen[slot]:
                continue
            edges += 1
            t, x, y = start, a, b
            face = next(v for v in range(4) if v != a and v != b)
            while not seen[slot]:
                seen[slot] = 1
                t, p = gluing[4 * t + face]
                x, y = p[x], p[y]
                face = 6 - x - y - p[face]
                slot = 6 * t + EDGE_ID[min(x,y), max(x,y)]
            link_vertices[vertex[4 * start + a]] += 1
            if x == a:
                link_vertices[vertex[4 * start + b]] += 1
            else:
                reversed_edges.append((start, a, b))

    euler = [v - f // 2 for v, f in zip(link_vertices, link_faces)]
    return {"is_closed_manifold": not reversed_edges and all(chi == 2 for chi in euler),
            "components": components, "tetrahedra": size, "edges": edges, "link_euler": euler,
            "reversed_edges": reversed_edges}


if __name__ == "__main__":
    print(json.dumps(recognize(json.load(sys.stdin))))
