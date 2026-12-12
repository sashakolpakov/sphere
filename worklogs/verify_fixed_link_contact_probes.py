"""Check the native contact probes and the variable-length directory on finite inputs."""

from collections import defaultdict
from fractions import Fraction
from itertools import permutations, product
from random import Random


def identity(degree):
    return tuple(range(degree))


def from_cycles(degree, cycles):
    values = list(range(degree))
    occupied = set()
    for cycle in cycles:
        assert cycle and occupied.isdisjoint(cycle) and len(set(cycle)) == len(cycle)
        occupied.update(cycle)
        for i, sheet in enumerate(cycle):
            values[sheet] = cycle[(i + 1) % len(cycle)]
    return tuple(values)


def compose(first, second):
    return tuple(first[sheet] for sheet in second)


def cycle_at(action, sheet):
    cycle = [sheet]
    current = action[sheet]
    while current != sheet:
        cycle.append(current)
        current = action[current]
    return cycle


def cycle_count(action):
    seen = set()
    count = 0
    for sheet in range(len(action)):
        if sheet not in seen:
            seen.update(cycle_at(action, sheet))
            count += 1
    return count


def check_probes(width, rows):
    row_count = len(rows)
    active = len(rows[0])
    block_size = width + active
    degree = row_count * block_size
    x_rows = [list(range(i * width, (i + 1) * width)) for i in range(row_count)]
    z_start = row_count * width
    z_rows = [list(range(z_start + i * active, z_start + (i + 1) * active)) for i in range(row_count)]
    directory = [row[0] for row in z_rows]
    clock = from_cycles(degree, x_rows)
    time = from_cycles(degree, [directory])
    helpers = []
    for target in range(width):
        swaps = [
            (x_rows[i][source], z_rows[i][source])
            for i, row in enumerate(rows)
            for source, partner in enumerate(row)
            if partner == target
        ]
        helpers.append(from_cycles(degree, swaps))

    union = identity(degree)
    bins = identity(degree)
    for helper in helpers:
        union = compose(union, helper)
        bins = compose(bins, compose(helper, clock))
    positions = compose(time, compose(clock, union))
    ordered = cycle_at(positions, directory[0])
    assert len(ordered) == degree
    assert sum(degree - cycle_count(a) for a in [clock, time, *helpers]) == degree - 1
    for i, expected in enumerate(rows):
        block = ordered[block_size * i : block_size * (i + 1)]
        old = [block[-1]]
        private = [block[0]]
        offset = 1
        for source in range(1, width):
            old.append(block[offset])
            offset += 1
            if source < active:
                private.append(block[offset])
                offset += 1
        assert offset == block_size - 1
        assert private == z_rows[i] and old == x_rows[i]
        edges = {z: bins[z] for z in private}
        for source, sheet in enumerate(private):
            end = sheet
            visited = set()
            while end in edges:
                assert end not in visited
                visited.add(end)
                end = edges[end]
            address = old.index(end)
            assert (address - source) % width == expected[source]


def cut_parts(bits):
    cuts = [i + 1 for i, bit in enumerate(bits) if bit]
    boundaries = [0, *cuts, len(bits) + 1]
    return [right - left for left, right in zip(boundaries, boundaries[1:])]


def check_directory(words):
    size = 4 + sum(3 + len(word) for word in words)
    next_sheet = 0

    def take(count):
        nonlocal next_sheet
        result = list(range(next_sheet, next_sheet + count))
        next_sheet += count
        return result

    clock_rows = [take(3)]
    directory = take(1)
    arms = [[(clock_rows[0][0], directory[0])], []]
    for word in words:
        bits = [int(c) for c in word]
        parts = cut_parts([*bits, 1 - sum(bits) % 2])
        row = take(len(parts))
        clock_rows.append(row)
        for t, part in enumerate(parts):
            private = take(part if t == 0 else part - 1)
            if t == 0:
                directory.append(private[0])
            if private:
                arms[t % 2].append([row[t], *private])
    assert next_sheet == size
    clock = from_cycles(size, clock_rows)
    turn = from_cycles(size, [directory])
    satellites = [from_cycles(size, group) for group in arms]

    directory_set = {i for i in range(size) if turn[i] != i}
    inverse_zero = [0] * size
    for i, image in enumerate(satellites[0]):
        inverse_zero[image] = i
    roots = [d for d in directory_set if len(cycle_at(clock, inverse_zero[d])) % 2]
    assert len(roots) == 1
    recovered = []
    for d in cycle_at(turn, roots[0])[1:]:
        row = cycle_at(clock, inverse_zero[d])
        parts = [len(cycle_at(satellites[t % 2], x)) - int(t == 0) for t, x in enumerate(row)]
        cuts = set()
        total = 0
        for part in parts[:-1]:
            total += part
            cuts.add(total)
        raw = [str(int(i in cuts)) for i in range(1, sum(parts))]
        assert sum(map(int, raw)) % 2 == 1
        recovered.append("".join(raw[:-1]))
    assert recovered == list(words)


