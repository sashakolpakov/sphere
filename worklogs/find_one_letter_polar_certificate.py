"""Exact one-letter sphere-certificate search on a common polar port circle.

Use --word FILE for JSON from verify_polar_switch_ports.py --words, or generate
an actual synchronized terminal history with --period, --stations, --depth,
--seed and --bypass-rate (requires Regina). Success writes the two disk
matchings to stdout using indices in the original north word for both sides.
"""

import argparse
import json
import random
import sys
from collections import deque
from itertools import combinations, product


def members(bits):
    while bits:
        first = bits & -bits
        yield first.bit_length() - 1
        bits ^= first


class Diagram:
    def __init__(self, seeds, edge_ends, word):
        self.seeds = seeds
        self.edges = tuple(edge_ends)
        self.positions = [[] for _ in self.edges]
        for i, item in enumerate(word):
            self.positions[item].append(i)
        if not all(len(p) == 2 for p in self.positions):
            raise ValueError("each chord must have two distinct port occurrences")
        if not all(0 <= a < b < seeds for a, b in self.edges):
            raise ValueError("switches must join two distinct seeds")
        self.cross = [0] * len(self.edges)
        for i, (left, right) in enumerate(self.positions):
            for j in range(i):
                a, b = self.positions[j]
                if (left < a < right) != (left < b < right):
                    self.cross[i] |= 1 << j
                    self.cross[j] |= 1 << i
        self.all = (1 << len(self.edges)) - 1

    def forest(self, indices):
        component = list(range(self.seeds))
        for i in indices:
            a, b = self.edges[i]
            x, y = component[a], component[b]
            if x == y:
                return None
            component = [x if c == y else c for c in component]
        return component

    def extend(self, deleted, component):
        tree = deleted
        for i in members(self.all ^ deleted):
            a, b = self.edges[i]
            x, y = component[a], component[b]
            if x != y:
                tree |= 1 << i
                component = [x if c == y else c for c in component]
        if tree.bit_count() != self.seeds - 1:
            raise ValueError("the seed graph must be connected")
        return tree

    def odd_cycle_or_colors(self, active):
        colors, parent = {}, {}
        for root in members(active):
            if root in colors:
                continue
            colors[root] = 0
            parent[root] = None
            waiting = deque([root])
            while waiting:
                x = waiting.popleft()
                for y in members(self.cross[x] & active):
                    if y not in colors:
                        colors[y] = 1 - colors[x]
                        parent[y] = x
                        waiting.append(y)
                    elif colors[y] == colors[x]:
                        left = [x]
                        while parent[left[-1]] is not None:
                            left.append(parent[left[-1]])
                        left_set = set(left)
                        right = []
                        while y not in left_set:
                            right.append(y)
                            y = parent[y]
                        cycle = left[:left.index(y) + 1] + right[::-1]
                        assert len(cycle) >= 3 and len(cycle) % 2
                        assert all(self.cross[a] & (1 << b)
                                   for a, b in zip(cycle, cycle[1:] + cycle[:1]))
                        return cycle, None
        return None, colors

    def verify(self, certificate):
        tree, north, south = map(set, certificate)
        assert tree | north | south == set(range(len(self.edges)))
        assert not (tree & north or tree & south or north & south)
        assert len(tree) == self.seeds - 1 and self.forest(tree) is not None
        for matching in (north, south):
            mask = sum(1 << i for i in matching)
            assert all(not (self.cross[i] & mask) for i in matching)

    def solve(self):
        component = list(range(self.seeds))
        self.extend(0, component)  # The full seed graph must admit a spanning tree.
        pending = [(0, component)]
        seen = set()
        while pending:
            deleted, component = pending.pop()
            if deleted in seen:
                continue
            seen.add(deleted)
            active = self.all ^ deleted
            cycle, colors = self.odd_cycle_or_colors(active)
            if cycle is None:
                tree = self.extend(deleted, component)
                result = (list(members(tree)),
                          [i for i in members(self.all ^ tree) if colors[i] == 0],
                          [i for i in members(self.all ^ tree) if colors[i] == 1])
                self.verify(result)
                return result, len(seen)
            if deleted.bit_count() == self.seeds - 1:
                continue
            # Any bipartizing deletion meets this odd cycle. Keep the highest
            # active crossing degree on top of the DFS stack.
            cycle.sort(key=lambda i: -(self.cross[i] & active).bit_count())
            for i in reversed(cycle):
                a, b = self.edges[i]
                x, y = component[a], component[b]
                if x != y:
                    joined = [x if c == y else c for c in component]
                    pending.append((deleted | (1 << i), joined))
        return None, len(seen)

    def brute_force(self):
        """Enumerate all trees and test two-colour constraints by parity."""
        for candidate in combinations(range(len(self.edges)), self.seeds - 1):
            if self.forest(candidate) is None:
                continue
            active = set(range(len(self.edges))) - set(candidate)
            parent = list(range(2 * len(self.edges)))

            def find(x):
                while parent[x] != x:
                    x = parent[x]
                return x

            for x in active:
                for y in members(self.cross[x]):
                    if y in active and x < y:
                        parent[find(2 * x)] = find(2 * y + 1)
                        parent[find(2 * x + 1)] = find(2 * y)
            if all(find(2 * i) != find(2 * i + 1) for i in active):
                return True
        return False


