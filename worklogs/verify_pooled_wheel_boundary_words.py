"""Read the complete signed two-vertex surface on a pooled wheel's fourth link."""

from itertools import permutations

from verify_pooled_square_wheel import rotations


def inverse(permutation):
    result = [0] * len(permutation)
    for i, image in enumerate(permutation):
        result[image] = i
    return result


def check(permutation, width):
    groups = len(permutation)
    size = groups * width
    maps = rotations(permutation, width)
    inv = [inverse(p) for p in maps]
    origin = inverse(permutation)
    sites = 12 * size
    # An edge is (r,s), the r-side of positive triangle s.  The cyclic link
    # of an actual vertex alternates the other two side matchings.
    heads = [[None] * sites for _ in range(3)]
    turns = {}
    for vertex_colour in range(3):
        first, last = (vertex_colour + 1) % 3, (vertex_colour + 2) % 3
        for start in range(sites):
            if heads[vertex_colour][start] is not None:
                continue
            vertex = (vertex_colour, start)
            current = start
            cycle = []
            while heads[vertex_colour][current] is None:
                heads[vertex_colour][current] = vertex
                following = inv[last][maps[first][current]]
                cycle.extend(((first, current), (last, following)))
                current = following
            assert current == start
            turns[vertex] = cycle

    def weights(site):
        square, corner = divmod(site, 4)
        if square < 2 * size:
            i, offset = divmod(square, 2)
            letter = 1 + origin[((i + offset) % size) // width]
            return (0, -letter, letter) if corner in (1, 2) else (0, 0, 0)
        letter = 1 + (square - 2 * size) // width
        return (-letter, 0, letter) if corner in (2, 3) else (0, 0, 0)

    values = [weights(site) for site in range(sites)]
    for side in range(3):
        assert all(
            values[s][side] == values[maps[side][s]][side] for s in range(sites)
        )
    for sign in (0, 1):
        for site in range(sites):
            word = [
                values[inv[r][site] if sign else site][r] for r in range(3)
            ]
            nonzero = [x for x in word if x]
            assert not nonzero or nonzero == [nonzero[0], -nonzero[0]]

    def p(i, slot):
        return 8 * i + slot

    def q(i, slot):
        return 8 * size + 4 * i + slot

    paths = {}
    for b in range(groups):
        start, end = width * b, width * (b + 1) - 1
        road = []
        for i in range(start, end):
            road.extend((p(i, 3), q(i, 0)))
        paths["X", b] = road + [p(end, 3)]
        paths["Y", b] = [q(end, 0)]
        paths["Z", b] = [q(start, 3)]
    g_hub = heads[0][paths["X", 0][0]]
    h_hub = heads[1][paths["X", 0][-1]]
    terminals = {g_hub: {}, h_hub: {}}
    inner = set()
    for name, road in paths.items():
        letter, index = name
        walk = [heads[0][road[0]]]
        for j, site in enumerate(road):
            assert walk[-1] == heads[j % 2][site]
            walk.append(heads[1 - j % 2][site])
            assert values[site][2] == (index + 1 if letter == "Z" else 0)
        assert walk[0] == g_hub and walk[-1] == h_hub
        assert set(walk[1:-1]).isdisjoint(inner | {g_hub, h_hub})
        assert len(set(walk)) == len(walk)
        inner.update(walk[1:-1])
        terminals[g_hub][2, road[0]] = name
        terminals[h_hub][2, road[-1]] = name

    expected = {
        h_hub: [
            name
            for b in range(groups)
            for name in (("X", b), ("Y", b), ("Z", origin[(b + 1) % groups]))
        ],
        g_hub: [
            name for b in reversed(range(groups))
            for name in (("Y", b), ("Z", b), ("X", b))
        ],
    }
    for hub in terminals:
        seen = [terminals[hub][edge] for edge in turns[hub] if edge in terminals[hub]]
        target = expected[hub]
        offset = seen.index(target[0])
        assert seen[offset:] + seen[:offset] == target


if __name__ == "__main__":
    count = 0
    for g in range(1, 7):
        for width in (1, 2, 3):
            if g * width < 3:
                continue
            for p in permutations(range(g)):
                check(p, width)
                count += 1
    print(f"Checked the signed boundary and both hub rotations on {count} tables.")
