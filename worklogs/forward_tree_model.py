"""Ordered copy/anchor/prune model of the material forward lookup tree.

This models unit lookup edges, including unary corridors. It supplies no
asymptotic cost theorem. A material execution must validate the bank convention.
"""
from dataclasses import dataclass, field
from random import Random


@dataclass(eq=False)
class Gap:
    lo: int
    hi: int
    node: object = None


@dataclass(eq=False)
class Node:
    name: tuple
    token: object = None
    frozen: bool = False
    children: list = field(default_factory=list)
    parent: object = None
    gap: object = None
    mass: int = 0
    lo: int = 0
    hi: int = -1
    pending: bool = False
    frontier: int = 0

    def attach(self, child):
        assert child.mass
        self.children.append(child)
        child.parent = self

    def refresh(self):
        intervals = [(c.lo, c.hi, c.mass) for c in self.children]
        if self.gap is not None:
            intervals.append((self.gap.lo, self.gap.hi, self.gap.hi - self.gap.lo + 1))
            self.gap.node = self
        self.mass = sum(t[2] for t in intervals)
        self.lo = min((t[0] for t in intervals), default=0)
        self.hi = max((t[1] for t in intervals), default=-1)
        self.frontier = int(self.gap is not None) + sum(
            1 if child.pending else child.frontier for child in self.children)


def paired_order(keys, rng):
    if not keys:
        return []
    middle = len(keys) // 2
    left, right = paired_order(keys[:middle], rng), paired_order(keys[middle + 1:], rng)
    assert len(left) == len(right)
    result = [keys[middle]]
    for a, b in zip(left, right):
        result.extend((a, b) if rng.randrange(2) else (b, a))
    return result


