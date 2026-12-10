#!/usr/bin/env python3
"""Check ready-tile routes for monotone subsequences of doubled chords.

This is an oriented polygonal-disk checker, not a tetrahedron verifier.
Each cap starts as one polygon with two ordered intervals of twin packets.
At each step one cap cuts along a shortest usable tile path through the
first twin feet and merges through the second; the other cap does the
opposite.  Crossed old interfaces are subdivided and made unusable.
Every traversed daughter receives a new usable edge to its bank's new
compression-disk polygon.  The merger is one new rectangle.  Optional
--keep-tails retains BOTH halves of every crossed internal interface,
conditional on the separately supplied guard-window geometry.

We check the actual polygon edge pairings, disk topology, common remaining
rim, foot ownership, monotone-tail custody, and the seven-tile route bound.
Additional arbitrary schedules have no imposed length bound or monotone
tail assertion.  Unselected packets are retained.  No meshing or sphere-
recognition claim is made here; the ready-tile relative replacement and
the guard-window budget are separate premises.
Standard library only.  Run with python3 -B.
"""

from __future__ import annotations

import argparse
from collections import Counter, deque
from itertools import combinations
import random


Foot = tuple[int, int, int]  # interval, packet index, twin (0 or 1)


class Cap:
    def __init__(self, left: int, right: int, keep_tails: bool = False):
        self.faces: dict[int, list[int]] = {}
        self.feet: dict[Foot, int] = {}
        self.active: set[int] = set()
        self.keep_tails = keep_tails
        self.next_edge = 1
        self.next_face = 0
        rim = []
        for side, size in enumerate((left, right)):
            for i in range(size):
                for twin in range(2):
                    edge = self.edge()
                    self.feet[side, i, twin] = edge
                    rim.extend((edge, self.edge()))  # private gap after a foot
        self.face(rim)

    def edge(self) -> int:
        edge = self.next_edge
        self.next_edge += 1
        return edge

    def face(self, boundary: list[int]) -> int:
        assert len(boundary) >= 2
        face = self.next_face
        self.next_face += 1
        self.faces[face] = boundary
        return face

    def incidence(self) -> dict[int, list[tuple[int, int]]]:
        result: dict[int, list[tuple[int, int]]] = {}
        for f, boundary in self.faces.items():
            for i, signed in enumerate(boundary):
                result.setdefault(abs(signed), []).append((f, i))
        return result

    def owners(self) -> dict[Foot, int]:
        incidence = self.incidence()
        return {foot: incidence[e][0][0] for foot, e in self.feet.items()}

    def route(self, a: Foot, b: Foot) -> tuple[list[int], list[int]]:
        incidence = self.incidence()
        start = incidence[self.feet[a]][0][0]
        target = incidence[self.feet[b]][0][0]
        adjacency: dict[int, list[tuple[int, int]]] = {
            f: [] for f in self.faces
        }
        for e in sorted(self.active):
            (f, _), (g, _) = incidence[e]
            adjacency[f].append((g, e))
            adjacency[g].append((f, e))
        predecessor = {start: None}
        queue = deque([start])
        while queue and target not in predecessor:
            f = queue.popleft()
            for g, e in adjacency[f]:
                if g not in predecessor:
                    predecessor[g] = (f, e)
                    queue.append(g)
        assert target in predecessor, (a, b, "usable chart disconnected")
        vertices, edges = [target], []
        while vertices[-1] != start:
            previous, edge = predecessor[vertices[-1]]
            vertices.append(previous)
            edges.append(edge)
        return vertices[::-1], edges[::-1]

    def cut(self, a: Foot, b: Foot, bound: int | None = 7) -> int:
        path, interfaces = self.route(a, b)
        if bound is not None:
            assert len(path) <= bound, (len(path), a, b)
        ea, eb = self.feet.pop(a), self.feet.pop(b)
        crossings = [ea, *interfaces, eb]
        halves = {e: (self.edge(), self.edge()) for e in crossings}
        # The split is simultaneous on both occurrences of each interface.
        for f, boundary in list(self.faces.items()):
            new = []
            for signed in boundary:
                if abs(signed) not in halves:
                    new.append(signed)
                else:
                    x, y = halves[abs(signed)]
                    new.extend((x, y) if signed > 0 else (-y, -x))
            self.faces[f] = new
        self.active.difference_update(interfaces)
        if self.keep_tails:
            for edge in interfaces:
                self.active.update(halves[edge])
        forward_bank, backward_bank = [], []
        for j, f in enumerate(path):
            boundary = self.faces.pop(f)
            corners = []
            for edge in (crossings[j], crossings[j + 1]):
                x, y = halves[edge]
                # The corner at the midpoint is after x (positive) or -y.
                first_half = x if x in boundary else -y
                corners.append((boundary.index(first_half) + 1) % len(boundary))
            entry, exit_ = corners
            cyclic = boundary[entry:] + boundary[:entry]
            distance = (exit_ - entry) % len(boundary)
            assert 0 < distance < len(boundary)
            first, second = self.edge(), self.edge()  # both entry to exit
            self.face(cyclic[:distance] + [-first])
            self.face(cyclic[distance:] + [second])
            forward_bank.append(first)
            backward_bank.append(second)
        # Each new polygon closes one whole cut bank.  Its other edge is
        # on the new rim.  Only these NEW interfaces are declared usable.
        self.face(forward_bank + [self.edge()])
        self.face([-e for e in reversed(backward_bank)] + [self.edge()])
        self.active.update(forward_bank + backward_bank)
        self.validate(expected_components=2)
        return len(path)

    def merge(self, a: Foot, b: Foot) -> None:
        incidence = self.incidence()
        ea, eb = self.feet.pop(a), self.feet.pop(b)
        fa, ia = incidence[ea][0]
        fb, ib = incidence[eb][0]
        assert self.face_components()[fa] != self.face_components()[fb]
        sa, sb = self.faces[fa][ia], self.faces[fb][ib]
        self.face([-sa, self.edge(), -sb, self.edge()])
        self.active.update((ea, eb))
        self.validate(expected_components=1)

    def face_components(self) -> dict[int, int]:
        adjacency = {f: [] for f in self.faces}
        for occurrences in self.incidence().values():
            if len(occurrences) == 2:
                (f, _), (g, _) = occurrences
                adjacency[f].append(g)
                adjacency[g].append(f)
        component = {}
        for f in self.faces:
            if f in component:
                continue
            component[f] = f
            queue = [f]
            while queue:
                v = queue.pop()
                for w in adjacency[v]:
                    if w not in component:
                        component[w] = f
                        queue.append(w)
        return component

    def boundary_cycles(self) -> list[list[int]]:
        incidence = self.incidence()
        boundary = {
            occurrences[0]
            for occurrences in incidence.values()
            if len(occurrences) == 1
        }
        cycles = []
        while boundary:
            start = min(boundary)
            current = start
            cycle = []
            while True:
                boundary.remove(current)
                f, i = current
                cycle.append(self.faces[f][i])
                current = f, (i + 1) % len(self.faces[f])
                while len(incidence[abs(self.faces[current[0]][current[1]])]) == 2:
                    occurrences = incidence[abs(self.faces[current[0]][current[1]])]
                    other = occurrences[1] if occurrences[0] == current else occurrences[0]
                    current = other[0], (other[1] + 1) % len(self.faces[other[0]])
                if current == start:
                    break
            cycles.append(cycle)
        return cycles

    def rim_feet(self) -> list[Foot]:
        cycles = self.boundary_cycles()
        assert len(cycles) == 1
        inverse = {e: foot for foot, e in self.feet.items()}
        return [inverse[abs(e)] for e in cycles[0] if abs(e) in inverse]

    def validate(self, expected_components: int) -> None:
        incidence = self.incidence()
        assert all(len(o) in (1, 2) for o in incidence.values())
        for occurrences in incidence.values():
            if len(occurrences) == 2:
                (f, i), (g, j) = occurrences
                assert self.faces[f][i] == -self.faces[g][j]
        assert all(len(incidence[e]) == 2 for e in self.active)
        assert all(len(incidence[e]) == 1 for e in self.feet.values())
        component = self.face_components()
        roots = set(component.values())
        assert len(roots) == expected_components
        # Usable interfaces span every disk.  Discarding old tails leaves
        # trees; keeping them can create cycles and is tested as such.
        parent = {f: f for f in self.faces}

        def find(f):
            while parent[f] != f:
                parent[f] = parent[parent[f]]
                f = parent[f]
            return f

        for e in self.active:
            (f, _), (g, _) = incidence[e]
            x, y = find(f), find(g)
            if not self.keep_tails:
                assert x != y, "cycle of usable interfaces"
            parent[x] = y
        assert len({find(f) for f in self.faces}) == expected_components
        if self.keep_tails:
            assert self.active == {e for e, o in incidence.items() if len(o) == 2}
        # Independent Euler check using the actual polygon corner gluings.
        corners = [(f, i) for f, b in self.faces.items() for i in range(len(b))]
        vertex_parent = {corner: corner for corner in corners}

        def vertex_find(c):
            while vertex_parent[c] != c:
                vertex_parent[c] = vertex_parent[vertex_parent[c]]
                c = vertex_parent[c]
            return c

        def union(a, b):
            vertex_parent[vertex_find(a)] = vertex_find(b)

        for occurrences in incidence.values():
            if len(occurrences) == 2:
                (f, i), (g, j) = occurrences
                union((f, i), (g, (j + 1) % len(self.faces[g])))
                union((f, (i + 1) % len(self.faces[f])), (g, j))
        boundary_valence = Counter()
        for occurrences in incidence.values():
            if len(occurrences) == 1:
                f, i = occurrences[0]
                boundary_valence[vertex_find((f, i))] += 1
                boundary_valence[vertex_find((f, (i + 1) % len(self.faces[f])))] += 1
        assert all(valence == 2 for valence in boundary_valence.values())
        vertices = {root: set() for root in roots}
        for corner in corners:
            vertices[component[corner[0]]].add(vertex_find(corner))
        edges = Counter(component[o[0][0]] for o in incidence.values())
        faces = Counter(component.values())
        assert all(len(vertices[c]) - edges[c] + faces[c] == 1 for c in roots)
        assert len(self.boundary_cycles()) == expected_components

    def live_tree(self):
        """Keep the subtree spanned by all unspent feet; preserve degree two."""
        assert not self.keep_tails
        incidence = self.incidence()
        adjacency = {f: set() for f in self.faces}
        for edge in self.active:
            (first, _), (second, _) = incidence[edge]
            adjacency[first].add(second)
            adjacency[second].add(first)
        feet = Counter(incidence[edge][0][0] for edge in self.feet.values())
        pending = deque(f for f, nbrs in adjacency.items() if not feet[f] and len(nbrs) <= 1)
        while pending:
            f = pending.popleft()
            if f not in adjacency:
                continue
            for neighbour in adjacency.pop(f):
                adjacency[neighbour].remove(f)
                if not feet[neighbour] and len(adjacency[neighbour]) <= 1:
                    pending.append(neighbour)
        degrees = {f: len(nbrs) + feet[f] for f, nbrs in adjacency.items()}
        edges = len(self.feet) + sum(len(nbrs) for nbrs in adjacency.values()) // 2
        return degrees, edges

    def check_tail(self, side: int, indices: range) -> None:
        tail = [(side, i, t) for i in indices for t in range(2)]
        if not tail:
            return
        owners = self.owners()
        assert all(foot in owners for foot in tail)
        assert len({owners[foot] for foot in tail}) == 1, (side, indices)
        f = owners[tail[0]]
        boundary = self.faces[f]
        # Every successive still-future foot is joined by its original
        # private gap: no interface, including an unusable tail, enters it.
        for first, second in zip(tail, tail[1:]):
            i = boundary.index(self.feet[first])
            assert boundary[(i + 2) % len(boundary)] == self.feet[second]


