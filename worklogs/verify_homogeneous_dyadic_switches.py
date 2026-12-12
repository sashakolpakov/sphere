"""Compare equatorial matching, framed inverse, and global dyadic exchanges."""

from collections import Counter
from itertools import combinations
from math import comb
from random import Random


def inverse(order):
    result = [0] * len(order)
    for i, value in enumerate(order):
        result[value] = i
    return result


def child_frame(height):
    if height == 0:
        return 0, 0
    site = (1 << height) - 1
    return site, site - 1


def equatorial(width, depth, marks, node=1):
    if depth == 0:
        return list(range(width))
    half = width // 2
    f = equatorial(half, depth - 1, marks, 2 * node)
    g_inv = inverse(equatorial(half, depth - 1, marks, 2 * node + 1))
    matching = []
    for site in range(width):
        rank, side = divmod(site, 2)
        source = 2 * f[rank] + (side ^ ((node, 0, f[rank]) in marks))
        target, side = divmod((source - 1) % width, 2)
        matching.append(2 * g_inv[target] + (side ^ ((node, 1, target) in marks)))
    return matching


def read(matching, depth, node=1):
    if depth == 0:
        assert matching == list(range(len(matching)))
        return set()
    half = len(matching) // 2
    t, v = child_frame(depth - 1)
    assert matching[2 * t + 1] == 2 * t
    backward = inverse(matching)
    x = 2 * t
    f = [None] * half
    g = [None] * half
    marks = set()
    for step in range(half):
        a = (v + step) % half
        f[x // 2] = a
        if x % 2:
            marks.add((node, 0, a))
        y = matching[x ^ 1]
        g[y // 2] = a
        if y % 2:
            marks.add((node, 1, a))
        x = backward[y ^ 1]
    assert x == 2 * t and f[t] == g[t] == v
    assert (node, 0, v) not in marks and (node, 1, v) not in marks
    return marks | read(f, depth - 1, 2 * node) | read(g, depth - 1, 2 * node + 1)


def schedule(j, depth):
    written = []
    pinned = set()
    translation = 0

    def visit(level, node, sign):
        nonlocal translation
        if level == depth:
            return
        weight = 1 << level
        first = int(sign == 1)  # inverse target first in the forward word
        second = 1 - first
        visit(level + 1, 2 * node + first, -1)
        _, v = child_frame(depth - level - 1)
        for bank in (first, second):
            for a in range(j // (2 * weight)):
                key = (node, bank, a)
                start = (2 * weight * a + translation) % j
                written.append((key, start, weight))
                if a == v:
                    pinned.add(key)
            if bank == first:
                translation -= sign * weight
        visit(level + 1, 2 * node + second, 1)

    visit(0, 1, 1)
    assert translation == -1
    assert len(pinned) == 2 * ((1 << depth) - 1)
    assert {(start, w) for _, start, w in written} == {
        (s, 1 << i) for s in range(j) for i in range(depth)
    }
    return list(reversed(written)), pinned


def exchange(j, gates, marks):
    order = [(i - 1) % j for i in range(j)]
    for key, start, w in gates:
        if key not in marks:
            continue
        new = []
        for x in order:
            delta = (x - start) % j
            shift = w if delta < w else -w if delta < 2 * w else 0
            new.append((x + shift) % j)
        order = new
    return order


def check(j, depth, exhaustive, rng):
    gates, pinned = schedule(j, depth)
    free = [key for key, _, _ in gates if key not in pinned]
    assert len(free) == j * depth - len(pinned)
    if exhaustive:
        choices = (set(x) for k in range(len(free) + 1)
                   for x in combinations(free, k))
    else:
        choices = (set(rng.sample(free, rng.randrange(len(free) + 1))) for _ in range(50))
    counts = Counter()
    seen = set()
    for marks in choices:
        p = equatorial(j, depth, marks)
        assert p == exchange(j, gates, marks)
        assert read(p, depth) == marks
        broken = sum(p[(i + 1) % j] != (v + 1) % j for i, v in enumerate(p))
        assert broken <= 3 * len(marks)
        counts[len(marks)] += 1
        if exhaustive:
            assert tuple(p) not in seen
            seen.add(tuple(p))
    if exhaustive:
        assert counts == {k: comb(len(free), k) for k in range(len(free) + 1)}
    return sum(counts.values())


if __name__ == "__main__":
    rng = Random(4810)
    exact = sum(check(j, d, True, rng) for j in (2, 4, 8)
                for d in range(1, j.bit_length()))
    samples = sum(check(j, d, False, rng) for j in (16, 32, 64)
                  for d in range(1, j.bit_length()))
    print(f"Checked {exact:,} exhaustive and {samples} sampled switch programs.")
