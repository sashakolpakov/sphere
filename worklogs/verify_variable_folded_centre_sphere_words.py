"""Check one-centre words with independently variable blank lengths and three-way seams."""

from itertools import permutations, product
from random import Random

from regina import engine as R
from verify_aligned_three_cell_sphere_words import SEAMS
from verify_pillow_slit_words import IDENTITY, from_key, key
from verify_three_cell_dunce_sphere_words import FOLD, coords
from verify_two_cell_folded_fan_sphere_words import INTERLEAVINGS, read_donor


DIRECTED_BLANK_FLAGS = tuple(p for p in permutations(IDENTITY) if p.index(2) < p.index(3))


def has_loop(t):
    return any(t.adjacentTetrahedron(f) == t for f in IDENTITY)


def shell_pair(t, incoming_neighbour):
    """The removed centre separates its raw donor from the original cycle."""
    reached, queue = {incoming_neighbour.index()}, [incoming_neighbour]
    for at in queue:
        for f in IDENTITY:
            nb = at.adjacentTetrahedron(f)
            if nb != t and nb is not None and nb.index() not in reached:
                reached.add(nb.index())
                queue.append(nb)
    return [f for f in IDENTITY if t.adjacentTetrahedron(f) is not None
            and t.adjacentTetrahedron(f).index() in reached]


def encode(letters, gaps):
    """A gap word of length l describes l seam maps with l−1 intervening blanks."""
    tri = R.Triangulation3()
    centres, between = [], []
    for raw, gap in zip(letters, gaps, strict=True):
        i = tri.size()
        tri.insertTriangulation(from_key(raw))
        near = tri.tetrahedron(i)
        far, p = near.adjacentTetrahedron(3), near.adjacentGluing(3)
        near.unjoin(3)
        centre = tri.newTetrahedron()
        centre.join(2, near, FOLD)
        centre.join(3, far, p)
        centres.append(centre)
        blanks = list(tri.newTetrahedra(len(gap) - 1)) if len(gap) > 1 else []
        between.append(blanks)
        for blank in blanks:
            blank.join(2, blank, FOLD)
    for i, (centre, blanks, gap) in enumerate(zip(centres, between, gaps)):
        nxt = centres[(i + 1) % len(centres)]
        for u, v, digit in zip([centre, *blanks], [*blanks, nxt], gap, strict=True):
            u.join(0, v, SEAMS[digit])
    return tri, centres[0].index(), between[0][0].index() if between[0] else None


def adjacent_frame(previous, chart, nxt, direction):
    p = previous.adjacentGluing(chart[direction])
    arriving = p[chart[direction]]
    pair = ([f for f in IDENTITY if nxt.adjacentTetrahedron(f) != nxt] if has_loop(nxt) else
            shell_pair(nxt, previous))
    assert len(pair) == 2 and arriving in pair
    remaining = next(f for f in pair if f != arriving)
    axes = (remaining, arriving) if direction == 0 else (arriving, remaining)
    tail = [f for f in IDENTITY if f not in pair]
    for last in (tail, tail[::-1]):
        frame = (*axes, *last)
        code = tuple(frame.index(p[v]) for v in chart)
        if R.Perm4(*code).sign() == -1:
            return frame, (code.index(0) if direction == 0 else None)
    raise AssertionError("no odd seam")


def decode(tri, root, flag):
    t = tri.tetrahedron(root)
    if has_loop(t):
        shape = 'blank'
        shell = [f for f in IDENTITY if t.adjacentTetrahedron(f) != t]
    else:
        shape = 'centre'
        shell = shell_pair(t, t.adjacentTetrahedron(flag[0]))
    axes = tuple(v for v in flag if v in shell)
    if shape == 'blank':
        forward = [v for v in shell if has_loop(t.adjacentTetrahedron(v))]
        if forward:
            assert len(forward) == 1
            axes = (forward[0], next(v for v in shell if v != forward[0]))
    chart = axes + tuple(v for v in flag if v not in shell)
    relative = tuple(chart.index(v) for v in flag)
    if shape == 'blank':
        previous = t.adjacentTetrahedron(chart[1])
        chart, _ = adjacent_frame(t, chart, previous, 1)
        t = previous
    start = t
    letters, gaps = [], []
    while True:
        at, state, digits = t, chart, []
        while True:
            nxt = at.adjacentTetrahedron(state[0])
            next_chart, digit = adjacent_frame(at, state, nxt, 0)
            digits.append(digit)
            if not has_loop(nxt):
                break
            at, state = nxt, next_chart
        gaps.append(tuple(digits))
        letters.append(read_donor(t, chart, tri))
        if nxt == start:
            return letters, gaps, shape, relative
        t, chart = nxt, next_chart


