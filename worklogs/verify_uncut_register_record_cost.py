"""Exact unslabbed recursive register cost, with independent run and state implementations.

Trees have nested ordered pairs of children and are labelled 0, ..., g-1 in
leaf order. Use record_cost(word, tree) for exact integer totals. With no
arguments the program runs the cross-checks. For example:

python3 -B worklogs/verify_uncut_register_record_cost.py --tree '[[0,1],[2,3]]' --word 0 3 1 3 2 2 0
"""
from dataclasses import dataclass
from itertools import groupby, product
from random import Random


@dataclass(frozen=True)
class Totals:
    switches: int = 0
    records: int = 0
    inserted: int = 0

    @property
    def cost(self):
        return self.switches + self.records

    def __add__(self, other):
        return Totals(self.switches + other.switches,
                      self.records + other.records,
                      self.inserted + other.inserted)


@dataclass(frozen=True)
class Indicator:
    direction: str
    previous_record: int
    insert: bool


@dataclass(frozen=True)
class Step:
    totals: Totals
    children: tuple
    indicators: tuple


def emit(word, split, indicators):
    children = ([], [])
    for i, key in enumerate(word):
        target = children[int(key >= split)]
        target.append(key)
        if i < len(indicators):
            marker = indicators[i]
            if marker is not None and marker.insert:
                target.append(marker.previous_record)
    return tuple(tuple(part) for part in children)


def run_step(word, split):
    """A record marker at i is put between word[i] and word[i+1]."""
    runs = [list(indices) for _, indices in groupby(range(len(word)),
                                                    key=lambda i: word[i] < split)]
    indicators = [None] * max(0, len(word)-1)
    for indices in runs[1:-1]:
        left = word[indices[0]] < split
        extreme = (max if left else min)(word[i] for i in indices)
        for scan, direction in ((indices, 'prefix'), (indices[::-1], 'suffix')):
            record = word[scan[0]]
            if abs(record - extreme) <= 1:
                continue
            for prev, current in zip(scan, scan[1:]):
                next_record = word[current]
                if (next_record <= record if left else next_record >= record):
                    continue
                gap = min(prev, current)
                assert indicators[gap] is None
                indicators[gap] = Indicator(direction, record, word[prev] != record)
                record = next_record
    records = sum(mark is not None for mark in indicators)
    inserted = sum(mark.insert for mark in indicators if mark is not None)
    totals = Totals(max(0, len(runs)-1), records, inserted)
    return Step(totals, emit(word, split, indicators), tuple(indicators))


@dataclass(frozen=True)
class ScanState:
    key: int
    first_key: int
    extremum: int
    has_prior_run: bool


def states_in_scan(word, split):
    """A deterministic finite scan for fixed g; the opposite scan runs on reversed input."""
    previous = None
    result = []
    for key in word:
        is_left = key < split
        if previous is None or (previous.key < split) != is_left:
            state = ScanState(key, key, key, previous is not None)
        else:
            extremum = (max if is_left else min)(previous.extremum, key)
            state = ScanState(key, previous.first_key, extremum, previous.has_prior_run)
        result.append(state)
        previous = state
    return result


def state_step(word, split):
    forward = states_in_scan(word, split)
    backward = states_in_scan(word[::-1], split)[::-1]
    indicators = []
    switches = records = inserted = 0
    for first, last in zip(forward, backward[1:]):
        is_left = first.key < split
        mark = None
        if (last.key < split) != is_left:
            switches += 1
        elif first.has_prior_run and last.has_prior_run:
            better = max if is_left else min
            extreme = better(first.extremum, last.extremum)
            if abs(first.first_key - extreme) > 1 and better(first.extremum, last.key) != first.extremum:
                mark = Indicator('prefix', first.extremum, first.key != first.extremum)
            if abs(last.first_key - extreme) > 1 and better(last.extremum, first.key) != last.extremum:
                assert mark is None
                mark = Indicator('suffix', last.extremum, last.key != last.extremum)
        if mark is not None:
            records += 1
            inserted += mark.insert
        indicators.append(mark)
    return Step(Totals(switches, records, inserted), emit(word, split, indicators), tuple(indicators))