def canonical_cycle(word):
    if not word:
        return ()
    i = min(range(len(word)), key=word.__getitem__)
    return tuple(word[i:] + word[:i])


def case(left: int, right: int, chosen_left, chosen_right, statistics,
         keep_tails: bool = False, monotone: bool = True):
    increasing = len(chosen_right) <= 1 or chosen_right[0] < chosen_right[-1]
    if monotone:
        assert list(chosen_left) == sorted(chosen_left)
        assert list(chosen_right) == sorted(chosen_right, reverse=not increasing)
    caps = Cap(left, right, keep_tails), Cap(left, right, keep_tails)
    original = caps[0].rim_feet()
    removed: set[Foot] = set()
    for i, j in zip(chosen_left, chosen_right):
        for cap, twin in zip(caps, (0, 1)):
            old_face_count = len(cap.faces)
            old_incidence_count = sum(map(len, cap.faces.values()))
            owners = cap.owners()
            assert owners[0, i, 0] == owners[0, i, 1]
            assert owners[1, j, 0] == owners[1, j, 1]
            bound = (1 if not increasing else (3 if twin == 0 else 7)) if monotone else None
            if not keep_tails:
                before, old_edges = cap.live_tree()
                tiles, _ = cap.route((0, i, twin), (1, j, twin))
                visited_degrees = [before[tile] for tile in tiles]
            route = cap.cut((0, i, twin), (1, j, twin), bound)
            statistics[route] += 1
            cap.merge((0, i, 1 - twin), (1, j, 1 - twin))
            if not keep_tails:
                after, edges = cap.live_tree()
                branches = sum(d >= 3 for d in visited_degrees)
                assert route + 1 <= old_edges - edges + 2 * branches
                for threshold in (3, 5, 8, 16):
                    initial = sum(min(threshold, max(d - 2, 0)) for d in before.values())
                    final = sum(min(threshold, max(d - 2, 0)) for d in after.values())
                    high = sum(d > threshold for d in visited_degrees)
                    assert branches - high <= initial - final + 2 * threshold * (1 + high)
            assert len(cap.faces) == old_face_count + route + 3
            assert sum(map(len, cap.faces.values())) == old_incidence_count + 6 * route + 6
            if monotone:
                cap.check_tail(0, range(i + 1, left))
                cap.check_tail(1, range(j + 1, right) if increasing else range(0, j))
        removed.update((side, index, t) for side, index in ((0, i), (1, j)) for t in (0, 1))
        expected = canonical_cycle([foot for foot in original if foot not in removed])
        assert canonical_cycle(caps[0].rim_feet()) == expected
        assert canonical_cycle(caps[1].rim_feet()) == expected
    return max((len(cap.faces) for cap in caps), default=0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-size", type=int, default=5)
    parser.add_argument("--random-cases", type=int, default=20)
    parser.add_argument("--arbitrary-cases", type=int, default=20)
    parser.add_argument("--keep-tails", action="store_true")
    args = parser.parse_args()
    statistics = Counter()
    cases = 0
    max_faces = 0
    for left in range(1, args.max_size + 1):
        for right in range(1, args.max_size + 1):
            for length in range(1, min(left, right) + 1):
                for a in combinations(range(left), length):
                    for b in combinations(range(right), length):
                        for order in (b,) if length == 1 else (b, b[::-1]):
                            max_faces = max(max_faces, case(left, right, a, order, statistics, args.keep_tails))
                            cases += 1
    rng = random.Random(20261210)
    for _ in range(args.random_cases):
        left, right = rng.randrange(12, 65), rng.randrange(12, 65)
        length = rng.randrange(1, min(left, right) + 1)
        a = sorted(rng.sample(range(left), length))
        b = sorted(rng.sample(range(right), length), reverse=bool(rng.randrange(2)))
        max_faces = max(max_faces, case(left, right, a, b, statistics, args.keep_tails))
        cases += 1
    print(f"PASS monotone subsequence cases={cases}; cap cuts={sum(statistics.values())}")
    print(f"Usable route lengths (tiles)={dict(sorted(statistics.items()))}; max faces/cap={max_faces}")
    arbitrary_statistics = Counter()
    for _ in range(args.arbitrary_cases):
        left, right = rng.randrange(4, 29), rng.randrange(4, 29)
        length = rng.randrange(1, min(left, right) + 1)
        a = rng.sample(range(left), length)
        b = rng.sample(range(right), length)
        case(left, right, a, b, arbitrary_statistics, args.keep_tails, monotone=False)
    print(f"PASS arbitrary schedules={args.arbitrary_cases}; unbounded route histogram={dict(sorted(arbitrary_statistics.items()))}")
    print(f"keep_tails={args.keep_tails}; checked signed polygon gluings, disk topology, usable connectivity, twin custody, and unchanged unused rim order.")
    print("No tetrahedron construction or sphere recognition is tested.")


if __name__ == "__main__":
    main()