def geometric_depths(distance, denominator=1):
    """Internal anchors with residual distance at most j/(denominator+1).

    denominator=1 gives the original dyadic policy. Endpoints are supplied by
    write(). For each integer station j, use the greatest anchor at most j.
    """
    assert isinstance(denominator, int) and denominator >= 1
    result, station = [], 1
    while station < distance:
        result.append(station)
        station += max(1, station // denominator)
    return result


class Model:
    def __init__(self, count, near_is_less=True):
        self.root = Node(('b', 0), ('b', 0))
        gap = Gap(0, count - 1, self.root)
        self.root.gap = gap
        self.root.refresh()
        self.gaps = [gap] * count
        self.near_is_less = near_is_less
        self.stage = 0

    def path(self, target):
        node, result = self.gaps[target].node, []
        while node is not None:
            result.append(node)
            node = node.parent
        assert result[-1] is self.root
        return result[::-1]

    def _bank(self, lo, hi, target):
        assert hi < target or lo > target, (lo, hi, target)
        less = hi < target
        return 0 if less == self.near_is_less else 1

    def _split_gap(self, target):
        gap = self.gaps[target]
        lo, hi = gap.lo, gap.hi
        self.gaps[target] = None
        pieces = [(lo, target - 1), (target + 1, hi)]
        pieces = [(a, b) for a, b in pieces if a <= b]
        pieces.sort(key=lambda p: p[1] - p[0], reverse=True)
        result = []
        for index, (a, b) in enumerate(pieces):
            if index == 0:
                gap.lo, gap.hi = a, b
                new = gap
            else:
                new = Gap(a, b)
                for key in range(a, b + 1):
                    self.gaps[key] = new
            result.append(new)
        return result

    def freeze(self):
        """Mark the current nonroot tree for a frozen-suffix sweep."""
        stack = [self.root]
        while stack:
            node = stack.pop()
            node.frozen = node is not self.root
            stack.extend(node.children)

    def write(self, target, sweep=False, depths=None, *, far_only=False,
              promote_depths=()):
        path = self.path(target)
        distance = len(path) - 1
        anchors = {0, distance}
        first_old = next((j for j, node in enumerate(path) if node.frozen), len(path))
        if sweep and first_old < len(path):
            assert all(node.frozen for node in path[first_old:])
            anchors.add(first_old)
            for j in range(first_old, len(path)):
                if path[j].gap is not None or len(path[j].children) >= 2:
                    anchors.add(j)
        prefix_end = first_old if sweep else distance
        if depths is None:
            anchors.update(geometric_depths(min(prefix_end, distance)))
        else:
            assert all(isinstance(j, int) and 0 <= j <= distance for j in depths)
            anchors.update(depths)
        self.last_anchors = sorted(anchors - {0, distance})
        promote = set(promote_depths)
        if promote and (not far_only or not promote <= set(self.last_anchors)):
            raise ValueError("Abstract successor promotion needs internal far anchors")
        self.last_promotions = []
        self.last_fresh_length = min(first_old, len(path)) - 1 if sweep else distance
        chords = len(anchors - {0, distance})
        terminal = self._split_gap(target)
        copies = [[Node(node.name, node.token, node.frozen) for node in path] for _ in range(2)]
        for j in range(distance, -1, -1):
            old = path[j]
            next_node = path[j + 1] if j < distance else None
            for child in old.children:
                if child is not next_node:
                    bank = self._bank(child.lo, child.hi, target)
                    copies[bank][j].attach(child)
            payloads = terminal if j == distance else ([old.gap] if old.gap is not None else [])
            for gap in payloads:
                bank = self._bank(gap.lo, gap.hi, target)
                assert copies[bank][j].gap is None
                copies[bank][j].gap = gap
            for bank in (0, 1):
                retain_edge = j + 1 not in anchors or (far_only and bank == 0)
                if j < distance and retain_edge and copies[bank][j + 1].mass:
                    copies[bank][j].attach(copies[bank][j + 1])
                copies[bank][j].refresh()

        owner_plus = Node(('owner', self.stage), ('owner+', self.stage))
        owner_minus = Node(('owner', self.stage), ('owner-', self.stage))
        centre = Node(('centre', self.stage), ('centre', self.stage))
        for j in sorted(anchors):
            if copies[1][j].mass:
                chunk = copies[1][j]
                if j in promote:
                    assert chunk.gap is None and chunk.token[0] == 'owner-'
                    self.last_promotions.append((chunk.token, len(chunk.children)))
                    for child in chunk.children:
                        owner_minus.attach(child)
                else:
                    owner_minus.attach(chunk)
            if j and not far_only and copies[0][j].mass:
                owner_plus.attach(copies[0][j])
        owner_minus.refresh()
        if owner_minus.mass:
            centre.attach(owner_minus)
        centre.refresh()
        if centre.mass:
            owner_plus.attach(centre)
        owner_plus.refresh()
        self.root = copies[0][0]
        if owner_plus.mass:
            self.root.attach(owner_plus)
        self.root.refresh()
        self.last_births = (owner_plus, centre, owner_minus)
        self.stage += 1
        return distance + 2, chords

    def audit(self, *, allow_equal_blue=False):
        seen, stack = set(), [self.root]
        while stack:
            node = stack.pop()
            assert id(node) not in seen
            seen.add(id(node))
            intervals = [(c.lo, c.hi) for c in node.children]
            if node.gap is not None:
                gap = node.gap
                assert gap.node is node
                assert all(self.gaps[k] is gap for k in range(gap.lo, gap.hi + 1))
                intervals.append((gap.lo, gap.hi))
            intervals.sort()
            assert all(b < c for (_, b), (c, _) in zip(intervals, intervals[1:]))
            assert node.mass == sum(c.mass for c in node.children) + (
                node.gap.hi - node.gap.lo + 1 if node.gap else 0)
            assert node.frontier == int(node.gap is not None) + sum(
                1 if child.pending else child.frontier for child in node.children)
            for child in node.children:
                assert child.parent is node and child.mass
                assert allow_equal_blue or child.name != node.name, 'Lookup edge repeats its true blue endpoint'
            stack.extend(node.children)
        assert self.root.mass == sum(g is not None for g in self.gaps)
        return len(seen)

    def audit_birth_suffixes(self, saved):
        """A retained non-b token never changes its suffix to a fixed target."""
        for target, gap in enumerate(self.gaps):
            if gap is None:
                continue
            tokens = [node.token for node in self.path(target)]
            non_b = [token for token in tokens if token[0] != 'b']
            assert len(non_b) == len(set(non_b))
            for j, token in enumerate(tokens):
                if token[0] == 'b':
                    continue
                key, suffix = (token, target), tuple(tokens[j:])
                if key not in saved:
                    assert token[1] == self.stage - 1, 'Old token gained a target'
                    saved[key] = suffix
                else:
                    assert saved[key] == suffix, 'A retained old token changed its suffix'


def run(count=15, seed=1729, random_order=False, near_is_less=True):
    rng = Random(seed)
    targets = list(range(count))
    if random_order:
        rng.shuffle(targets)
    else:
        targets = paired_order(targets, rng)
    model = Model(count, near_is_less)
    rows, suffixes = [], {}
    for target in targets:
        rows.append(model.write(target))
        if count <= 31:
            model.audit()
            model.audit_birth_suffixes(suffixes)
    return dict(targets=targets, rows=rows, total_length=sum(r[0] for r in rows),
                total_chords=sum(r[1] for r in rows))


def run_level_sweep(count=15, seed=1729):
    targets = paired_order(list(range(count)), Random(seed))
    model = Model(count)
    rows, phases, suffixes = [], [], {}
    for step, target in enumerate(targets):
        if (step + 1) & step == 0:
            start_edges = model.audit() - 1
            model.freeze()
            phase_length = step + 1
            fresh, cost = 0, 0
        row = model.write(target, sweep=True)
        rows.append(row)
        fresh += model.last_fresh_length
        cost += row[0]
        if count <= 31:
            model.audit()
            model.audit_birth_suffixes(suffixes)
        if step + 1 == 2 * phase_length - 1:
            end_edges = model.audit() - 1
            old_terminals, stack = 0, [model.root]
            while stack:
                node = stack.pop()
                if node.frozen:
                    assert node.name[0] == 'b' and not node.children and node.gap is not None
                    old_terminals += 1
                stack.extend(node.children)
            assert old_terminals <= 2 * phase_length
            assert end_edges <= fresh + 6 * phase_length
            assert cost <= fresh + start_edges + 3 * phase_length
            phases.append(dict(queries=phase_length, start_edges=start_edges,
                               end_edges=end_edges, fresh=fresh, cost=cost,
                               old_terminal_nodes=old_terminals))
    total = sum(r[0] for r in rows)
    assert total <= 2 * sum(p['fresh'] for p in phases) + 9 * count
    return dict(targets=targets, rows=rows, phases=phases, total_length=total,
                total_chords=sum(r[1] for r in rows))


if __name__ == '__main__':
    import argparse, json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--count', type=int, default=15)
    parser.add_argument('--seed', type=int, default=1729)
    parser.add_argument('--random-order', action='store_true')
    parser.add_argument('--near-is-greater', action='store_true')
    parser.add_argument('--level-sweep', action='store_true')
    args = parser.parse_args()
    if args.level_sweep and (args.random_order or args.near_is_greater):
        parser.error('--level-sweep uses the paired order and the near-is-less bank')
    result = (run_level_sweep(args.count, args.seed) if args.level_sweep else
              run(args.count, args.seed, args.random_order, not args.near_is_greater))
    print(json.dumps(result, indent=2))
