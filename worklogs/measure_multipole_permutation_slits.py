"""Full tetrahedral occurrence model for multipole permutation receipts.

All primary/selection/prefetch operations are actual bare tree slits.
No free diagonals, forgotten bank pairings, or cache resets are used.
"""
import argparse
import json
import random
import time
from collections import defaultdict, deque
from itertools import combinations
from pathlib import Path

PAIRS = list(combinations(range(4), 2))
EDGE = {pair: j for j, pair in enumerate(PAIRS)}


class Complex:
    def __init__(self, sites, *, extra_working_pole=False):
        """Join the source cycle to four helpers, or five for mixed-pole tests.

        The default labels and cyclic order remain U,A,V,B. With the extra
        working pole the order is U,A,C,B,V: four consecutive working helpers
        and an index pole V whose star can remain untouched.
        """
        self.sites = sites
        if extra_working_pole:
            self.U, self.A, self.C, self.B, self.V = range(sites, sites+5)
            poles = [self.U, self.A, self.C, self.B, self.V]
        else:
            self.U, self.A, self.V, self.B = range(sites, sites+4)
            poles = [self.U, self.A, self.V, self.B]
        self.cells = [(poles[i], poles[(i+1) % len(poles)], j, (j+1) % sites)
                      for i in range(len(poles)) for j in range(sites)]
        self.mates = [[None]*4 for _ in self.cells]
        incidences = defaultdict(list)
        for i, vertices in enumerate(self.cells):
            for f in range(4):
                incidences[tuple(sorted(v for j, v in enumerate(vertices) if j != f))].append((i, f))
        for pair in incidences.values():
            assert len(pair) == 2
            self.attach(*pair)
        self.next_vertex = sites+len(poles)
        self.source_sets = {p: frozenset(range(sites)) for p in poles}
        self.cached = None
        self.moves = []

    def attach(self, one, two):
        i, f = one
        j, g = two
        assert self.mates[i][f] is None and self.mates[j][g] is None
        assert {v for c, v in enumerate(self.cells[i]) if c != f} == {
            v for c, v in enumerate(self.cells[j]) if c != g}
        self.mates[i][f], self.mates[j][g] = two, one

    def components(self):
        parent = list(range(6*len(self.cells)))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        def union(x, y):
            x, y = find(x), find(y)
            if x != y:
                parent[y] = x
        for i, vertices in enumerate(self.cells):
            for f, mate in enumerate(self.mates[i]):
                if mate is None or (i, f) > mate:
                    continue
                j, g = mate
                positions = {v: c for c, v in enumerate(self.cells[j])}
                for a, b in combinations([c for c in range(4) if c != f], 2):
                    other = tuple(sorted((positions[vertices[a]], positions[vertices[b]])))
                    union(6*i+EDGE[a, b], 6*j+EDGE[other])
        return [find(x) for x in range(len(parent))]

    def atlas(self):
        if self.cached is not None:
            return self.cached
        roots = self.components()
        endpoints = {}
        for i, vertices in enumerate(self.cells):
            for e, (a, b) in enumerate(PAIRS):
                endpoints[roots[6*i+e]] = frozenset((vertices[a], vertices[b]))
        graphs = defaultdict(lambda: defaultdict(list))
        for i, vertices in enumerate(self.cells):
            for f, mate in enumerate(self.mates[i]):
                assert mate is not None
                if (i, f) > mate:
                    continue
                corners = [c for c in range(4) if c != f]
                for c in corners:
                    a, b = [d for d in corners if d != c]
                    x = roots[6*i+EDGE[tuple(sorted((c, a)))]]
                    y = roots[6*i+EDGE[tuple(sorted((c, b)))]]
                    graphs[vertices[c]][x].append((y, (i, f)))
                    graphs[vertices[c]][y].append((x, (i, f)))
        self.cached = roots, endpoints, graphs
        return self.cached

    def names(self, pole):
        _, ends, graphs = self.atlas()
        return {edge: next(iter(ends[edge]-{pole})) for edge in graphs[pole]}

    def path(self, pole, a, b):
        _, _, graphs = self.atlas()
        graph, names = graphs[pole], self.names(pole)
        previous = {v: None for v in graph if names[v] == a}
        queue = deque(previous)
        while queue:
            v = queue.popleft()
            if names[v] == b:
                edges = []
                while previous[v] is not None:
                    u, face = previous[v]
                    edges.append((u, v, face))
                    v = u
                return edges[::-1]
            for w, face in graph[v]:
                if w not in previous and names[w] != self.V:
                    previous[w] = v, face
                    queue.append(w)
        return None

    def star(self, pole, centre_name, requested):
        _, _, graphs = self.atlas()
        graph, names = graphs[pole], self.names(pole)
        for centre in graph:
            if names[centre] != centre_name:
                continue
            leaves = {}
            for leaf, face in graph[centre]:
                leaves.setdefault(names[leaf], (centre, leaf, face))
            if set(requested) <= leaves.keys():
                return [leaves[v] for v in sorted(requested)]
        return None

    def frames(self, pole, tree):
        graph = defaultdict(list)
        for a, b, _ in tree:
            graph[a].append(b)
            graph[b].append(a)
        assert len(graph) == len(tree)+1 and tree
        colours = {tree[0][0]: 0}
        queue = deque(colours)
        while queue:
            a = queue.popleft()
            for b in graph[a]:
                if b not in colours:
                    colours[b] = 1-colours[a]
                    queue.append(b)
                else:
                    assert colours[b] != colours[a]
        assert len(colours) == len(graph)
        names, frames = self.names(pole), []
        for a, b, (i, f) in tree:
            if colours[a]:
                a, b = b, a
            vertices = self.cells[i]
            frames.append((i, f, (vertices.index(names[a]), vertices.index(names[b]),
                                  vertices.index(pole))))
        return frames

    def slit(self, pole, tree, role):
        frames, names = self.frames(pole, tree), self.names(pole)
        visited = {names[v] for a, b, _ in tree for v in (a, b)}
        assert self.V not in visited and pole != self.V and pole >= self.sites
        receipt = self.next_vertex
        self.next_vertex += 1
        cut = []
        for i, f, frame in frames:
            j, g = self.mates[i][f]
            a, b = [self.cells[i][c] for c in frame[:2]]
            cut.append(((i, f), (j, g), a, b))
            self.mates[i][f] = self.mates[j][g] = None
        roots = self.components()
        groups = [defaultdict(list), defaultdict(list)]
        for left, right, a, b in cut:
            caps = []
            for i, f in (left, right):
                p = self.cells[i].index(pole)
                keys = [roots[6*i+EDGE[tuple(sorted((p, self.cells[i].index(v))))]]
                        for v in (a, b)]
                new = len(self.cells)
                self.cells.append((a, b, pole, receipt))
                self.mates.append([None]*4)
                self.attach((new, 3), (i, f))
                caps.append(new)
                for side in (0, 1):
                    groups[side][keys[side]].append(new)
            self.attach((caps[0], 2), (caps[1], 2))
        for side in (0, 1):
            for caps in groups[side].values():
                assert len(caps) == 2
                self.attach((caps[0], 1-side), (caps[1], 1-side))
        self.source_sets[receipt] = frozenset(v for v in visited if v < self.sites)
        self.cached = None
        self.moves.append(dict(role=role, pole=pole, tree_edges=len(tree), receipt=receipt,
                               source_width=len(self.source_sets[receipt]),
                               dirty_old_poles=sorted(visited | {pole})))
        return receipt

    def link_table(self, pole):
        return tuple((i, c, tuple((f, self.mates[i][f]) for f in range(4) if f != c))
                     for i, vertices in enumerate(self.cells) for c, v in enumerate(vertices)
                     if v == pole)

    def best(self, pair):
        a, b = pair
        best = None
        for pole, sources in self.source_sets.items():
            if pole == self.V or not {a, b} <= sources:
                continue
            path = self.path(pole, a, b)
            if path is None:
                continue
            names = self.names(pole)
            encountered = {names[v] for x, y, _ in path for v in (x, y)
                           if names[v] < self.sites}
            price = 2*len(path)+(0 if encountered == {a, b} else 4)
            candidate = price, len(path), pole, path
            if best is None or candidate[:3] < best[:3]:
                best = candidate
        assert best is not None
        return best

    def record(self, pair, chosen):
        price, length, pole, tree = chosen
        before = len(self.cells)
        auxiliary = self.slit(pole, tree, 'primary')
        exactified = self.source_sets[auxiliary] != frozenset(pair)
        if exactified:
            star = self.star(pole, auxiliary, pair)
            assert star is not None
            self.slit(pole, star, 'select')
        assert len(self.cells)-before == price
        return dict(pair=list(pair), pole=pole, cached_pole=pole >= self.sites+4,
                    cache_width=len(self.source_sets[pole]), primary_length=length,
                    exactified=exactified, added_tetrahedra=price)

    def decode(self):
        actual = defaultdict(set)
        for vertices in self.cells:
            for p in vertices:
                if p >= self.sites:
                    actual[p].update(v for v in vertices if v < self.sites)
        assert {p: frozenset(s) for p, s in actual.items()} == self.source_sets
        candidates = set(self.source_sets.values())
        candidates.discard(frozenset())
        return {s for s in candidates if not any(t < s for t in candidates)}

    def regina(self):
        from verify_interleaved_two_hub_reset import R
        t = R.Triangulation3()
        for _ in self.cells:
            t.newTetrahedron()
        for i, vertices in enumerate(self.cells):
            for f, mate in enumerate(self.mates[i]):
                if (i, f) > mate:
                    continue
                j, g = mate
                mapping = {f: g}
                for c, v in enumerate(vertices):
                    if c != f:
                        mapping[c] = self.cells[j].index(v)
                t.tetrahedron(i).join(f, t.tetrahedron(j), R.Perm4(*[mapping[c] for c in range(4)]))
        return t


