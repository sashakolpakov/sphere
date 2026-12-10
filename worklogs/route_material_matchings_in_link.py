"""Route matchings by the polygon moves in material-matchings-by-routes-through-working-link-polygons.md."""

import argparse
from collections import defaultdict, deque
import json
import random


class PolygonLink:
    """Signed edge occurrences distinguish working directions with the same true name."""

    def __init__(self, sites):
        self.origin = {}
        self.faces = {}
        self.next_face = 0
        self.next_vertex = sites
        self.protected = set()
        rim = [self.edge(i, (i + 1) % sites) for i in range(sites)]
        self.face(rim)
        self.face([-d for d in reversed(rim)])

    def edge(self, a, b):
        d = len(self.origin) // 2 + 1
        self.origin[d], self.origin[-d] = a, b
        return d

    def face(self, darts):
        key = self.next_face
        self.next_face += 1
        self.faces[key] = darts
        return key

    def directions(self):
        successor = {}
        for rim in self.faces.values():
            successor.update(zip(rim, rim[1:] + rim[:1]))
        owner = {}
        for start in successor:
            if start in owner:
                continue
            d = start
            while d not in owner:
                owner[d] = start
                d = successor[-d]
            assert d == start
        return owner

    def check(self):
        darts = [d for rim in self.faces.values() for d in rim]
        assert len(darts) == len(set(darts)) == len(self.origin)
        assert set(darts) == set(self.origin)
        assert all(len(rim) >= 3 for rim in self.faces.values())
        owner = self.directions()
        assert all(self.origin[d] == self.origin[owner[d]] for d in darts)
        assert len(set(owner.values())) - len(darts) // 2 + len(self.faces) == 2

    def partition(self, key, pieces, extra=()):
        """Replace one oriented parameter polygon by polygons on its numbered corners."""
        rim = self.faces.pop(key)
        n = len(rim)
        names = [self.origin[d] for d in rim] + list(extra)
        darts = {(i, (i + 1) % n): d for i, d in enumerate(rim)}
        for piece in pieces:
            boundary = []
            for i, j in zip(piece, piece[1:] + piece[:1]):
                if (i, j) not in darts:
                    d = self.edge(names[i], names[j])
                    darts[i, j], darts[j, i] = d, -d
                boundary.append(darts[i, j])
            self.face(boundary)
        return darts

    def diagonal(self, key, first, last):
        rim = self.faces[key]
        i, j = rim.index(first), rim.index(last)
        n = len(rim)
        if (i + 1) % n == j:
            return first
        if (j + 1) % n == i:
            return -last
        x, y = sorted((i, j))
        parts = [list(range(x, y + 1)), list(range(y, n)) + list(range(x + 1))]
        return self.partition(key, parts)[i, j]

    def atlas(self):
        owner = self.directions()
        corners = defaultdict(list)
        sites = defaultdict(list)
        for key, rim in self.faces.items():
            for d in rim:
                corners[owner[d]].append((key, d))
        for direction in corners:
            sites[self.origin[direction]].append(direction)
        return owner, corners, sites

    def shortest(self, a, b, atlas=None):
        owner, corners, sites = self.atlas() if atlas is None else atlas
        starts = sites[a]
        fallback = None
        for v in starts:
            for key, first in corners[v]:
                rim = self.faces[key]
                i = rim.index(first)
                for j, last in enumerate(rim):
                    if self.origin[last] != b:
                        continue
                    if (i - j) % len(rim) not in (1, len(rim) - 1):
                        return [(key, first, last)]
                    fallback = [(key, first, last)]
        if fallback:
            return fallback
        previous = dict.fromkeys(starts)
        queue = deque(starts)
        used = set()
        while queue:
            v = queue.popleft()
            for key, first in corners[v]:
                if key in used:
                    continue
                used.add(key)
                for last in self.faces[key]:
                    w = owner[last]
                    if w in previous:
                        continue
                    previous[w] = v, (key, first, last)
                    if self.origin[w] == b:
                        path = []
                        while previous[w] is not None:
                            w, step = previous[w]
                            path.append(step)
                        return path[::-1]
                    queue.append(w)
        raise ValueError("unreachable site")

    def interior_flip(self, key, first, last):
        rim = self.faces[key]
        i = rim.index(first)
        rim[:] = rim[i:] + rim[:i]
        j = rim.index(last)
        n = len(rim)
        if j in (1, n - 1):
            return False
        pieces = [[0, j - 1, j + 1], [j - 1, j, j + 1]]
        if j > 2:
            pieces.append(list(range(j)))
        if j + 2 < n:
            pieces.append([0] + list(range(j + 1, n)))
        self.partition(key, pieces)
        return True

    def beside_edge(self, key, first, last):
        # Prefer another corner of this face for a two-edge route.
        rim = self.faces[key]
        i, j = rim.index(first), rim.index(last)
        if (i + 1) % len(rim) != j:
            return [-d for d in reversed(self.beside_edge(key, last, first))]
        rim[:] = rim[i:] + rim[:i]
        n = len(rim)
        for k in range(2, n):
            if self.origin[rim[k]] in (self.origin[first], self.origin[last]):
                continue
            pieces = [[0, 1, k]]
            if k > 2:
                pieces.append(list(range(1, k + 1)))
            if k + 1 < n:
                pieces.append([0] + list(range(k, n)))
            darts = self.partition(key, pieces)
            return [-darts[k, 0], -darts[1, k]]
        helper = self.next_vertex
        self.next_vertex += 1
        pieces = [[0, 1, n], [1, 2, n], [2, 0, n]]
        if n > 3:
            pieces.append([0] + list(range(2, n)))
        darts = self.partition(key, pieces, [helper])
        return [darts[0, n], darts[n, 1]]

    def open_path(self, path):
        # Split each edge along the two banks, then fill the resulting gap.
        rename = {}
        for d in path:
            new = self.edge(self.origin[-d], self.origin[d])
            rename[-d] = new
        for rim in self.faces.values():
            rim[:] = [rename.get(d, d) for d in rim]
        banks = path + [rename[-d] for d in reversed(path)]
        gap = [-d for d in reversed(banks)]
        assert self.origin[gap[0]] == self.origin[path[0]]
        return self.face(gap)

    def slit(self, path, free_contour=False):
        key = self.open_path(path)
        if free_contour:
            return
        s = len(path)
        parts = [[0, s - 1, s + 1], [s - 1, s, s + 1]]
        if s > 2:
            parts += [list(range(s)), [0] + list(range(s + 1, 2 * s))]
        self.partition(key, parts)

    def fan(self, key):
        n = len(self.faces[key])
        helper = self.next_vertex
        self.next_vertex += 1
        darts = self.partition(key, [[i, (i + 1) % n, n] for i in range(n)], [helper])
        return [darts[i, n] for i in range(n)]

    def usable_graph(self, protect=True):
        owners = self.directions()
        graph = defaultdict(list)
        sites = defaultdict(list)
        for d, start in owners.items():
            if not protect or abs(d) not in self.protected:
                graph[start].append((owners[-d], d))
        for start in set(owners.values()):
            sites[self.origin[start]].append(start)
        return graph, sites

    def receipt_path(self, a, b, atlas):
        graph, sites = atlas
        previous = dict.fromkeys(sites[a])
        queue = deque(sites[a])
        while queue:
            v = queue.popleft()
            for w, d in graph[v]:
                if w in previous:
                    continue
                previous[w] = (v, d)
                if self.origin[w] == b:
                    path = []
                    while previous[w] is not None:
                        w, step = previous[w]
                        path.append(step)
                    return path[::-1]
                queue.append(w)
        raise ValueError("no unprotected path between source sites")

    def record_path(self, path, a, b, exactify=False, site_count=0):
        key = self.open_path(path)
        spokes = self.fan(key)
        tips = {self.origin[d]: d for d in spokes if self.origin[d] in (a, b)}
        assert len(tips) == 2
        if exactify:
            if any(self.origin[d] < site_count and self.origin[d] not in tips for d in spokes):
                self.fan(self.open_path([tips[a], -tips[b]]))
                return 4
        else:
            self.protected.update(abs(d) for d in tips.values())
        return 0

    def route_price(self, route, reset_threshold):
        length = len(route)
        extra = 0
        if length == 1:
            key, first, last = route[0]
            rim = self.faces[key]
            dist = (rim.index(last) - rim.index(first)) % len(rim)
            if dist not in (1, len(rim) - 1):
                return 1
            length = 2
            ends = {self.origin[first], self.origin[last]}
            if all(self.origin[d] in ends for d in rim):
                extra = 3
        if reset_threshold is not None and length >= reset_threshold:
            return 8 * length + extra
        return 4 * length - 3 + extra

    def write(self, a, b, route=None, reset_threshold=None):
        route = self.shortest(a, b) if route is None else route
        if len(route) == 1:
            key, first, last = route[0]
            if self.interior_flip(key, first, last):
                return 1, 1
            helpers = self.next_vertex
            path = self.beside_edge(key, first, last)
            extra = 3 * (self.next_vertex - helpers)
        else:
            path = [self.diagonal(*step) for step in route]
            extra = 0
        if reset_threshold is not None and len(path) >= reset_threshold:
            self.slit(path, free_contour=True)
            return len(path), 8 * len(path) + extra
        self.slit(path)
        return len(path), 4 * len(path) - 3 + extra


