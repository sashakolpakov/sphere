"""Compare the Coxeter criterion with Regina on every regular table through degree 12."""

import ast
import subprocess
from collections import Counter
from itertools import combinations, product
from math import prod

from verify_full_wreath_native_doubling import compose, cycles, inverse, triangulation


def small_group_tables(bound):
    program = """
SizeScreen([100000,100]);;
for n in [1..BOUND] do
  for id in [1..NumberSmallGroups(n)] do
    el := Elements(SmallGroup(n,id));;
    Print(List(el, x -> List(el, y -> Position(el,x*y)-1)), "\\n");
  od;
od;
QUIT;
""".replace("BOUND", str(bound))
    result = subprocess.run(["gap", "-q", "-b"], input=program, text=True,
                            capture_output=True, check=True)
    return [ast.literal_eval(line) for line in result.stdout.splitlines() if line.strip()]


def canonical_triple(generators):
    order = [0]
    names = {0: 0}
    record = []
    for i in order:
        for p in generators:
            j = p[i]
            if j not in names:
                names[j] = len(order)
                order.append(j)
            record.append(names[j])
    if len(order) == len(generators[0]):
        return tuple(record)
    return None


def relative_order(p, q):
    lengths = {len(c) for c in cycles(compose(p, inverse(q)))}
    assert len(lengths) == 1
    return lengths.pop()


def connected_order(component, neighbours, orders):
    size = len(component)
    if size == 1:
        return 2
    if size == 2:
        i, j = sorted(component)
        return 2 * orders[i, j]
    degrees = sorted(len(neighbours[i]) for i in component)
    if degrees == [1, 1, 1, 3]:
        return 192 if all(orders[i, j] == 3 for i, j in combinations(sorted(component), 2)
                          if j in neighbours[i]) else 0
    if degrees != [1, 1] + [2] * (size - 2):
        return 0
    i = min(v for v in component if len(neighbours[v]) == 1)
    previous = None
    labels = []
    while True:
        choices = neighbours[i] - {previous}
        if not choices:
            break
        j, = choices
        labels.append(orders[min(i, j), max(i, j)])
        previous, i = i, j
    labels = min(tuple(labels), tuple(reversed(labels)))
    return {(3, 3): 24, (3, 4): 48, (3, 5): 120, (3, 3, 3): 120,
            (3, 3, 4): 384, (3, 4, 3): 1152, (3, 3, 5): 14400}.get(labels, 0)


def coxeter_order(slots):
    items = list(dict.fromkeys(tuple(p) for p in slots))
    neighbours = [set() for _ in items]
    orders = {}
    for i, j in combinations(range(len(items)), 2):
        orders[i, j] = relative_order(items[i], items[j])
        if orders[i, j] > 2:
            neighbours[i].add(j)
            neighbours[j].add(i)
    unseen = set(range(len(items)))
    factors = []
    while unseen:
        todo = [min(unseen)]
        component = set(todo)
        for i in todo:
            for j in neighbours[i] - component:
                component.add(j)
                todo.append(j)
        unseen -= component
        factors.append(connected_order(component, neighbours, orders))
    return prod(factors)


def census(bound):
    tested, passing = Counter(), Counter()
    for group in small_group_tables(bound):
        n = len(group)
        readings = set()
        passports = set()
        for generators in product(group, repeat=3):
            key = canonical_triple(generators)
            if key is None or key in readings:
                continue
            readings.add(key)
            slots = (*generators, tuple(range(n)))
            expected = coxeter_order(slots) == 2 * n
            native = triangulation(slots)
            assert native.isSphere() == expected, (n, key)
            tested[n] += 1
            if expected:
                passport = tuple(relative_order(p, q) for p, q in combinations(slots, 2))
                assert passport not in passports
                passports.add(passport)
                passing[n] += 1
    return tested, passing


if __name__ == "__main__":
    tested, passing = census(12)
    for n in sorted(tested):
        print(f"{n}: {passing[n]} passing regular actions among {tested[n]}")