def native_check():
    from verify_interleaved_two_hub_reset import occurrence_split
    c = Complex(12)
    reference = c.link_table(c.V)
    native = c.regina()
    star = c.star(c.U, c.A, range(12))
    frames = c.frames(c.U, star)
    occurrence_split(native, [], (0, 0), face_frames=frames)
    cache = c.slit(c.U, star, 'prefetch')
    assert c.regina().isoSig() == native.isoSig()
    pairs = ((0, 7), (2, 9), (4, 11), (6, 1), (8, 3), (10, 5))
    operations = []
    for number, pair in enumerate(pairs):
        chosen = c.best(pair)
        pole, tree = chosen[2:]
        if number < 2:
            pole = (cache, c.B)[number]
            tree = c.path(pole, *pair)
        frames = c.frames(pole, tree)
        i = next(i for i, vs in enumerate(c.cells) if pole in vs)
        pref = i, c.cells[i].index(pole)
        before = c.regina()
        old_tables = {q: c.link_table(q) for q in c.source_sets if q != pole}
        aux = c.slit(pole, tree, 'primary')
        occurrence_split(before, [], pref, face_frames=frames)
        assert c.regina().isoSig() == before.isoSig()
        assert before.countVertices() == c.next_vertex
        dirty = set(c.moves[-1]['dirty_old_poles'])
        for q, table in old_tables.items():
            if q not in dirty:
                assert c.link_table(q) == table
        if c.source_sets[aux] != frozenset(pair):
            c.slit(pole, c.star(pole, aux, pair), 'select')
        operations.append(pole)
    assert c.link_table(c.V) == reference
    assert c.regina().isSphere()
    assert cache in operations
    assert c.decode() == {frozenset(pair) for pair in pairs}
    return dict(sphere=True, exact_occurrence_agreement=True,
                unaffected_pole_links_literal=True, V_index_unchanged=True,
                decoded_permutation=True, tetrahedra=len(c.cells),
                distinct_working_poles=len(set(operations)), prefetched_cache=cache)


