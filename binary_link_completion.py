"""Count single-link realizations by signed equalities when each dart has at most two possible three-cycles."""
import argparse
from collections import Counter
import json
import sys

from dessin_census import bipyramid, chart, cusp_cycles, rotate
from link_completion_sat import modular_components, pairing_options


def rotate_cycle(cycle):
    """Start the directed three-cycle at its least dart."""
    index = cycle.index(min(cycle))
    return cycle[index:] + cycle[:index]


def supported_cycles(successor, masks):
    """Delete whole options with an arrow that has no surviving three-cycle."""
    option_sizes = Counter(option for row in successor for option in row.values())
    fixed = {row[x] for x, row in enumerate(successor) if x in row}
    cycles = {}
    for x, row in enumerate(successor):
        for y, first in row.items():
            if y <= x or first in fixed:
                continue
            for z, second in successor[y].items():
                if z <= x or y == z:
                    continue
                third = successor[z].get(x)
                if third is None:
                    continue
                options = frozenset((first, second, third))
                if not options.isdisjoint(fixed):
                    continue
                covered = 0
                for option in options:
                    if covered & masks[option]:
                        break
                    covered |= masks[option]
                else:
                    cycles[x, y, z] = (first, second, third)
    while True:
        used_arrows = {(source, option) for cycle, options in cycles.items()
                       for source, option in zip(cycle, options)}
        supported = Counter(option for _, option in used_arrows)
        invalid = {option for option, size in supported.items()
                   if size < option_sizes[option]}
        if not invalid:
            return cycles
        cycles = {cycle: options for cycle, options in cycles.items()
                  if invalid.isdisjoint(options)}


class Parity:
    """Union-find for Boolean variables, with variable zero fixed to false."""
    def __init__(self, variables):
        self.parent = list(range(variables + 1))
        self.size = [1] * (variables + 1)
        self.delta = [0] * (variables + 1)
        self.consistent = True

    def copy(self):
        clone = Parity(0)
        clone.parent = self.parent.copy()
        clone.size = self.size.copy()
        clone.delta = self.delta.copy()
        clone.consistent = self.consistent
        return clone

    def find(self, x):
        if self.parent[x] != x:
            parent = self.parent[x]
            root, difference = self.find(parent)
            self.parent[x] = root
            self.delta[x] ^= difference
        return self.parent[x], self.delta[x]

    def equate(self, left, right):
        """An encoded literal is twice its variable plus its negation bit."""
        a, sign_a = self.find(left // 2)
        b, sign_b = self.find(right // 2)
        parity = (left & 1) ^ (right & 1) ^ sign_a ^ sign_b
        if a == b:
            if parity:
                self.consistent = False
            return
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]
        self.delta[b] = parity

    def count(self):
        if not self.consistent:
            return 0
        roots = sum(i == p for i, p in enumerate(self.parent))
        return 1 << (roots - 1)

    def assignment(self):
        """Choose zero on each free root and an offset on the root of the constant."""
        constant_root, constant_sign = self.find(0)
        result = []
        for x in range(len(self.parent)):
            root, sign = self.find(x)
            result.append(sign ^ (constant_sign if root == constant_root else 0))
        return result


def link_automorphisms(t):
    reference, order, _ = chart(t, 0)
    for root in range(len(t)):
        key, target_order, _ = chart(t, root)
        if key == reference:
            image = [0] * len(t)
            for x, y in zip(order, target_order):
                image[x] = y
            yield image


def solve(t):
    size = len(t)
    if not size or size % 12 or sorted(t) != list(range(size)):
        raise ValueError("Expected a side permutation on 12N darts.")
    if any(t[x] == x or t[t[x]] != x for x in range(size)):
        raise ValueError("The side permutation must be a fixed-point-free involution.")
    cusps = cusp_cycles(t)
    component_count, _ = modular_components(t, cusps)
    if component_count != 1:
        raise ValueError("Expected a single connected oriented planar link.")
    successor, _, masks = pairing_options(cusps, size)
    candidates = supported_cycles(successor, masks)
    local = [[] for _ in t]
    for cycle in candidates:
        for x in cycle:
            local[x].append(cycle)
    profile = dict(sorted(Counter(map(len, local)).items()))
    result = {"cycles_per_dart": profile}
    if 0 in profile:
        return dict(result, status="unsatisfiable", fixed_darts=0, oriented_classes=0)
    if max(profile) > 2:
        return dict(result, status="outside_binary_class")

    variables = 0
    choices = []
    for orbits in local:
        if len(orbits) == 1:
            choices.append({orbits[0]: 1})
        else:
            variables += 1
            choices.append({orbits[0]: 2 * variables + 1, orbits[1]: 2 * variables})
    parity = Parity(variables)
    for cycle in candidates:
        x, y, z = cycle
        parity.equate(choices[x][cycle], choices[y][cycle])
        parity.equate(choices[x][cycle], choices[z][cycle])

    option_literals = {}
    for x, row in enumerate(successor):
        event = {}
        for cycle, literal in choices[x].items():
            option = candidates[cycle][cycle.index(x)]
            event[option] = 1 if option in event else literal
        for option in row.values():
            literal = event.get(option, 0)
            if option in option_literals:
                parity.equate(literal, option_literals[option])
            else:
                option_literals[option] = literal
    fixed_count = parity.count()
    if not fixed_count:
        return dict(result, status="unsatisfiable", fixed_darts=0, oriented_classes=0)

    values = parity.assignment()
    a = []
    for x, states in enumerate(choices):
        cycle = next(c for c, literal in states.items()
                     if values[literal // 2] ^ (literal & 1))
        a.append(cycle[(cycle.index(x) + 1) % 3])
    u = [a[rotate(x, 1)] for x in range(size)]
    total = 0
    group_size = 0
    for image in link_automorphisms(t):
        parity_fixed = parity.copy()
        for cycle in candidates:
            x = cycle[0]
            target = rotate_cycle(tuple(image[y] for y in cycle))
            parity_fixed.equate(choices[x][cycle], choices[image[x]].get(target, 0))
        total += parity_fixed.count()
        group_size += 1
    if total % group_size:
        raise ArithmeticError("The fixed-point sum is not divisible by the group order.")
    return dict(result, status="realizable", fixed_darts=fixed_count,
                oriented_classes=total // group_size, involution=u)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bipyramid", type=int, help="Use this equatorial size instead of reading JSON.")
    args = parser.parse_args()
    raw = bipyramid(args.bipyramid) if args.bipyramid is not None else json.load(sys.stdin)
    print(json.dumps(solve(raw)))
