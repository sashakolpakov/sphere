"""Check the coloured lune recurrence and recover its hidden matching after relabelling."""
from itertools import combinations
from random import Random

from regina import engine as R


def cycles(permutation):
    remaining = set(range(len(permutation)))
    result = []
    while remaining:
        cycle = []
        i = min(remaining)
        while i in remaining:
            cycle.append(i)
            remaining.remove(i)
            i = permutation[i]
        result.append(cycle)
    return result


def faces(left, right):
    inverse = {v: i for i, v in enumerate(right)}
    return cycles([inverse[j] for j in left])


def sphere_table(perms):
    table = R.Triangulation3()
    for _ in perms[0]:
        table.newTetrahedron()
        table.newTetrahedron()
    for colour, perm in enumerate(perms):
        for black, white in enumerate(perm):
            table.tetrahedron(2 * black).join(
                colour, table.tetrahedron(2 * white + 1), R.Perm4()
            )
    return table


def check_pair_maps(perms, births):
    for a, b in combinations(range(4), 2):
        complement = tuple(c for c in range(4) if c not in (a, b))
        unseen = set(range(len(perms[0])))
        components = 0
        while unseen:
            todo = [min(unseen)]
            components += 1
            while todo:
                i = todo.pop()
                if i in unseen:
                    unseen.remove(i)
                    todo.extend((perms[a][i], perms[b][i]))
        assert components == 1 + births[complement]
        face_count = len(faces(perms[a], perms[b]))
        assert face_count == 1 + births[a, b] + births[complement]
        assert len(cycles(perms[a])) + len(cycles(perms[b])) + face_count == (
            len(perms[0]) + 2 * components
        )


def record_insertion(perms, paths, records, a, b, x, y):
    # A path segment is (colour, black bank, forward from black to white).
    z = len(perms[0])
    c, d = (i for i in range(4) if i not in (a, b))
    cut = {(a, x): c, (b, y): d}
    for path in paths:
        updated = []
        for colour, black, forward in path:
            if (colour, black) not in cut:
                updated.append((colour, black, forward))
                continue
            internal = cut.pop((colour, black))
            segments = [(colour, black, True), (internal, z, False), (colour, z, True)]
            if not forward:
                segments = [(i, j, not direction) for i, j, direction in reversed(segments)]
            updated.extend(segments)
            for sign in (0, 1):  # 0 is black, 1 is white
                opening = (sign == 1) == forward
                for incoming, outgoing in ((colour, internal), (internal, colour)):
                    records[sign, z, incoming] = outgoing, opening
        path[:] = updated
    assert not cut
    for perm in perms:
        perm.append(z)
    for colour, old in ((a, x), (b, y)):
        perm = perms[colour]
        perm[old], perm[z] = perm[z], perm[old]


def recover_matching(perms, records, rng):
    n = len(perms[0])
    names = [list(range(n)), list(range(n))]
    for side in names:
        rng.shuffle(side)
    neighbour = {}
    for c, perm in enumerate(perms):
        for i, j in enumerate(perm):
            black, white = (0, names[0][i]), (1, names[1][j])
            neighbour[black, c] = white
            neighbour[white, c] = black
    data = {((s, names[s][i]), c): value for (s, i, c), value in records.items()}
    black_seed, white_seed = (0, names[0][0]), (1, names[1][0])
    pairs = {}
    traversed = set()
    for start in range(4):
        bank, colour = black_seed, start
        stack = []
        while True:
            other = neighbour[bank, colour]
            segment = (bank if bank[0] == 0 else other, colour)
            assert segment not in traversed
            traversed.add(segment)
            bank = other
            if bank == white_seed:
                assert colour == start and not stack
                break
            colour, opening = data[bank, colour]
            if opening:
                stack.append(bank)
            else:
                mate = stack.pop()
                for u, v in ((bank, mate), (mate, bank)):
                    assert pairs.setdefault(u, v) == v
    assert len(traversed) == 4 * n and len(pairs) == 2 * (n - 1)
    assert all(pairs[0, names[0][i]] == (1, names[1][i]) for i in range(1, n))


def check(seed, depth):
    rng = Random(seed)
    perms = [[0] for _ in range(4)]
    paths = [[(c, 0, True)] for c in range(4)]
    records = {}
    births = {pair: 0 for pair in combinations(range(4), 2)}
    same_thread = 0
    for _ in range(depth):
        a, b = rng.choice(list(births))
        cycle = rng.choice(faces(perms[a], perms[b]))
        x, y = rng.choice(cycle), rng.choice(cycle)
        same_thread += any({(a, x), (b, y)} <= {(c, i) for c, i, _ in p} for p in paths)
        native = sphere_table(perms)
        args = []
        for colour, other, i in ((a, b, x), (b, a, y)):
            tet = native.tetrahedron(2 * i)
            args.extend((tet.triangle(colour), tet.triangleMapping(colour).inverse()[other]))
        assert native.move02(*args)
        record_insertion(perms, paths, records, a, b, x, y)
        births[a, b] += 1
        check_pair_maps(perms, births)
        built = sphere_table(perms)
        assert built.isValid() and built.countVertices() == 4
        assert native.isoSig() == built.isoSig()
        recover_matching(perms, records, rng)
    return same_thread


if __name__ == "__main__":
    total = sum(check(seed, 20) for seed in range(24))
    assert total > 0
    print(f"480 native moves and matching reconstructions verified, {total} same-thread insertions")
