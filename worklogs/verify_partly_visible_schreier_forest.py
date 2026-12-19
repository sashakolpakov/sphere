"""Check local reversal, slot runs and offset decoding with hidden path ends."""

from itertools import accumulate
from random import Random


def chords(order, rng):
    if not order:
        return {}
    i = rng.randrange(1, len(order), 2)
    return (
        {order[0]: order[i], order[i]: order[0]}
        | chords(order[1:i], rng)
        | chords(order[i + 1 :], rng)
    )


def tree(n, rng):
    # Child order is the planar order. Leaves are the terminals.
    children = {}

    def grow(m):
        x = len(children)
        children[x] = []
        if m > 1:
            k = rng.randrange(1, m)
            children[x] = [grow(k), grow(m - k)]
        return x

    grow(n)
    return children


def offsets(counts):
    # Choose the least-cost shift. Decoder receives only the local messages.
    weights = [1 + a + b for a, b in counts]
    prefix = list(accumulate(weights, initial=0))
    delta = list(accumulate((a - b for a, b in counts), initial=0))
    height = (sum(weights) - 1).bit_length()

    def encode(shift):
        out = []
        for i, weight in enumerate(weights):
            pos = prefix[i] + shift
            k = max(j for j in range(height + 1) if -pos % (2**j) < weight)
            out.append((k, delta[i] if abs(delta[i]) < (2 ** (k + 1)) else None))
        return out

    messages = min(
        (encode(s) for s in range(2**height)), key=lambda z: sum(k for k, _ in z)
    )
    assert sum(k for k, _ in messages) <= sum(2 + w.bit_length() for w in weights)
    return messages


def decode(segment, messages):
    """Only visible lists and offset samples. Use no knowledge of the endpoints."""
    links = {}
    cross = [[], []]
    for side in range(2):
        stack = []
        for p in segment:
            for name, tag in p[side]:
                if tag == "(":
                    stack.append(name)
                elif tag == ")":
                    if stack:
                        left = stack.pop()
                        links[name] = left
                        links[left] = name
                else:
                    cross[side].append(name)
    shift = 0
    start = None
    for sides, (_, msg) in zip(segment, messages, strict=True):
        if msg is not None:
            if start is None:
                start = msg - shift
            assert start == msg - shift
        shift += sum((1 - 2 * i) * sum(t == "*" for _, t in sides[i]) for i in range(2))
    if start is not None:
        for j, name in enumerate(cross[0]):
            if 0 <= j + start < len(cross[1]):
                mate = cross[1][j + start]
                links[name] = mate
                links[mate] = name
    return links


def verify(n, rng):
    kids = tree(n, rng)
    leaves = {}
    for x in reversed(kids):
        leaves[x] = [v for y in kids[x] for v in leaves[y]] or [x]
    order = leaves[0]
    mate = chords(order, rng)

    def outside(seq):
        a = order.index(seq[0])
        return order[a + len(seq) :] + order[:a]

    def crossing(seq):
        group = set(seq)
        return [p for p in seq if mate[p] not in group]

    starts = [0]
    checks = 0
    while starts:
        top = starts.pop()
        # Direction on the left is down, and on the right the order is reversed.
        banks = [(crossing(outside(leaves[top])), [])]
        x = top
        while kids[x]:
            a, b = kids[x]
            flip = len(leaves[b]) > len(leaves[a])
            x, y = (b, a) if flip else (a, b)
            starts.append(y)
            ports = crossing(leaves[y])
            assert [mate[p] for p in ports] == crossing(outside(leaves[y]))[::-1]
            banks.append((ports, []) if flip else ([], ports[::-1]))
        banks.append(([x], []))
        # Slots named by original leaves for comparison only. No name enters
        # the logic deciding a mate in decode.
        where = {
            v: (i, side)
            for i, row in enumerate(banks)
            for side, seq in enumerate(row)
            for v in seq
        }
        tags = []
        for i, row in enumerate(banks):
            sides = [[], []]
            for side in range(2):
                for p in row[side]:
                    j, t = where[mate[p]]
                    assert (j, t) != (i, side)
                    tag = "*" if t != side else "(" if j > i else ")"
                    sides[side].append((p, tag))
                code = [")*(".index(t) for _, t in sides[side]]
                assert code == sorted(code)
            tags.append(sides)
        counts = [
            tuple(sum(tag == "*" for _, tag in group) for group in row) for row in tags
        ]
        samples = offsets(counts)
        for lo in range(len(tags)):
            for hi in range(lo + 1, len(tags) + 1):
                expected = {
                    u: mate[u]
                    for u, (i, _) in where.items()
                    if lo <= i < hi and lo <= where[mate[u]][0] < hi
                }
                assert decode(tags[lo:hi], samples[lo:hi]) == expected
                checks += 1
    return checks


if __name__ == "__main__":
    rng = Random(804793)
    count = sum(
        verify(n, rng) for n in (2, 4, 6, 8, 12, 18, 28, 42, 64, 96) for _ in range(15)
    )
    print(
        f"All {count} visible path segments agree with the original terminal pairing."
    )
