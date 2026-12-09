"""Exact plane-tree simulator for the unrooted pair-path/fan strategy.

No degree-two helper is suppressed.  Only helper leaves are pruned,
recursively.  Rotations retain actual direction copies, not true names.
Run --self-test or --sizes 128 256 512 1024 2048 --seeds 8.
"""
import argparse
import json
import math
import random
import time
from collections import Counter, defaultdict, deque
from pathlib import Path


class PlaneTree:
    def __init__(self, m):
        assert m >= 2 and m % 2 == 0
        self.m = m
        self.next_id = m+1
        self.rotation = {i: [m] for i in range(m)}
        self.rotation[m] = list(range(m))
        self.unused = set(range(m))
        self.steps = []
        self.peak_vertices = m+1

    def fresh(self):
        v = self.next_id
        self.next_id += 1
        return v

    def path(self, x, y):
        parent = {x: None}
        queue = deque([x])
        while queue:
            v = queue.popleft()
            if v == y:
                result = []
                while v is not None:
                    result.append(v)
                    v = parent[v]
                return result[::-1]
            for w in self.rotation[v]:
                if w not in parent:
                    parent[w] = v
                    queue.append(w)
        raise AssertionError('disconnected endpoints')

    @staticmethod
    def sector(rotation, first, last):
        a, b = rotation.index(first), rotation.index(last)
        return rotation[a+1:b] if b > a else rotation[a+1:]+rotation[:b]

    def write(self, x, y):
        assert x != y and x in self.unused and y in self.unused
        assert len(self.rotation[x]) == len(self.rotation[y]) == 1
        path = self.path(x, y)
        s = len(path)-1
        before_edges = len(self.rotation)-1
        assert s >= 2
        branches = sum(len(self.rotation[v]) >= 3 for v in path[1:-1])
        branch_degrees = Counter(len(self.rotation[v]) for v in path[1:-1]
                                 if len(self.rotation[v]) >= 3)
        h = self.fresh()
        forward, backward = [], []
        for previous, v, following in zip(path, path[1:], path[2:]):
            rot = self.rotation[v]
            for side, first, last in ((forward, previous, following),
                                      (backward, following, previous)):
                sector = self.sector(rot, first, last)
                if not sector:
                    continue
                copy = self.fresh()
                self.rotation[copy] = [h]+sector
                side.append(copy)
                for child in sector:
                    child_rotation = self.rotation[child]
                    child_rotation[child_rotation.index(v)] = copy
        for v in path:
            del self.rotation[v]
        # The second bank runs back along the path.  Each sector keeps its
        # old clockwise branch order; its new fan edge occupies the cut gap.
        self.rotation[h] = forward+backward[::-1]
        c = len(self.rotation[h])
        assert c <= 2*branches
        self.unused.difference_update((x, y))
        # Pruning may propagate past h through a formerly degree-two chain.
        prune = deque([h])
        pruned = 0
        while prune:
            v = prune.popleft()
            if v not in self.rotation or v < self.m or len(self.rotation[v]) > 1:
                continue
            neighbours = self.rotation.pop(v)
            if neighbours:
                w, = neighbours
                self.rotation[w].remove(v)
                pruned += 1
                if w >= self.m and len(self.rotation[w]) <= 1:
                    prune.append(w)
        after_edges = max(0, len(self.rotation)-1)
        assert after_edges == before_edges-s+c-pruned
        self.peak_vertices = max(self.peak_vertices, len(self.rotation))
        step = dict(x=x, y=y, path_edges=s, branching_visits=branches,
                    degree_two_visits=s-1-branches, new_sectors=c,
                    pruned_edges=pruned, edges_after=after_edges,
                    branching_degrees=dict(branch_degrees))
        self.steps.append(step)
        return step

    def write_batch(self, pairs):
        """Apply the minimal Steiner-subtree update to a noncrossing batch.

        Only the endpoint set controls the retained-tree update.  Check the
        actual matching is noncrossing in the current source contour first.
        """
        endpoints = [v for pair in pairs for v in pair]
        assert len(set(endpoints)) == len(endpoints) and endpoints
        selected = set(endpoints)
        assert selected <= self.unused
        mate = {x: y for x, y in pairs for x, y in ((x, y), (y, x))}
        stack = []
        for v in sorted(selected):
            if mate[v] > v:
                stack.append(v)
            else:
                assert stack and stack.pop() == mate[v], 'crossing batch'
        assert not stack
        root = min(selected)
        parent, order = {root: None}, [root]
        for v in order:
            for w in self.rotation[v]:
                if w not in parent:
                    parent[w] = v
                    order.append(w)
        active, subtree = set(selected), defaultdict(set)
        for v in reversed(order[1:]):
            if v in active:
                p = parent[v]
                active.add(p)
                subtree[v].add(p)
                subtree[p].add(v)
        vertices = set(subtree)
        s = len(vertices)-1
        assert selected <= vertices and s >= 2
        before_edges = len(self.rotation)-1
        passages = [v for v in vertices if len(subtree[v]) == 2
                    and len(self.rotation[v]) >= 3]
        degree_two = sum(len(subtree[v]) == len(self.rotation[v]) == 2
                         for v in vertices)
        junctions = sum(len(subtree[v]) >= 3 for v in vertices)
        # Cache the restricted successor and intervening sector once per
        # directed subtree edge; high-valence stars must not be rescanned
        # independently at every visit of their contour.
        turns = {}
        for v in vertices:
            rotation = self.rotation[v]
            positions = [(j, w) for j, w in enumerate(rotation) if w in subtree[v]]
            for i, (a, previous) in enumerate(positions):
                b, following = positions[(i+1) % len(positions)]
                sector = rotation[a+1:b] if b > a else rotation[a+1:]+rotation[:b]
                turns[previous, v] = following, sector
        h, fan_order = self.fresh(), []
        dart = root, next(iter(subtree[root]))
        first, seen = dart, set()
        while dart not in seen:
            seen.add(dart)
            a, b = dart
            following, sector = turns[a, b]
            if sector:
                copy = self.fresh()
                self.rotation[copy] = [h]+sector
                fan_order.append(copy)
                for child in sector:
                    child_rotation = self.rotation[child]
                    child_rotation[child_rotation.index(b)] = copy
            dart = b, following
        assert dart == first and len(seen) == 2*s
        degrees = Counter(len(self.rotation[v]) for v in passages)
        for v in vertices:
            del self.rotation[v]
        self.rotation[h] = fan_order
        c, k = len(fan_order), len(pairs)
        assert c <= 2*len(passages)+6*k-6
        self.unused.difference_update(selected)
        prune, pruned = deque([h]), 0
        while prune:
            v = prune.popleft()
            if v not in self.rotation or v < self.m or len(self.rotation[v]) > 1:
                continue
            neighbours = self.rotation.pop(v)
            if neighbours:
                w, = neighbours
                self.rotation[w].remove(v)
                pruned += 1
                if w >= self.m and len(self.rotation[w]) <= 1:
                    prune.append(w)
        after_edges = max(0, len(self.rotation)-1)
        assert after_edges == before_edges-s+c-pruned
        self.peak_vertices = max(self.peak_vertices, len(self.rotation))
        step = dict(batch_pairs=k, selected_sources=2*k, path_edges=s,
                    branching_visits=len(passages), junction_visits=junctions,
                    degree_two_visits=degree_two, new_sectors=c,
                    pruned_edges=pruned, edges_after=after_edges,
                    branching_degrees=dict(degrees))
        self.steps.append(step)
        return step

    def leaf_order(self):
        if not self.rotation:
            return []
        start = min(self.unused)
        dart = start, self.rotation[start][0]
        first, order = dart, []
        successors = {(rot[j-1], v): (v, w)
                      for v, rot in self.rotation.items() for j, w in enumerate(rot)}
        seen_darts = set()
        while dart not in seen_darts:
            seen_darts.add(dart)
            a, b = dart
            if a < self.m:
                order.append(a)
            dart = successors[a, b]
        assert dart == first
        assert len(seen_darts) == 2*(len(self.rotation)-1)
        return order

    def check(self):
        if not self.unused:
            assert not self.rotation
            return
        assert set(v for v in self.rotation if v < self.m) == self.unused
        darts = {(v, w) for v, rot in self.rotation.items() for w in rot}
        for v, rot in self.rotation.items():
            assert len(rot) == len(set(rot))
            assert len(rot) == 1 if v < self.m else len(rot) >= 2
            for w in rot:
                assert (w, v) in darts
        assert sum(map(len, self.rotation.values())) == 2*(len(self.rotation)-1)
        assert self.leaf_order() == sorted(self.unused)

    def result(self):
        assert not self.rotation and not self.unused
        sums = {name: sum(row[name] for row in self.steps)
                for name in ('path_edges', 'branching_visits', 'degree_two_visits',
                             'new_sectors', 'pruned_edges')}
        assert sums['path_edges'] == self.m+sums['new_sectors']-sums['pruned_edges']
        pair_count = sum(row.get('batch_pairs', 1) for row in self.steps)
        batch_allowance = sum(6*row.get('batch_pairs', 1)-6 for row in self.steps)
        assert sums['path_edges'] <= self.m+2*sums['branching_visits']+batch_allowance
        degrees = Counter()
        for row in self.steps:
            degrees.update(row['branching_degrees'])
        return dict(m=self.m, pairs=pair_count, batches=len(self.steps), **sums,
                    branching_per_site=sums['branching_visits']/self.m,
                    branching_over_m_log2m=sums['branching_visits']/(self.m*math.log2(self.m)),
                    path_per_site=sums['path_edges']/self.m,
                    exact_host_tetrahedra=10*self.m+8*sums['path_edges'],
                    max_path_edges=max(row['path_edges'] for row in self.steps),
                    peak_tree_vertices=self.peak_vertices,
                    branching_degree_histogram=dict(sorted(degrees.items())))