def check_uncoloured_inverse():
    # Barycentric subdivision of the boundary of the 4-simplex.
    faces = {}
    flags = []
    for order in permutations(range(5)):
        flag = []
        for rank in range(4):
            face = frozenset(order[: rank + 1])
            flag.append(faces.setdefault(face, len(faces)))
        flags.append(tuple(flag))

    mesh = set()
    expected = {}
    next_vertex = len(faces)
    for i, flag in enumerate(flags):
        tet = frozenset(flag)
        record = i % 5
        expected[tet] = (flag, record)
        chain_order = list(flag)
        for step in range(4 + record):
            centre = next_vertex
            next_vertex += 1
            child = frozenset((tet - {chain_order[0]}) | {centre})
            mesh.update(frozenset((tet - {v}) | {centre}) for v in tet if v != chain_order[0])
            chain_order = [*chain_order[1:], centre]
            tet = child
        mesh.add(tet)

    # Give the inverse only the uncoloured tetrahedron sets, with scrambled names.
    shuffle = list(range(next_vertex))
    Random(2026).shuffle(shuffle)
    mesh = {frozenset(shuffle[v] for v in tet) for tet in mesh}
    children = {}
    while True:
        stars = defaultdict(list)
        for tet in mesh:
            for v in tet:
                stars[v].append(tet)
        moves = []
        for v, star in stars.items():
            parent = frozenset().union(*star) - {v}
            if len(parent) == 4:
                assert len(star) == 4 and parent not in mesh
                moves.append((parent, star))
        if not moves:
            break
        for parent, star in moves:
            mesh.difference_update(star)
            mesh.add(parent)
            children[parent] = star
    assert len(mesh) == len(flags)
    for tet, (flag, record) in expected.items():
        current = frozenset(shuffle[v] for v in tet)
        assert current in mesh
        length = 0
        omitted = []
        while current in children:
            length += 1
            continuing = [c for c in children[current] if c in children]
            if not continuing:
                break
            assert len(continuing) == 1
            child = continuing[0]
            omitted.append(next(iter(current - child)))
            current = child
        assert length == 4 + record
        assert omitted[:3] == [shuffle[v] for v in flag[:3]]


def check_rates():
    left, right = Fraction(2), Fraction(3)
    for _ in range(45):
        mid = (left + right) / 2
        # (lambda - sqrt(lambda)) * (lambda - 1) = 1
        test = (mid * (mid - 1) - 1) ** 2 - mid * (mid - 1) ** 2
        if test < 0:
            left = mid
        else:
            right = mid
    assert Fraction(2288794992, 10**9) < left < right < Fraction(2288794993, 10**9)


if __name__ == "__main__":
    count = 0
    for width, row_count in [(2, 2), (2, 3), (3, 2), (4, 2), (5, 1), (6, 1)]:
        for rows in product(permutations(range(width)), repeat=row_count):
            check_probes(width, rows)
            count += 1
    sparse = 0
    for width, active, row_count in [(3, 1, 3), (4, 2, 2), (5, 3, 2), (5, 5, 1)]:
        for rows in product(product(range(width), repeat=active), repeat=row_count):
            check_probes(width, rows)
            sparse += 1
    words = ["".join(p) for length in range(5) for p in product("01", repeat=length)]
    for pair in product(words, repeat=2):
        check_directory(pair)
    check_directory(("", "100000", "", "0111010011", "0", "1"))
    check_rates()
    check_uncoloured_inverse()
    print(f"Decoded {count} permutation arrays, {sparse} address arrays,")
    print(f"and {len(words)**2 + 1} variable-length directories.")
    print("Bridge deficits, two-satellite rate bracket and uncoloured stellar inverse passed.")
