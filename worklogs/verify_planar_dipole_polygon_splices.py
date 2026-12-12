"""Check raw-polygon traces from a signed full-rank core on actual U,T darts.

Two triangles sharing x give a balanced polygon in which b occurs twice and
cancels. Three triangles sharing u,v,w give an unbalanced polygon. The other
six columns complete a reduced eleven-variable rational core.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from random import Random

from verify_signed_planar_dipole_cycles import orbits
from verify_sub_half_dipole_and_ribbon_bounds import int_det, satisfies_local_R1_R2_R3

if not __debug__:
    raise RuntimeError("Run without -O to enable the regression checks.")


WORDS = ("abx", "bcx", "uva", "vwb", "wuc", "bde", "Dcf", "ceg", "efa", "fgb", "gad")
ROWS = "abcdefguvwx"


def table(seed):
    # Each signed letter is one T band, with two opposite sides. U joins a
    # band's end to the next band's start and closes an alternating hexagon.
    # The nine extra path triples have known T and the usual two fixed endpoints.
    n = len(WORDS) - 1
    labels = list(range(12 * n))
    rng = Random(seed)
    rng.shuffle(labels)
    side_names = list(range(2 * len(ROWS)))
    rng.shuffle(side_names)
    pairs = {letter: tuple(side_names[2*i:2*i+2]) for i, letter in enumerate(ROWS)}
    u, t = list(range(len(labels))), list(range(len(labels)))
    sides = defaultdict(list)
    for col, word in enumerate(WORDS):
        darts = labels[6*col:6*col+6]
        for pos, letter in enumerate(word):
            a, b = darts[2*pos:2*pos+2]
            c = darts[(2*pos+2) % 6]
            t[a], t[b] = b, a
            u[b], u[c] = c, b
            plus, minus = pairs[letter.lower()]
            positive, negative = (b, a) if letter.isupper() else (a, b)
            sides[plus].append(positive)
            sides[minus].insert(0, negative)
    for start in range(6*len(WORDS), len(labels), 6):
        a, b, c, d, e, f = labels[start:start+6]
        for x, y in ((a, b), (c, d), (e, f)):
            u[x], u[y] = y, x
        for x, y in ((b, c), (d, e)):
            t[x], t[y] = y, x
    assert all(u[u[d]] == d and u[d] != d and t[t[d]] == d for d in labels)
    return u, t, dict(sides), pairs


def read_core(u, t, side_of, pairs):
    owner = {s: letter for letter, pair in pairs.items() for s in pair}
    columns, occurrences = [], defaultdict(list)
    all_circuits = orbits(u, t)
    assert all(len(circuit) == 6 for circuit in all_circuits)
    for circuit in all_circuits:
        if any(t[d] == d for d in circuit):
            assert sum(t[d] == d for d in circuit) == 2
            continue
        x = min(circuit)
        column = {}
        for _ in range(3):
            start, end = x, t[x]
            row = owner[side_of[start]]
            assert row == owner[side_of[end]] and row not in column
            column[row] = 1 if side_of[start] == pairs[row][0] else -1
            occurrences[row].append((len(columns), start, end))
            x = u[end]
        assert x == min(circuit)
        columns.append(column)
    assert len(columns) == 11 and len(all_circuits) == 20
    edges = [tuple(ROWS.index(c) for c in col) for col in columns]
    assert satisfies_local_R1_R2_R3(len(ROWS), edges)
    assert abs(int_det([[col.get(c, 0) for col in columns] for c in ROWS])) == 8
    return columns, occurrences


def make_splices(columns, occurrences, side_of):
    """Build the dual incidence forest and pair its two darts on each named side."""
    roots = list(range(len(columns)))
    sign_edges, splices, chords = defaultdict(list), {}, []

    def root(v):
        while roots[v] != v:
            v = roots[v]
        return v

    for row, bands in sorted(occurrences.items()):
        if len(bands) != 2:
            continue
        (i, a, b), (j, c, d) = bands
        if root(i) == root(j):
            chords.append(row)
            continue
        roots[root(i)] = root(j)
        relation = -columns[i][row] * columns[j][row]
        sign_edges[i].append((j, relation))
        sign_edges[j].append((i, relation))
        for x in (a, b):
            y, = [y for y in (c, d) if side_of[y] == side_of[x]]
            splices[x], splices[y] = y, x
    components = defaultdict(list)
    signs = {}
    for i in range(len(columns)):
        components[root(i)].append(i)
        if i in signs:
            continue
        signs[i] = 1
        queue = [i]
        for j in queue:
            for k, relation in sign_edges[j]:
                if k not in signs:
                    signs[k] = signs[j] * relation
                    queue.append(k)
    assert chords == ['w'] and len(splices) == 12
    return list(components.values()), signs, splices, chords[0]


def raw_polygon(component, signs, columns, occurrences, u, t, side_of, pairs, splices):
    owner = {s: row for row, pair in pairs.items() for s in pair}
    darts = {d for bands in occurrences.values() for i, a, b in bands if i in component for d in (a, b)}
    start = min(darts)
    x = start
    boundary, signed = [], Counter()
    visited = set()
    while x not in visited:
        y = splices[x] if x in splices else t[x]
        assert y not in visited and {x, y} <= darts
        visited.update((x, y))
        if x not in splices:
            row = owner[side_of[x]]
            signed[row] += 1 if side_of[x] == pairs[row][0] else -1
            boundary.append((row, x, y))
        x = u[y]
    assert x == start and visited == darts
    expected = {c: sum(signs[i] * columns[i].get(c, 0) for i in component) for c in ROWS}
    assert any(all(signed[c] == orientation * expected[c] for c in ROWS) for orientation in (-1, 1))
    return boundary, signed


def decode_gap(start, u, known, splices, side_of, terminal=None):
    """Use just the true U, installed T and pairs of marked darts on the same side."""
    x = u[start]
    visited = set()
    while x != terminal:
        if x not in splices and x not in known:
            return x if terminal is None else None
        assert x not in visited
        visited.add(x)
        if x in splices:
            y = splices[x]
            assert y not in known and side_of[x] == side_of[y]
        else:
            y = known[x]
        x = u[y]
    return x


def register(x, y, sides, side_of, shift, known):
    left, right = sides[side_of[x]], sides[side_of[y]]
    assert side_of[x] != side_of[y] and len(left) == len(right)
    for i, a in enumerate(left):
        b = right[(shift - i) % len(right)]
        assert a not in known and b not in known
        known[a], known[b] = b, a


def trace_pivot(pivot, boundary, known, u, t, sides, side_of, splices, postponed=()):
    # The encoder chooses a gap between two occurrences whose exposed sides differ.
    # Its header marks the start, the terminal, and the starting dart's true mate.
    starts = [d for row, a, b in boundary if row == pivot for d in (a, b)]
    found = []
    for start in starts:
        end = decode_gap(start, u, known, splices, side_of)
        assert end in starts
        if side_of[start] != side_of[end]:
            found.append((start, end, t[start]))
    assert found

    def replay(header, installed):
        start, terminal, mate = header
        end = decode_gap(start, u, installed, splices, side_of, terminal)
        if end is None:
            return False
        assert side_of[mate] == side_of[end] != side_of[start]
        shift = sides[side_of[start]].index(start) + sides[side_of[end]].index(mate)
        register(start, end, sides, side_of, shift, installed)
        return True

    for header in found:
        restored = known.copy()
        if postponed:
            partial = {x: y for x, y in known.items() if x not in postponed}
            assert not replay(header, partial)
        assert replay(header, restored) and all(t[x] == y for x, y in restored.items())
    assert replay(found[0], known)
    return len(found)


def check_trace(seed):
    u, t, sides, pairs = table(seed)
    side_of = {d: s for s, darts in sides.items() for d in darts}
    columns, occurrences = read_core(u, t, side_of, pairs)
    comps, signs, splices, chord = make_splices(columns, occurrences, side_of)
    # The decoder's splice header consists only of local two-dart selections.
    # Rebuild the involution from these masks without access to paired sides.
    marks = {s: [i for i, d in enumerate(darts) if d in splices] for s, darts in sides.items()}
    rebuilt = {}
    for s, slots in marks.items():
        if slots:
            i, j = slots
            a, b = sides[s][i], sides[s][j]
            rebuilt[a], rebuilt[b] = b, a
    assert rebuilt == splices

    balanced = unbalanced = None
    for comp in comps:
        boundary, signed = raw_polygon(comp, signs, columns, occurrences, u, t, side_of, pairs, splices)
        if len(comp) == 2:
            assert sum(c == 'b' for c, _, _ in boundary) == 2 and signed['b'] == 0
            assert abs(signed['a']) == abs(signed['c']) == 1
            balanced = boundary
        elif len(comp) == 3:
            assert sum(c == chord for c, _, _ in boundary) == abs(signed[chord]) == 2
            unbalanced = boundary
    assert balanced and unbalanced

    for pivot in ('a', 'c'):
        seeds = {s for row, pair in pairs.items() if len(occurrences[row]) >= 3 and row != pivot for s in pair}
        known = {x: y for x, y in enumerate(t) if x not in side_of or side_of[x] in seeds}
        cancelled = {d for s in pairs['b'] for d in sides[s]}
        assert trace_pivot(pivot, balanced, known, u, t, sides, side_of, rebuilt, cancelled) == 2
        assert trace_pivot(chord, unbalanced, known, u, t, sides, side_of, rebuilt) == 4
        # Use just the closed-dart mask and installed pairs for the forest inverse.
        closed = set(side_of)
        while len(known) < len(t):
            for a in sorted(closed - known.keys()):
                b = u[a]
                if b not in known:
                    continue
                c = u[known[b]]
                if c not in known:
                    continue
                y = u[known[c]]
                shift = sides[side_of[a]].index(a) + sides[side_of[y]].index(y)
                register(a, y, sides, side_of, shift, known)
                break
            else:
                raise AssertionError("No forest leaf after splice registration")
        assert [known[x] for x in range(len(t))] == t


def coefficients():
    weight = Fraction(32, 277)
    assert weight * Fraction(7, 12) == (1 - weight) * Fraction(8, 105)
    coefficient = weight / 12 + (1 - weight) * Fraction(8, 15)
    assert coefficient == Fraction(400, 831)
    high = Fraction(189, 277)
    assert (1 + 7*high)/12 == Fraction(8, 15) - 8*high/105 == coefficient
    for colours, numerator, additive in ((4, 2893, 2462), (5, 3724, 3293)):
        assert 1 - (1 - coefficient)/colours == Fraction(numerator, 831*colours)
        assert additive == 831*colours - 2*(831 - 400)
        for n in range(1, 501):
            smallest = (n + 2 + colours - 1)//colours
            for independent in {smallest, min(smallest+1, n+1), n+1}:
                seeds = n + 1 - independent + (400*independent)//831
                assert seeds <= (numerator*n + additive)//(831*colours)


def check_sharpened_coefficient():
    order_weight = Fraction(375, 419)
    bound = Fraction(4216, 8799)
    degree_two = order_weight * Fraction(8, 15)
    degree_three = order_weight * Fraction(16, 35) + (1 - order_weight) * Fraction(2, 3)
    assert degree_two < bound == degree_three
    for degree in range(4, 1001):
        row_cost = order_weight * Fraction(31, 70) + (1 - order_weight) * Fraction(degree - 1, degree)
        slack = (degree - 2) * bound - (degree - 3) * degree_two - row_cost
        assert slack == Fraction((degree - 8) * (32 * degree - 231), 17598 * degree)
        assert slack >= 0
    assert (3 + bound) / 4 == Fraction(30613, 35196)
    assert (4 + bound) / 5 == Fraction(39412, 43995)


if __name__ == '__main__':
    coefficients()
    check_sharpened_coefficient()
    for test_seed in range(48):
        check_trace(test_seed)
    print('48 dart and side relabellings, 96 complete table inverses, determinant 8; both polygon pivots and floors passed.')