def self_test():
    # Hand-computed four-site states distinguish adjacent and crossing pairs.
    a = PlaneTree(4)
    first = a.write(0, 1)
    a.check()
    assert (first['path_edges'], first['branching_visits'], first['new_sectors'],
            first['pruned_edges']) == (2, 1, 1, 1)
    assert sorted(map(len, a.rotation.values())) == [1, 1, 2]
    a.write(2, 3)
    a.check()
    assert a.result()['path_edges'] == 4
    b = PlaneTree(4)
    first = b.write(0, 2)
    b.check()
    assert (first['path_edges'], first['branching_visits'], first['new_sectors'],
            first['pruned_edges']) == (2, 1, 2, 0)
    assert sorted(map(len, b.rotation.values())) == [1, 1, 2, 2, 2]
    b.write(1, 3)
    b.check()
    assert b.result()['path_edges'] == 6
    c = PlaneTree(6)
    c.write(0, 3)
    c.check()
    middle = c.write(1, 2)
    c.check()
    assert middle['pruned_edges'] == 3
    c.write(4, 5)
    c.check()
    assert c.result()['path_edges'] == 6
    dense = PlaneTree(8)
    dense.write_batch([(0, 6), (1, 4)])
    dense.check()
    dense.write_batch([(2, 7), (3, 5)])
    dense.check()
    assert dense.result()['branching_visits'] == 0
    assert dense.result()['path_edges'] == 11
    # An exhaustive ordered pair schedule check at six sites exercises every
    # rotation case; endpoint orientation reversals give the same result.
    def schedules(left):
        if not left:
            yield []
        else:
            for j, x in enumerate(left):
                for y in left[j+1:]:
                    for tail in schedules([v for v in left if v not in (x, y)]):
                        yield [(x, y)]+tail
    count = 0
    for schedule in schedules(list(range(6))):
        trees = [PlaneTree(6), PlaneTree(6), PlaneTree(6)]
        for x, y in schedule:
            rows = [trees[0].write(x, y), trees[1].write(y, x),
                    trees[2].write_batch([(x, y)])]
            for tree in trees:
                tree.check()
            assert all(rows[0][key] == row[key] for row in rows[1:]
                       for key in ('path_edges', 'branching_visits', 'new_sectors', 'pruned_edges'))
        assert trees[0].result() == trees[1].result() == trees[2].result()
        count += 1
    assert count == 90
    return dict(hand_states=4, exhaustive_six_site_ordered_schedules=count,
                independent_generic_contour_matches_pair_algorithm=True,
                endpoint_orientation_invariance=True,
                rotation_leaf_order=True, recursive_helper_pruning=True)


