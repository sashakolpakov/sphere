"""Construct both wreath refinements, replay the six-plat, and check their orders in GAP."""
import argparse
from math import factorial
import subprocess

from verify_symmetric_plat_sphere_covers import compose, cycles, rotations


def endpoints(central, other):
    """Match a central fixed vertex to the other fixed end of its alternating path."""
    matched = {}
    for v, image in enumerate(central):
        if image != v:
            continue
        x = v
        turn = other
        while turn[x] != x:
            x = turn[x]
            turn = central if turn is other else other
        assert other[x] == x
        matched[v] = x
    assert len(set(matched.values())) == len(matched)
    return matched


def construct(parent, word, knot):
    a, b, c = parent
    fixed = [x for x, y in enumerate(b if knot else a) if x == y]
    d = len(a)
    k = 1 + len(word) * (3 if knot else 1)
    rows = [[v * k + j for v in colour for j in range(k)] for colour in parent]

    def add(row, old_vertex, i, j):
        x, y = k * old_vertex + i, k * old_vertex + j
        assert rows[row][x] == x and rows[row][y] == y
        rows[row][x], rows[row][y] = y, x

    if knot:
        left, right = endpoints(b, a), endpoints(b, c)
    for i, tag in enumerate(word):
        v = fixed[tag]
        if knot:
            # A,C are the chain ends; B is a private leaf.
            foot, centre, leaf, exit_foot = range(3*i, 3*i + 4)
            add(0, left[v], foot, centre)
            add(1, v, centre, leaf)
            add(2, right[v], centre, exit_foot)
        else:
            add(0, v, i, i + 1)
    return tuple(map(tuple, rows)), d, k


def verify(rows, d, k, knot, word, gap):
    reached = {0}
    stack = [0]
    while stack:
        v = stack.pop()
        for row in rows:
            w = row[v]
            if w not in reached:
                reached.add(w)
                stack.append(w)
    assert len(reached) == d * k
    assert sum(sum(i < j for i, j in enumerate(row)) for row in rows) == d*k - 1
    if knot:
        for first, second in zip(rows, rows[1:]):
            assert all(45 % len(cycle) == 0 for cycle in cycles(compose(first, second)))
    initial = tuple(row for row in rows for _ in range(2))
    state = list(initial)
    for i in range(13):
        for p in ((1, 3) if i % 2 == 0 else (0, 2, 4)):
            power = (45 if i == 0 else 90) if knot else 30
            x, y = state[p:p + 2]
            for _ in range(power):
                x, y = compose(x, compose(y, x)), x
            state[p:p + 2] = (x, y)
            assert tuple(state) == initial
    if gap:
        generators = ",".join("PermList([" + ",".join(str(j+1) for j in row) + "])"
                              for row in rows)
        expected = factorial(d) * factorial(k)**d // (2 if knot or k % 2 else 1)
        command = f"Print(Size(Group({generators}))={expected});; QUIT;\n"
        result = subprocess.run(["gap", "-q", "-b"], input=command, text=True,
                                capture_output=True, check=True)
        assert result.stdout.strip() == "true", result.stdout
    print(f"{'knot' if knot else 'link'}: d={d}, k={k}, addresses={word},"
          f" tree and braid verified" + (", exact group order verified" if gap else ""))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gap", action="store_true", help="compute all exact image orders")
    args = parser.parse_args()
    for choices in ((1,), (3, 1)):
        for knot, word in ((False, (0, 1, 2, 1)), (False, (0, 1, 2, 1, 2)),
                           (True, (0, 1)), (True, (0, 1, 2, 1))):
            verify(*construct(rotations(choices), word, knot), knot, word, args.gap)
