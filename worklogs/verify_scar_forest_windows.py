"""Measure native forests joining the disk shores of a printed rear rose."""

from argparse import ArgumentParser
from collections import defaultdict, deque
from itertools import combinations, pairwise
from random import Random

from verify_printed_rose_exterior_disks import independent_orders, template_disk
from verify_split_guard_ear_sequence import construct


class Components:
    def __init__(self):
        self.parent = {}

    def root(self, node):
        parent = self.parent
        parent.setdefault(node, node)
        while node != parent[node]:
            parent[node] = parent[parent[node]]
            node = parent[node]
        return node

    def join(self, a, b):
        first, second = self.root(a), self.root(b)
        if first == second:
            return False
        self.parent[second] = first
        return True


def cut_interface(tri, red, disks, *, with_segments=False):
    """Return the native interface graph after cutting and contracting the shores."""
    cut_faces = {}
    for row, faces in enumerate(disks):
        for face in faces:
            red_corners = sum(face.vertex(j).index() in red for j in range(3))
            if 0 < red_corners < 3:
                assert face.index() not in cut_faces
                cut_faces[face.index()] = row

    sectors = Components()
    segments = []
    for tet in tri.tetrahedra():
        colours = [tet.vertex(j).index() in red for j in range(4)]
        for side in range(4):
            vertices = [j for j in range(4) if j != side]
            face = tet.triangle(side).index()
            ends = []
            for a, b in combinations(vertices, 2):
                if colours[a] == colours[b]:
                    continue
                corner = (tet.index(), a, b)
                ends.append(corner)
                if face not in cut_faces:
                    gluing = tet.adjacentGluing(side)
                    other = tet.adjacentTetrahedron(side).index()
                    sectors.join(corner, (other, *sorted((gluing[a], gluing[b]))))
            if ends:
                assert len(ends) == 2
                segments.append((face, *ends))

    shores = Components()
    row_ends = defaultdict(set)
    for face, a, b in segments:
        if face in cut_faces:
            a, b = sectors.root(a), sectors.root(b)
            shores.join(a, b)
            row_ends[cut_faces[face]].update((a, b))
    terminals = set()
    labels = {}
    for row in range(len(disks)):
        two = {shores.root(v) for v in row_ends[row]}
        assert len(two) == 2 and two.isdisjoint(terminals)
        terminals.update(two)
        labels.update(dict.fromkeys(two, row))

    graph = defaultdict(dict)
    endpoints = {}
    for face, a, b in segments:
        if face not in cut_faces:
            a, b = (shores.root(sectors.root(v)) for v in (a, b))
            if with_segments:
                endpoints[face] = (a, b)
            if a != b:
                # A parallel segment is unnecessary in a forest. Keep one true face.
                graph[a][b] = face
                graph[b][a] = face
    if with_segments:
        return graph, labels, endpoints
    return graph, terminals


def forest_costs(graph, terminals):
    """Construct nested feasible forests. Record the distinct segments at each merge."""
    queue = deque(sorted(terminals))
    owner = {v: v for v in queue}
    parent = dict.fromkeys(queue)
    depth = dict.fromkeys(queue, 0)
    contacts = []
    while queue:
        a = queue.popleft()
        for b in graph[a]:
            if b not in owner:
                owner[b] = owner[a]
                parent[b] = a
                depth[b] = depth[a] + 1
                queue.append(b)
            elif a < b and owner[a] != owner[b]:
                contacts.append((depth[a] + depth[b] + 1, a, b))

    def to_root(v):
        path = [v]
        while parent[v] is not None:
            v = parent[v]
            path.append(v)
        return path

    components = Components()
    chosen_faces = set()
    count = len(terminals)
    costs = {count: 0}
    for _, a, b in sorted(contacts):
        if components.root(owner[a]) == components.root(owner[b]):
            continue
        path = to_root(a)[::-1] + to_root(b)
        for u, v in pairwise(path):
            if components.join(u, v):
                face = graph[u][v]
                assert face not in chosen_faces
                chosen_faces.add(face)
        count -= 1
        costs[count] = len(chosen_faces)
        if count == 1:
            break
    assert count == 1
    return costs


def short_target_orders(width, seed):
    rng = Random(seed)
    a = list(range(width))
    b = a.copy()
    rng.shuffle(a)
    rng.shuffle(b)
    jobs = []
    for i in range(width):
        target = 6 * (2 * width - 1 - i)
        jobs.extend(((3 * a[i], target), (3 * (width + b[i]), target + 3)))
    return 4 * width, jobs


def check(width, seed, short_target):
    orders = short_target_orders if short_target else independent_orders
    tri, names, history = construct(None, split=False, sites_jobs=orders(width, seed))
    m = len(history)
    red = {names["t"], *(names[f"time{i}"] for i in range(m))}
    disks, seen = [], set()
    for row in range(m):
        disk, vertices = template_disk(tri, names, history, row, red)
        assert vertices & seen <= {("v", names["m"])}
        seen.update(vertices)
        disks.append(disk)
    graph, terminals = cut_interface(tri, red, disks)
    costs = forest_costs(graph, terminals)
    print(f"{m} rows, {tri.size()} raw tetrahedra, {len(terminals)} shores")
    for c in sorted({2 * m, 3 * m // 2, m, max(1, 3 * m // 4), max(1, m // 2), 1}, reverse=True):
        print(f"{c} windows: {costs[c]} forest segments")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=4)
    parser.add_argument("--seed", type=int, default=3)
    parser.add_argument("--short-target", action="store_true")
    args = parser.parse_args()
    if args.width < 1:
        parser.error("width must be positive")
    check(args.width, args.seed, args.short_target)
