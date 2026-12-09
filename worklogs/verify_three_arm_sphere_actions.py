"""Construct and decode the three-arm sphere family. Digits have three rows.

Use --all for an exhaustive check at a chosen q,r, or pass --digits as JSON.
Regina independently checks the manifold, colour populations and uncoloured
isomorphism signatures. The inverse decoder uses the coloured graph alone.
"""

import argparse
import json
from collections import Counter, defaultdict
from itertools import product

import regina


def make_table(q, r, digits):
    if len(digits) != 3 or any(len(row) != q for row in digits):
        raise ValueError("supply three digit lists of length q")
    if any(type(d) is not int or not 0 <= d < r for row in digits for d in row):
        raise ValueError("each digit must be an integer between zero and r-1")
    lengths = [(q + 1) * r + 1, q * r + 1, q * r + 2]
    old = 1 + sum(lengths)
    rows = [list(range(old + q)) for _ in range(3)]
    first = 1
    for c, length in enumerate(lengths):
        arm = list(range(first, first + length))
        first += length
        sequence = [0] + arm
        for a, b in zip(sequence, sequence[1:] + sequence[:1]):
            rows[c][a] = b
        if c == 0:
            fourth = rows[0].copy()
        for j, digit in enumerate(digits[c]):
            a = arm[j * r + digit]
            rows[c][old + j], rows[c][a] = rows[c][a], old + j
    return rows + [fourth], lengths


def recover(rows, q, r):
    n = len(rows[0])
    adjacency = [[] for _ in range(2 * n)]
    for row in rows[:3]:
        for x, y in enumerate(row):
            adjacency[x].append(n + y)
            adjacency[n + y].append(x)
    component = {}
    pieces = []
    for root in range(2 * n):
        if root in component:
            continue
        cid = len(pieces)
        component[root] = cid
        pending = [root]
        lengths = [0, 0, 0]
        black_hubs = 0
        while pending:
            x = pending.pop()
            if x < n:
                repeats = [i for i in range(3) if rows[(i + 1) % 3][x] == rows[(i + 2) % 3][x]]
                if repeats:
                    assert len(repeats) == 1
                    lengths[repeats[0]] += 1
                else:
                    black_hubs += 1
            for y in adjacency[x]:
                if y not in component:
                    component[y] = cid
                    pending.append(y)
        assert black_hubs == 1 and min(lengths) > 0
        pieces.append(lengths)
    assert len(pieces) == q + 1
    boundaries = Counter()
    for x, y in enumerate(rows[3]):
        a, b = component[x], component[n + y]
        if a != b:
            boundaries[tuple(sorted((a, b)))] += 1
    assert len(boundaries) == q and set(boundaries.values()) == {2}
    neighbours = defaultdict(set)
    for a, b in boundaries:
        neighbours[a].add(b)
        neighbours[b].add(a)
    start, = [i for i, row in neighbours.items() if len(row) == 1 and pieces[i][0] <= r]
    order = [start]
    while len(order) <= q:
        after = neighbours[order[-1]] - set(order[-2:])
        next_piece, = after
        order.append(next_piece)
    return [[sum(pieces[i][c] for i in order[:j + 1]) - j * r - 1 for j in range(q)]
            for c in range(3)]


def verify(q, r, digits):
    rows, lengths = make_table(q, r, digits)
    n = len(rows[0])
    assert all(sorted(row) == list(range(n)) for row in rows)
    assert recover(rows, q, r) == digits
    tri = regina.Triangulation3()
    tetrahedra = [tri.newTetrahedron() for _ in range(2 * n)]
    for colour, row in enumerate(rows):
        for x, y in enumerate(row):
            tetrahedra[x].join(colour, tetrahedra[n + y], regina.Perm4())
    populations = [len({tet.vertex(c).index() for tet in tetrahedra}) for c in range(4)]
    assert populations == [1, lengths[1] + 1, lengths[2] + 1, q + 1]
    assert tri.size() == 6 * q * r + 2 * r + 10 + 2 * q and tri.isSphere()
    return tri.isoSig()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("q", type=int)
    parser.add_argument("r", type=int)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--digits", help="JSON with one q-digit row per arm, digits from 0 to r-1")
    mode.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if min(args.q, args.r) < 1:
        parser.error("q and r must be positive")
    if args.digits:
        print(verify(args.q, args.r, json.loads(args.digits)))
    else:
        q, r = args.q, args.r
        signatures = set()
        for values in product(range(r), repeat=3 * q):
            digits = [list(values[c * q:(c + 1) * q]) for c in range(3)]
            signature = verify(q, r, digits)
            assert signature not in signatures
            signatures.add(signature)
        print(f"{len(signatures)} distinct uncoloured spheres, {6*q*r + 2*r + 10 + 2*q} tetrahedra each")
