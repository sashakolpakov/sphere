"""Check finite strand connectivity with every incomplete segment of a heavy path."""

from itertools import chain
from random import Random


def checkpoints(weights, rng):
    priorities = [rng.expovariate(w) for w in weights]
    bounds = [None] * len(weights)
    pending = [(0, len(weights))]
    while pending:
        left, right = pending.pop()
        index = min(range(left, right), key=priorities.__getitem__)
        bounds[index] = 8 * sum(weights[left:right])
        if left < index:
            pending.append((left, index))
        if index + 1 < right:
            pending.append((index + 1, right))
    return bounds


def finite_matching(segment, initial):
    # Every side position carries an independent real end or a named light-port position.
    # None represents a strand entering across the unspecified outer heavy section.
    traffic = [None] * initial
    pairs = set()
    for i, (consumed_left, consumed_right, added_left, added_right) in enumerate(segment):
        assert consumed_left + consumed_right <= len(traffic)
        split = len(traffic) - consumed_right
        for j, start in enumerate(chain(traffic[:consumed_left], traffic[split:])):
            if start is not None:
                pairs.add((start, (i, 'in', j)))
        before = [(i, 'out', j) for j in range(added_left)]
        after = [(i, 'out', added_left + j) for j in range(added_right)]
        traffic = before + traffic[consumed_left:split] + after
    return pairs


def check(rng, reservoir, cells):
    middle = [tuple(rng.randrange(3) for _ in range(4)) for _ in range(cells)]
    steps = [(0, 0, reservoir, 0), *middle]
    sizes = [0]
    for a, b, c, d in steps:
        sizes.append(sizes[-1] + c + d - a - b)
    steps.append((sizes[-1], 0, 0, 0))
    weights = [1 + sum(step) for step in steps]
    bounds = checkpoints(weights, rng)
    hints = [min(s, cap + 1) for s, cap in zip(sizes, bounds)]
    overflow_used = overlap_after_clipping = 0
    for left in range(len(steps)):
        for right in range(left + 1, len(steps) + 1):
            piece = steps[left:right]
            threshold = 8 * sum(weights[left:right])
            # Choose a smallest available cap, deliberately exercising the overflow case.
            pivot = min((i for i in range(left, right) if bounds[i] >= threshold),
                        key=bounds.__getitem__)
            incoming = hints[pivot]
            for a, b, c, d in reversed(steps[left:pivot]):
                incoming += a + b - c - d
            expected = finite_matching(piece, sizes[left])
            assert expected == finite_matching(piece, incoming)
            if hints[pivot] > bounds[pivot]:
                overflow_used += 1
                overlap_after_clipping += len(expected)
    return overflow_used, overlap_after_clipping


if __name__ == '__main__':
    rng = Random(786015)
    for reservoir, cells in ((180, 20), (600, 38), (3000, 52)):
        clipped, retained = check(rng, reservoir, cells)
        assert clipped and retained
    print('All incomplete segments return identical finite connections using only the local checkpoints.')