def run(n, seed, policy, prefetch):
    permutation = list(range(n))
    random.Random(seed).shuffle(permutation)
    pending = [(2*i, 2*permutation[i]+1) for i in range(n)]
    c, start = Complex(2*n), time.perf_counter()
    original_v = c.link_table(c.V)
    prefetched_pairs = (n if prefetch else 0) if isinstance(prefetch, bool) else min(prefetch, n)
    priority = set(pending[:prefetched_pairs])
    if prefetched_pairs:
        selected = {v for pair in pending[:prefetched_pairs] for v in pair}
        c.slit(c.U, c.star(c.U, c.A, selected), 'prefetch')
    outputs = []
    while pending:
        if policy == 'input':
            index, chosen = 0, c.best(pending[0])
        else:
            options = [(c.best(pair), i) for i, pair in enumerate(pending)
                       if policy != 'prefetch-first' or not priority or pair in priority]
            chosen, index = min(options, key=lambda item: (*item[0][:3], item[1]))
        pair = pending.pop(index)
        priority.discard(pair)
        outputs.append(c.record(pair, chosen))
        assert c.link_table(c.V) == original_v
    assert c.decode() == {frozenset((2*i, 2*permutation[i]+1)) for i in range(n)}
    return dict(n=n, seed=seed, policy=policy, prefetch_all=prefetched_pairs == n,
                prefetched_pairs=prefetched_pairs,
                seconds=time.perf_counter()-start, tetrahedra=len(c.cells),
                primary_length=sum(row['primary_length'] for row in outputs),
                exactifying_slits=sum(row['exactified'] for row in outputs),
                cached_pole_queries=sum(row['cached_pole'] for row in outputs),
                distinct_working_poles=len({row['pole'] for row in outputs}),
                prefetch_cost=4*prefetched_pairs, queries=outputs, moves=c.moves)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--native-check', action='store_true')
    parser.add_argument('--sizes', nargs='+', type=int, default=[])
    parser.add_argument('--seeds', type=int, default=4)
    parser.add_argument('--policies', nargs='+', choices=['input', 'cheapest', 'prefetch-first'],
                        default=['input', 'cheapest'])
    parser.add_argument('--prefetch-counts', nargs='+', type=int)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.native_check:
        print(json.dumps(native_check(), indent=2), flush=True)
    records = []
    for n in args.sizes:
        for policy in args.policies:
            for prefetch in (args.prefetch_counts if args.prefetch_counts is not None else (False, True)):
                for seed in range(args.seeds):
                    row = run(n, seed, policy, prefetch)
                    records.append(row)
                    print(json.dumps({key: row[key] for key in
                          ('n', 'seed', 'policy', 'prefetched_pairs', 'tetrahedra',
                           'primary_length', 'cached_pole_queries', 'seconds')}), flush=True)
                    if args.output:
                        temporary = args.output.with_suffix('.tmp')
                        temporary.write_text(json.dumps(records, indent=2)+'\n')
                        temporary.replace(args.output)


if __name__ == '__main__':
    main()
