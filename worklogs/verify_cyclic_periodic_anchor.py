"""Check the cyclic flag anchor, rank transport, inverse and positive words."""

from collections import defaultdict
from math import gcd

IDENTITY = (0, 1, 0, 2, 0, 1, 0, 3, 0, 1, 0, 2, 0, 1, 0, 3)
ROTATION = (0, 1, 0, 2, 0, 1, 0, 3, 0, 2, 1, 2, 0, 2, 1, 3)
OFFSETS = (0, -2, -3, -3, -1, 0)
ROLES = ((0, 0), (1, 2), (0, 2), (1, 1), (0, 1), (1, 0))
SHIFTS = (1, -2, -3, -1, 2, 3)


def transport(colours):
    slots = (1, 2, 3)
    for current, following in zip(colours, colours[1:] + colours[:1]):
        slots = tuple(current if v == following else v for v in slots)
    return slots


def cube_chart(colours):
    vertex = 0
    vertices = []
    for bit in colours:
        vertex ^= 1 << bit
        vertices.append(vertex)
    assert vertex == 0 and len(set(vertices)) == len(vertices) == 16
    return [[vertices.index(v ^ (1 << bit)) for bit in range(4)] for v in vertices]


def splice(first, second):
    split = len(first)
    rows = [list(values) for values in first]
    rows += [[split + v for v in values] for values in second]
    assert rows[split - 1][0] == 0 and rows[-1][0] == split
    rows[0][0], rows[-1][0] = len(rows) - 1, 0
    rows[split - 1][0], rows[split][0] = split, split - 1
    return rows


def perimeter(length):
    faces = []
    flags = []
    for i in range(length):
        for local in ((0, 1, 3), (0, 3, 2)):
            vertices = tuple((i + d) % length for d in local)
            faces.append(vertices)
            flags += [vertices[j:] + vertices[:j] for j in range(3)]
    black = {f: i for i, f in enumerate(flags)}
    white = {(a, c, b): i for i, (a, b, c) in enumerate(flags)}
    across = defaultdict(list)
    for a, b, c in (*black, *white):
        across[a, b].append(c)
    rows = [[], [], []]
    for a, b, c in flags:
        (other,) = [x for x in across[a, b] if x != c]
        for row, flag in zip(rows, ((b, a, c), (a, c, b), (a, b, other))):
            row.append(white[flag])
    return faces, flags, white, rows


def check_fixed_rows(length, rows):
    def label(x, j):
        side, h = ROLES[j]
        return 6 * ((x + OFFSETS[j]) % length) + 3 * side + h

    for x in range(length):
        for j in range(6):
            i = label(x, j)
            assert rows[0][i] == label(x + SHIFTS[j], (j + 4) % 6)
            assert rows[1][i] == i
            assert rows[2][i] == label(x, (j + 1) % 6)


def placements(colours):
    length = 3 * len(colours)
    slots = (1, 2, 3)
    active = {}
    ranks = {}
    for j, (current, following) in enumerate(zip(colours, colours[1:] + colours[:1])):
        assert current not in slots
        i = 3 * j + slots.index(following)
        active[i] = j
        ranks[i] = {(i + h) % length: slots[(i + h) % 3] for h in range(3)}
        ranks[i][(i + 3) % length] = current
        slots = tuple(current if v == following else v for v in slots)
    assert slots == (1, 2, 3)
    return active, ranks


def encode(rows, active, ranks, faces, flags, white):
    length = len(faces) // 2
    ports = {}
    for f, vertices in enumerate(faces):
        i = f // 2
        if i in active:
            by_rank = {ranks[i][v]: v for v in vertices}
            (missing,) = set(range(4)) - set(by_rank)
            ports[active[i], missing] = by_rank
    moving = []
    for p, flag in enumerate(flags):
        i = p // 6
        if i in active:
            (missing,) = set(range(4)) - {ranks[i][v] for v in flag}
            by_rank = ports[rows[active[i]][missing], missing]
            dest = tuple(by_rank[ranks[i][v]] for v in flag)
        else:
            end = (i + 3) % length
            swap = {i: end, end: i}
            dest = tuple(swap.get(v, v) for v in flag)
        moving.append(white[dest])
    assert sorted(moving) == list(range(len(flags)))
    return moving