def tree_layout(tree):
    """Validate the inorder labels and attach the numerical separator to each fork."""
    leaves = []
    def build(node):
        if isinstance(node, int) and not isinstance(node, bool):
            if node != len(leaves):
                raise ValueError('Leaf labels must run from zero in inorder.')
            leaves.append(node)
            return None
        if not isinstance(node, (tuple,list)) or len(node) != 2:
            raise ValueError('An internal tree node must have exactly two children.')
        left = build(node[0])
        split = len(leaves)
        right = build(node[1])
        return split, left, right
    layout = build(tree)
    return len(leaves), layout


def record_cost(word, tree, method='runs'):
    """Return switch, strict-record and virtual-visit counts on every uncut spatial node."""
    g, layout = tree_layout(tree)
    word = tuple(word)
    if any(not isinstance(key,int) or isinstance(key,bool) or not 0 <= key < g for key in word):
        raise ValueError('A visit label is outside the tree.')
    step = {'runs': run_step, 'states': state_step}[method]
    def visit(seq, node):
        if node is None or len(seq) < 2:
            return Totals()
        split, left, right = node
        output = step(seq, split)
        return output.totals + visit(output.children[0],left) + visit(output.children[1],right)
    return visit(word, layout)


def trees(lo,hi):
    if hi-lo == 1:
        yield lo
        return
    for mid in range(lo+1,hi):
        for left in trees(lo,mid):
            for right in trees(mid,hi):
                yield left,right


def subsequence(short, long):
    it = iter(long)
    return all(any(x == y for y in it) for x in short)


def check_join(word, split, cut, full, g):
    a = run_step(word[:cut], split)
    b = run_step(word[cut:], split)
    edge_switch = int(0 < cut < len(word) and (word[cut-1] < split) != (word[cut] < split))
    assert full.totals.switches == a.totals.switches + b.totals.switches + edge_switch
    marked = a.totals + b.totals
    assert 0 <= full.totals.records-marked.records <= 4*(g-1)
    assert 0 <= full.totals.inserted-marked.inserted <= full.totals.records-marked.records
    for left,right,joined in zip(a.children,b.children,full.children,strict=True):
        assert subsequence(left+right,joined)


def self_check():
    words = node_checks = join_checks = full_checks = 0
    for g in range(1,5):
        spatial = tuple(trees(0,g))
        for length in range(6):
            for w in product(range(g),repeat=length):
                words += 1
                for split in range(1,g):
                    root = run_step(w, split)
                    assert root == state_step(w, split)
                    node_checks += 1
                    for cut in range(length+1):
                        check_join(w,split,cut,root,g)
                        join_checks += 1
                for tree in spatial:
                    assert record_cost(w,tree) == record_cost(w,tree,method='states')
                    full_checks += 1
    rng = Random(31452)
    def random_tree(lo,hi):
        if hi-lo == 1:
            return lo
        mid=rng.randrange(lo+1,hi)
        return random_tree(lo,mid),random_tree(mid,hi)
    for g in (5,8,16,32):
        for _ in range(12):
            w = tuple(rng.randrange(g) for _ in range(8*g))
            tree=random_tree(0,g)
            assert record_cost(w,tree) == record_cost(w,tree,method='states')
            full_checks += 1
            split = rng.randrange(1,g)
            full = run_step(w,split)
            assert full == state_step(w,split)
            check_join(w,split,rng.randrange(len(w)+1),full,g)
            node_checks += 1
            join_checks += 1
    print(f'{words} small words, {node_checks} separator comparisons, '
          f'{join_checks} join checks, {full_checks} recursive tree comparisons')


if __name__ == '__main__':
    from argparse import ArgumentParser
    import json
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--tree',type=json.loads)
    parser.add_argument('--word',type=int,nargs='*')
    args=parser.parse_args()
    if args.tree is None and args.word is None:
        self_check()
    elif args.tree is None or args.word is None:
        parser.error('Supply both --tree and --word.')
    else:
        result=record_cost(args.word,args.tree)
        if result != record_cost(args.word,args.tree,method='states'):
            raise RuntimeError('The two independent event counts differ.')
        print(json.dumps({'switches':result.switches,'records':result.records,
                          'inserted':result.inserted,'cost':result.cost}))
