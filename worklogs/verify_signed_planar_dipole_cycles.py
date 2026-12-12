"""Verify signed residual cycles using actual direct and known-band relay steps.

The synthetic cases cover all sign and local traversal choices on triangles and
squares. The 36-dart native input is the PR #10 square-antiprism witness. Its
four possible known dipoles give four nonsingular signed residual triangles.
"""

from itertools import product
from math import prod

if not __debug__:
    raise RuntimeError("Run without -O to enable the regression checks.")


def orbits(*permutations):
    pending = set(range(len(permutations[0])))
    result = []
    while pending:
        queue = [min(pending)]
        component = []
        while queue:
            dart = queue.pop()
            if dart in pending:
                pending.remove(dart)
                component.append(dart)
                queue.extend(p[dart] for p in permutations)
        result.append(component)
    return result


def decode(u, side_of, sides, known, closed, start, marks, rotation):
    side = start
    visited = set()
    while side in marks:
        assert side not in visited
        visited.add(side)
        dart, relay = marks[side]
        assert side_of[dart] == side
        target = u[known[u[dart]]] if relay else u[dart]
        side = side_of[target]
        assert side != start

    def register(left, right, shift):
        a, b = sides[left], sides[right]
        assert left != right and len(a) == len(b)
        for index, x in enumerate(a):
            y = b[(shift - index) % len(b)]
            assert x not in known and y not in known
            known[x], known[y] = y, x

    register(start, side, rotation)
    # Two known bands in a closed six-dart alternating circuit give its third.
    while len(known) < len(u):
        for x in closed:
            if x not in known or u[known[x]] not in known or u[x] in known:
                continue
            first = u[x]
            last = u[known[u[known[x]]]]
            left, right = side_of[first], side_of[last]
            shift = sides[left].index(first) + sides[right].index(last)
            register(left, right, shift)
            break
        else:
            raise AssertionError("A single local rotation failed to recover the table")
    return tuple(known[d] for d in range(len(u)))


def check_cycle(u, t, sides, pairs):
    """Compute signs from U,T, construct the header, and decode with unnamed sides."""
    side_of = {d: side for side, darts in sides.items() for d in darts}
    owner = {side: i for i, pair in enumerate(pairs) for side in pair}
    active = {d for d, side in side_of.items() if side in owner}
    known = {d: t[d] for d in range(len(t)) if d not in active}
    circuits = [c for c in orbits(u, t) if len(c) == 6 and all(t[d] != d for d in c)]
    closed = {d for c in circuits for d in c}
    by_pair = {}
    for circuit in circuits:
        x = circuit[0]
        rows = {}
        for _ in range(3):
            x = t[u[x]]
            if x in active:
                side = side_of[x]
                i = owner[side]
                assert i not in rows
                rows[i] = 1 if side == pairs[i][0] else -1
        assert x == circuit[0]
        if len(rows) == 2:
            by_pair[frozenset(rows)] = (rows, circuit)

    k = len(pairs)
    signs = []
    steps = []
    for i in range(k):
        j = (i + 1) % k
        rows, circuit = by_pair[frozenset((i, j))]
        signs.append((rows[i], rows[j]))
        steps.append(circuit)
    determinant = prod(a for a, _ in signs) + (-1) ** (k - 1) * prod(b for _, b in signs)
    assert determinant % 2 == 0
    for start in pairs[0]:
        marks = {}
        side = start
        for i, circuit in enumerate(steps):
            j = (i + 1) % k
            options = []
            for d in circuit:
                if side_of.get(d) != side:
                    continue
                end = u[d]
                relay = end in known
                if relay:
                    end = u[known[end]]
                if owner.get(side_of.get(end)) == j:
                    options.append((d, relay, side_of[end]))
            (d, relay, target), = options
            a, b = signs[i]
            source_sign = 1 if side == pairs[i][0] else -1
            target_sign = 1 if target == pairs[j][0] else -1
            assert target_sign == -a * b * source_sign
            assert side not in marks
            marks[side] = (d, relay)
            side = target
        assert (side != start) == (determinant != 0)
        if determinant:
            rotation = sides[side].index(t[sides[start][0]])
            restored = decode(u, side_of, sides, known.copy(), closed, start, marks, rotation)
            assert restored == tuple(t)
    return determinant != 0


def synthetic(k, charts):
    u, t = list(range(6*k)), list(range(6*k))
    sides = {s: [] for s in range(2*k)}
    pairs = [(2*i + 1, 2*(k-1-i)) for i in range(k)]  # Interleave the physical side IDs.
    for i, (flip_i, flip_j, reverse) in enumerate(charts):
        j = (i+1) % k
        order = ((j, flip_j), (i, flip_i), (None, 0)) if reverse else ((i, flip_i), (j, flip_j), (None, 0))
        for pos, (v, flip) in enumerate(order):
            plus = 6*i + 2*pos
            minus = plus + 1
            t[plus], t[minus] = minus, plus
            next_minus = 6*i + 2*((pos+1) % 3) + 1
            u[plus], u[next_minus] = next_minus, plus
            if v is not None:
                sides[pairs[v][flip]].append(plus)
                sides[pairs[v][1-flip]].append(minus)
    return check_cycle(u, t, sides, pairs)


def check_native():
    # Proposition 1(2) of sub-half-dipole-cascade-and-sub-seven-eighths-planar-ribbon-bounds.md
    u = (14,5,32,20,26,1,33,9,15,7,27,21,34,17,0,8,18,13,16,23,3,11,24,19,22,29,4,10,30,25,28,35,2,6,12,31)
    t = (30,15,3,2,18,27,16,32,10,20,8,28,29,35,14,1,6,24,4,34,9,21,31,25,17,23,26,5,11,12,0,22,7,33,19,13)
    a = tuple(d - d % 3 + (d + 1) % 3 for d in range(36))
    face = tuple(a[a[u[d]]] for d in range(36))
    faces = orbits(face)
    assert len(orbits(a, u)) == 1 and len(orbits(a)) - len(u)//2 + len(faces) == 2
    assert [len(c) for c in orbits(u, t)] == [6]*6
    assert len(orbits(tuple(face[t[d]] for d in range(36)))) == 16
    side_of = {d: s for s, darts in enumerate(faces) for d in darts}
    sides = {s: [d for d in darts if side_of[t[d]] != s] for s, darts in enumerate(faces)}
    pairs = sorted({tuple(sorted((s, side_of[t[d]]))) for s, darts in sides.items() for d in darts})
    assert len(pairs) == 4 and len({v for pair in pairs for v in pair}) == 8
    for pivot in pairs:
        assert check_cycle(u, t, sides, [p for p in pairs if p != pivot])


if __name__ == "__main__":
    cases = (0, 1)
    for length in (3, 4):
        options = product(cases, repeat=3)
        flags = [synthetic(length, chart) for chart in product(options, repeat=length)]
        assert sum(flags) == len(flags)//2
        print(f"Length {length}: {len(flags)} signed circuits, {sum(flags)} nonsingular; both starting sides checked.")
    check_native()
    print("All four native antiprism triangles recovered the 36-dart table with one rotation.")