def signed(port):
    return port["page"], port["station"], tuple(sorted(port["seeds"])), port["sign"]


def from_json(data, seed_count=None):
    ports = [signed(port) for port in data["north"]]
    names, numbers, signs, word = [], {}, set(), []
    for page, station, seeds, sign in ports:
        name = (page, station, seeds)
        if sign not in (-1, 1) or (name, sign) in signs:
            raise ValueError("each switch must have one positive and one negative end")
        signs.add((name, sign))
        if name not in numbers:
            numbers[name] = len(names)
            names.append(name)
        word.append(numbers[name])
    if not names:
        raise ValueError("empty terminal port word")
    if seed_count is None:
        seed_count = 1 + max(b for _, _, (_, b) in names)
    if "south" in data:
        south = [signed(port) for port in data["south"]]
        if not south or south[0] not in ports:
            raise ValueError("the two signed port words differ")
        first = ports.index(south[0])
        shift = ports[first:] + ports[:first]
        if south != shift and south != [shift[0], *reversed(shift[1:])]:
            raise ValueError("the two signed port words differ")
    return Diagram(seed_count, [name[2] for name in names], word)


def pair_words(n):
    def build(remaining, partial):
        if not remaining:
            yield tuple(partial)
            return
        first, *other = remaining
        label = n - len(remaining) // 2
        for second in other:
            partial[first] = partial[second] = label
            yield from build([k for k in other if k != second], partial)
    yield from build(list(range(2 * n)), [-1] * (2 * n))


def self_test():
    counts = [0, 0]
    for seeds in (2, 3):
        possible = list(combinations(range(seeds), 2))
        for n in range(2, 6 if seeds == 2 else 5):
            for word in pair_words(n):
                for edges in product(possible, repeat=n):
                    if seeds == 3 and len(set(edges)) == 1:
                        continue
                    diagram = Diagram(seeds, edges, word)
                    result, _ = diagram.solve()
                    assert (result is not None) == diagram.brute_force()
                    counts[result is not None] += 1
    print(f"Exhaustive comparison: {sum(counts)} connected marked inputs, "
          f"{counts[1]} feasible and {counts[0]} infeasible.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--word", help="JSON file from verify_polar_switch_ports.py --words")
    parser.add_argument("--seed-count", type=int)
    parser.add_argument("--period", type=int, default=4)
    parser.add_argument("--stations", type=int, default=9)
    parser.add_argument("--depth", type=int, default=3)
    parser.add_argument("--seed", type=int, default=17)
    parser.add_argument("--bypass-rate", type=float, default=0.15)
    parser.add_argument("--node-choices", help="JSON object of explicit station lists by heap node")
    parser.add_argument("--brute-force", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    if args.word:
        with open(args.word) as file:
            data = json.load(file)
    else:
        from dataclasses import asdict
        from verify_polar_switch_ports import extract, node_choices
        from verify_terminal_slit_links import history

        if args.period < 3 or not 1 <= args.depth <= args.stations or not 0 <= args.bypass_rate <= 1:
            parser.error("use period >= 3, 1 <= depth <= stations, and 0 <= bypass-rate <= 1")
        owners, _, _ = history(args.period, args.stations, args.depth, random.Random(args.seed),
                               args.bypass_rate, synchronized=True, prescribed=node_choices(args.node_choices))
        words = extract(args.period, args.stations, args.depth, owners)
        data = {key: [asdict(p) for p in word] for key, word in words.items()}
    diagram = from_json(data, args.seed_count)
    solution, states = diagram.solve()
    if args.brute_force:
        assert (solution is not None) == diagram.brute_force()
    if solution is None:
        print("null")
        print(f"No one-letter certificate; exhausted {states} forest states.", file=sys.stderr)
    else:
        _, north, south = solution
        print(json.dumps({side: {"pairs": [diagram.positions[i] for i in ids]}
                          for side, ids in (("north", north), ("south", south))}))
        print(f"Verified spanning tree and two noncrossing colour classes; visited {states} states.",
              file=sys.stderr)


if __name__ == "__main__":
    main()