def verify_padded_inventory(raw, cutoff=9):
    """Compare the rational series to canonical rooted tables for one fixed donor."""
    block = len(raw) // 4 + 2
    flags = [set() for _ in range(cutoff + 1)]
    pending = [((), 0)]
    while pending:
        prefix, total = pending.pop()
        for extra in range(cutoff - total - block + 1):
            n = total + block + extra
            for middle in product((2, 3), repeat=extra):
                gaps = (*prefix, (1, *middle, 1))
                pending.append((gaps, n))
                tri, centre, blank = encode([raw] * len(gaps), gaps)
                assert tri.size() == n and tri.countVertices() == 1 and tri.isSphere()
                blanks = DIRECTED_BLANK_FLAGS if len(gaps[0]) > 2 else INTERLEAVINGS
                for root, orders in ((centre, [p for p in INTERLEAVINGS if p[0] == 0]), (blank, blanks)):
                    for order in orders:
                        signature = key(tri, root, order)
                        assert signature not in flags[n]
                        flags[n].add(signature)
    counts = list(map(len, flags))
    for n in range(block, cutoff + 1):
        assert counts[n] == (9 * (n == block) + 12 * (n == block + 1)
                             + 2 * counts[n-1] + counts[n-block])
    return counts


def main():
    rng = Random(916)
    stock = {}
    for tri in (R.Example3.threeSphere(), R.Example3.bingsHouse(), R.Example3.sphere(),
                R.Example3.simplicialSphere(), R.Triangulation3.fromIsoSig("eLPkbcdddacbff")):
        assert tri.isSphere()
        for t in tri.tetrahedra():
            for order in permutations(IDENTITY):
                raw = key(tri, t.index(), order)
                vertices = {t.vertex(v).index() for v in order[:3]}
                stock[raw] = tri.countVertices(), len(vertices) == 3
    full, easy = list(stock), [raw for raw, (_, allowed) in stock.items() if allowed]
    counts = dict(padded=0, unpadded=0, mixed=0, one_vertex=0, padded_one_vertex=0)
    fixtures = []
    for k in (1, 2, 3):
        for gaps in product(((1, 1), (1, 1, 1), (1, 2, 1), (1, 3, 1), (1, 2, 1, 1)), repeat=k):
            fixtures.append(('padded', rng.choices(full, k=k), gaps))
    one_vertex = [raw for raw in full if stock[raw][0] == 1]
    gap_words = [(1, *middle, 1) for length in range(3) for middle in product((2, 3), repeat=length)]
    for k in (1, 2):
        for gaps in product(gap_words, repeat=k):
            fixtures.append(('padded_one_vertex', rng.choices(one_vertex, k=k), gaps))
    for k in (2, 3, 4):
        for gaps in product(((1,), (2,), (3,)), repeat=k):
            fixtures.append(('unpadded', rng.choices(easy, k=k), gaps))
        three_vertices = [raw for raw in easy if stock[raw][0] == 3]
        for gaps in product(((2,), (3,)), repeat=k):
            fixtures.append(('one_vertex', rng.choices(three_vertices, k=k), gaps))
    # Only hard/hard gaps require a blank; a hard endpoint forces its adjacent seam to align.
    for _ in range(240):
        k = rng.randrange(3, 7)
        roles = [rng.randrange(3) == 0 for _ in range(k)]
        letters = [rng.choice(full if hard else easy) for hard in roles]
        gaps = []
        for i, hard in enumerate(roles):
            other = roles[(i + 1) % k]
            d = rng.randrange(2 if hard and other else 1, 5)
            gap = rng.choices((1, 2, 3), k=d)
            if hard:
                gap[0] = 1
            if other:
                gap[-1] = 1
            gaps.append(tuple(gap))
        fixtures.append(('mixed', letters, gaps))
    for kind, letters, gaps in fixtures:
        tri, centre, blank = encode(letters, gaps)
        marks = [(centre, 'centre', [p for p in INTERLEAVINGS if p[0] == 0])]
        if blank is not None:
            orders = DIRECTED_BLANK_FLAGS if len(gaps[0]) > 2 else INTERLEAVINGS
            marks.append((blank, 'blank', orders))
        aligned = sum(g.count(1) for g in gaps)
        blanks = sum(len(g) - 1 for g in gaps)
        assert tri.size() == sum(len(raw) // 4 + 1 for raw in letters) + blanks
        assert tri.countVertices() == 1 + aligned + sum(stock[raw][0] - 3 for raw in letters)
        assert tri.isValid() and tri.isClosed() and tri.isSphere()
        if kind in ('one_vertex', 'padded_one_vertex'):
            assert tri.countVertices() == 1
        for root, shape, orders in marks:
            for order in orders:
                t = R.Triangulation3(tri)
                renaming = t.randomiseLabelling(False)
                result = decode(t, renaming.simpImage(root), coords(renaming.facetPerm(root), order))
                assert result == (letters, list(gaps), shape, order), (kind, gaps, order)
                counts[kind] += 1
    print(f"{len(full)} donor flags, {len(easy)} at embedded faces; exact round trips {counts}")
    print("Padded one-vertex word inventory by total tetrahedra:",
          verify_padded_inventory(min(one_vertex, key=len)))


if __name__ == '__main__':
    main()
