"""Build the finite weighted graph for uncut register words on an ordered tree."""

from collections import Counter, defaultdict, deque
from itertools import product

from verify_uncut_register_record_cost import ScanState, record_cost, tree_layout


def advance(previous, key, split):
    if previous is None or (previous.key < split) != (key < split):
        return ScanState(key, key, key, previous is not None)
    extreme = max if key < split else min
    return ScanState(key, previous.first_key, extreme(previous.extremum, key),
                     previous.has_prior_run)


def gap_event(left, right, split):
    if left is None:
        return 0, None
    if (left.key < split) != (right.key < split):
        return 1, None
    if not left.has_prior_run or not right.has_prior_run:
        return 0, None
    better = max if left.key < split else min
    extreme = better(left.extremum, right.extremum)
    for near, far in ((left, right), (right, left)):
        if abs(near.first_key - extreme) > 1 and better(near.extremum, far.key) != near.extremum:
            return 1, (near.extremum if near.key != near.extremum else None)
    return 0, None


class Node:
    def __init__(self, layout, lo, hi):
        self.layout = layout
        if layout is None:
            self.starts = [None]
            return
        self.split, left, right = layout
        self.child = (Node(left, lo, self.split), Node(right, self.split, hi))
        self.need_suffix = max(self.split-lo, hi-self.split) >= 3
        right_states = [None]
        self.reverse = defaultdict(list)
        if self.need_suffix:
            seen = {None}
            for old in right_states:
                for key in range(lo, hi):
                    new = advance(old, key, self.split)
                    self.reverse[new, key].append(old)
                    if new not in seen:
                        right_states.append(new)
                        seen.add(new)
        self.starts = list(product([None], right_states, self.child[0].starts, self.child[1].starts))

    def final(self, state):
        if self.layout is None:
            return True
        _, right, a, b = state
        return right is None and self.child[0].final(a) and self.child[1].final(b)

    def transitions(self, state, key):
        if self.layout is None:
            yield None, 0
            return
        left, right, a, b = state
        side = int(key >= self.split)
        if self.need_suffix:
            next_rights = self.reverse.get((right, key), ())
            if not next_rights:
                return
            weight, marker = gap_event(left, right, self.split)
            next_left = advance(left, key, self.split)
        else:
            next_rights = (None,)
            weight, marker = int(left is not None and left != side), None
            next_left = side
        child = self.child[side]
        old = (a, b)[side]
        first_steps = ((old, 0),) if marker is None else child.transitions(old, marker)
        for mid, extra in first_steps:
            for new, cost in child.transitions(mid, key):
                for next_right in next_rights:
                    yield ((next_left, next_right, a if side else new, new if side else b),
                           weight + extra + cost)


def matrix(tree):
    """Return initial states, accepting states and rows with (target, exponent) multiplicities."""
    g, layout = tree_layout(tree)
    root = Node(layout, 0, g)
    states = list(root.starts)
    index = {state: i for i, state in enumerate(states)}
    rows = []
    incoming = defaultdict(set)
    finals = set()
    for i, state in enumerate(states):
        if root.final(state):
            finals.add(i)
        row = Counter()
        for key in range(g):
            for target, cost in root.transitions(state, key):
                if target not in index:
                    index[target] = len(states)
                    states.append(target)
                j = index[target]
                row[j, 1 + cost] += 1
                incoming[j].add(i)
        rows.append(row)
    live = set(finals)
    queue = deque(finals)
    while queue:
        for i in incoming[queue.popleft()]:
            if i not in live:
                live.add(i)
                queue.append(i)
    new_index = {old: new for new, old in enumerate(sorted(live))}
    trimmed = [Counter({(new_index[j], cost): n for (j, cost), n in rows[i].items() if j in live})
               for i in sorted(live)]
    return ([new_index[i] for i in range(len(root.starts)) if i in live],
            {new_index[i] for i in finals}, trimmed)


def histograms(graph, length):
    initial, finals, rows = graph
    active = Counter((i, 0) for i in initial)
    for t in range(length + 1):
        result = Counter()
        for (i, cost), n in active.items():
            if i in finals:
                result[cost] += n
        yield result
        if t == length:
            break
        following = Counter()
        for (i, cost), n in active.items():
            for (j, extra), ways in rows[i].items():
                following[j, cost + extra] += n * ways
        active = following


def check_word(tree, word):
    g, layout = tree_layout(tree)
    root = Node(layout, 0, g)
    active = Counter((s, 0) for s in root.starts)
    for key in word:
        following = Counter()
        for (state, cost), ways in active.items():
            for target, extra in root.transitions(state, key):
                following[target, cost + extra] += ways
        active = following
    accepted = Counter()
    for (state, cost), ways in active.items():
        if root.final(state):
            accepted[cost] += ways
    expected = record_cost(word, tree)
    assert accepted == {expected.cost: 1}
    return expected


if __name__ == '__main__':
    import argparse
    import json

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tree', type=json.loads)
    parser.add_argument('--length', type=int, default=5)
    args = parser.parse_args()
    if args.length < 0:
        parser.error('--length must be nonnegative')
    if args.tree is None:
        balanced = (((0, 1), (2, 3)), ((4, 5), (6, 7)))
        before = (5, 0, 1, 0, 3, 5)
        assert check_word(balanced, before).inserted > 0
        assert check_word(balanced, before[::-1]).inserted > 0
        from random import Random
        rng = Random(171)
        for _ in range(12):
            check_word(balanced, tuple(rng.randrange(8) for _ in range(50)))
    trees = [args.tree] if args.tree is not None else [0, (0, 1), ((0, 1), (2, 3)), (0, (1, (2, 3))),
                                                       ((0, (1, 2)), (3, 4))]
    for tree in trees:
        g, _ = tree_layout(tree)
        graph = matrix(tree)
        for n, result in enumerate(histograms(graph, args.length)):
            if args.tree is None:
                expected = Counter(n+record_cost(w, tree).cost for w in product(range(g), repeat=n))
                assert result == expected
            assert sum(result.values()) == g**n
        print(json.dumps({'tree': tree, 'states': len(graph[2]), 'length': args.length,
                          'cost_counts': dict(sorted(result.items()))}))