def run(m, seed, schedule, check_every):
    rng = random.Random(seed)
    order = list(range(m))
    rng.shuffle(order)
    pairs = list(zip(order[::2], order[1::2]))
    if schedule == 'minimum':
        pairs = sorted(tuple(sorted(pair)) for pair in pairs)
    tree = PlaneTree(m)
    begin = time.perf_counter()
    for j, (x, y) in enumerate(pairs):
        tree.write(x, y)
        if (j+1) % check_every == 0 or j+1 == len(pairs):
            tree.check()
    return dict(seed=seed, schedule=schedule, check_every=check_every,
                seconds=time.perf_counter()-begin, **tree.result())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    parser.add_argument('--sizes', nargs='+', type=int, default=[])
    parser.add_argument('--seeds', type=int, default=8)
    parser.add_argument('--schedules', nargs='+', choices=['random', 'minimum'],
                        default=['random', 'minimum'])
    parser.add_argument('--check-every', type=int, default=1)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    tests = self_test()
    records = []
    for m in args.sizes:
        for schedule in args.schedules:
            for seed in range(args.seeds):
                row = run(m, seed, schedule, args.check_every)
                records.append(row)
                print(json.dumps({key: row[key] for key in
                      ('m', 'seed', 'schedule', 'branching_visits', 'branching_per_site',
                       'path_edges', 'path_per_site', 'seconds')}), flush=True)
                if args.output:
                    args.output.write_text(json.dumps(dict(self_tests=tests, records=records), indent=2)+'\n')
    if not args.sizes:
        print(json.dumps(tests, indent=2))


if __name__ == '__main__':
    main()