def trial(sites, seed, policy, audit, reset_threshold=None, receipt=False,
          antichain=False, permutation=False):
    rng = random.Random(seed)
    if permutation:
        targets = list(range(1, sites, 2))
        rng.shuffle(targets)
        pairs = list(zip(range(0, sites, 2), targets))
    else:
        order = list(range(sites))
        rng.shuffle(order)
        pairs = list(zip(order[::2], order[1::2]))
    mesh = PolygonLink(sites)
    if receipt or antichain:
        for key in list(mesh.faces):
            mesh.fan(key)
    sizes = []
    costs = []
    extra_writes = 0
    while pairs:
        if receipt or antichain:
            atlas = mesh.usable_graph()
            if policy == "cheapest":
                def path_cost(option):
                    candidate, j = option
                    bystander = antichain and any(mesh.origin[d] < sites for d in candidate[1:])
                    return 2 * len(candidate) + 4 * bystander, j

                path, i = min(((mesh.receipt_path(a, b, atlas), j)
                               for j, (a, b) in enumerate(pairs)), key=path_cost)
            else:
                i = 0
                path = mesh.receipt_path(*pairs[0], atlas)
            a, b = pairs.pop(i)
            if audit and receipt:
                unrestricted = mesh.receipt_path(a, b, mesh.usable_graph(protect=False))
                assert len(path) <= 2 * len(unrestricted)
            extra = mesh.record_path(path, a, b, antichain, sites)
            extra_writes += bool(extra)
            length, cost = len(path), 2 * len(path) + extra
        elif policy == "cheapest":
            atlas = mesh.atlas()
            options = [(mesh.shortest(a, b, atlas), i) for i, (a, b) in enumerate(pairs)]
            route, i = min(options, key=lambda item: (mesh.route_price(item[0], reset_threshold), item[1]))
            a, b = pairs.pop(i)
            length, cost = mesh.write(a, b, route, reset_threshold)
        else:
            a, b = pairs.pop(0)
            length, cost = mesh.write(a, b, reset_threshold=reset_threshold)
        sizes.append(length)
        costs.append(cost)
        if audit:
            mesh.check()
    initial = 4 * sites if receipt or antichain else 6 * sites - 8
    return dict(max_route=max(sizes), steps=sum(sizes), extra_writes=extra_writes,
                tetrahedra=initial + sum(costs))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sites", type=int, nargs="+", default=[16, 32, 64])
    parser.add_argument("--seeds", type=int, default=4)
    parser.add_argument("--policy", choices=["input", "cheapest"], default="input")
    parser.add_argument("--check", action="store_true")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--receipt", action="store_true", help="protect both degree-two terminal spokes")
    modes.add_argument("--antichain", action="store_true",
                       help="write an exact second star when the path encounters another site")
    parser.add_argument("--permutation", action="store_true",
                        help="pair even sites to a uniformly permuted list of odd sites")
    parser.add_argument("--reset-threshold", type=int,
                        help="install a free polygon over all routes at least this long")
    args = parser.parse_args()
    if (args.receipt or args.antichain) and args.reset_threshold is not None:
        parser.error("bare slits keep their fans; choose one construction")
    for m in args.sites:
        if m < 6 or m % 2:
            parser.error("site counts must be even and at least six")
        for seed in range(args.seeds):
            print(json.dumps(dict(sites=m, seed=seed, policy=args.policy,
                                  reset_threshold=args.reset_threshold, receipt=args.receipt,
                                  antichain=args.antichain, permutation=args.permutation,
                                  **trial(m, seed, args.policy, args.check,
                                          args.reset_threshold, args.receipt, args.antichain,
                                          args.permutation))), flush=True)


if __name__ == "__main__":
    main()