def decode(moving, faces, flags):
    length = len(faces) // 2
    selected = []
    for i in range(length):
        active = [moving[p] // 3 != p // 3 for p in range(6 * i, 6 * i + 6)]
        assert len(set(active)) == 1
        if active[0]:
            selected.append(i)
    assert [i // 3 for i in selected] == list(range(length // 3))
    colours = [0]
    slots = (1, 2, 3)
    for i in selected:
        following = slots[i % 3]
        slots = tuple(colours[-1] if v == following else v for v in slots)
        colours.append(following)
    assert colours.pop() == 0
    active, ranks = placements(colours)
    n = len(selected)
    rows = [[None] * 4 for _ in selected]
    for j, i in enumerate(selected):
        rows[j][colours[j]] = (j - 1) % n
        rows[j][colours[(j + 1) % n]] = (j + 1) % n
        for p in range(6 * i, 6 * i + 6):
            target = moving[p]
            dest = active[target // 6]
            (missing,) = set(range(4)) - {ranks[i][v] for v in flags[p]}
            a, b, c = flags[target]
            assert [ranks[i][v] for v in flags[p]] == [
                ranks[target // 6][v] for v in (a, c, b)
            ]
            rows[j][missing] = dest
    return rows, colours


def return_words(rows, moving, keep_longitude):
    result = []
    poles = []
    for colour, row in enumerate(rows):
        inv = {image: i for i, image in enumerate(row)}
        remaining = set(range(len(moving)))
        while remaining:
            i = min(remaining)
            word = []
            while i in remaining:
                remaining.remove(i)
                word.append(i + 1)
                white = moving[i]
                i = inv[white]
                if colour == 2:
                    # Short internal route in the strip from white to black.
                    length = len(moving) // 6
                    raw_delta = i // 6 - white // 6
                    delta = (raw_delta + 2) % length - 2
                    assert -2 <= delta <= 2
                    wrap = (delta - raw_delta) // length
                    if wrap:
                        poles.append(wrap)
                        if keep_longitude:
                            word.append(wrap * (len(moving) + 1))
            assert i == word[0] - 1
            result.append(word)
    assert sorted(poles) == [-1, -1, -1, 1, 1, 1]
    return result


def free_reduce(word):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    while len(out) > 1 and out[-1] == -out[0]:
        out = out[1:-1]
    return out


def tietze_trivial(gens, words):
    """Verify triviality by literal, reversible Tietze eliminations."""
    eliminated = 0
    while words:
        pivot = None
        for row, word in enumerate(words):
            counts = defaultdict(int)
            for x in word:
                counts[abs(x)] += 1
            for pos, x in enumerate(word):
                if counts[abs(x)] == 1:
                    key = (len(word), row, pos, x)
                    if pivot is None or key < pivot:
                        pivot = key
                    break
        if pivot is None:
            break
        _, row, pos, x = pivot
        w = words.pop(row)
        tail = w[pos + 1 :] + w[:pos]
        inv = [-v for v in reversed(tail)]
        substitutions = {x: inv, -x: tail}
        updated = []
        for other in words:
            if x in other or -x in other:
                other = free_reduce(
                    v for y in other for v in substitutions.get(y, (y,))
                )
            if other:
                updated.append(other)
        words = updated
        eliminated += 1
    assert eliminated == gens and not words


def main():
    assert transport(IDENTITY) == (1, 2, 3) and transport(ROTATION) == (2, 3, 1)
    inverse = tuple({1: 2, 2: 1}.get(c, c) for c in ROTATION)
    assert transport(inverse) == (3, 1, 2)
    for length in (7, 9, 21, 24, 48):
        check_fixed_rows(length, perimeter(length)[3])
        for modulus in range(1, length + 1):
            if length % modulus:
                continue
            invariant = {SHIFTS[j] * 2 + SHIFTS[(j + 1) % 6] for j in (1, 2)}
            assert all(value % modulus == 0 for value in invariant) == (
                7 % modulus == 0
            )
            for offset in range(modulus):
                for j, delta in enumerate(SHIFTS):
                    # Both endpoints of a reflected block still sum to the offset.
                    assert (offset + delta + SHIFTS[(j + 3) % 6]) % modulus == offset
        lattice = {
            ((i - 2 * j) % length, (-2 * i - 3 * j) % length)
            for i in range(length)
            for j in range(length)
        }
        assert len(lattice) == length * length // gcd(length, 7)
    cases = [
        ([[1] * 4, [0] * 4], (0, 1), IDENTITY),
        (cube_chart(ROTATION), ROTATION, inverse),
    ]
    for first, colours, repair in cases:
        chart = splice(first, cube_chart(repair))
        colours = colours + repair
        active, ranks = placements(colours)
        faces, flags, white, rows = perimeter(3 * len(chart))
        check_fixed_rows(3 * len(chart), rows)
        moving = encode(chart, active, ranks, faces, flags, white)
        inverse_rotation = {image: j for j, image in enumerate(rows[0])}
        for j in range(len(moving)):
            assert moving[moving[j]] == j
            assert moving[rows[0][moving[j]]] == inverse_rotation[j]
        assert decode(moving, faces, flags) == (chart, list(colours))
        for keep in (False, True):
            tietze_trivial(len(moving) + keep, return_words(rows, moving, keep))
        print(
            f"{len(chart)} chambers, {len(moving)} moving generators; both Tietze reductions and inverse exact"
        )


if __name__ == "__main__":
    main()
