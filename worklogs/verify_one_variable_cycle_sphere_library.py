"""Decode donor order after an arbitrary simultaneous sheet relabelling."""
from itertools import permutations
from random import Random

from regina import engine as regina

from verify_clock_cycle_substitution import cycles, inverse
from verify_cut_ranks_of_sphere_restrictions import orbit_labels
from verify_flag_origami_realization import flag_matchings
from verify_simultaneous_cube_insertions import material
from verify_three_partition_sphere_fibres import joined_library


def rooted_code(rows, start):
    names = {start: 0}
    queue = [start]
    code = []
    for point in queue:
        step = []
        for row in rows:
            dest = row[point]
            if dest not in names:
                names[dest] = len(queue)
                queue.append(dest)
            step.append(names[dest])
        code.append(tuple(step))
    return tuple(code)


def decode(rows):
    a, b, c = rows
    anchor, = [orbit for orbit in cycles(a) if len(orbit) == 2]
    start, = [i for i in anchor if b[i] != i]
    pairs = []
    i = b[start]
    while i != start:
        if a[i] == i:
            i = b[i]
        else:
            pairs.append((i, b[i]))
            i = b[b[i]]
    restored = list(b)
    for i, j in pairs:
        restored[i], restored[j] = j, i
    return tuple(rooted_code((a, restored, c), i) for i, _ in pairs)


def shuffled(rows, rng):
    n = len(rows[0])
    rename = rng.sample(range(n), n)
    old_names = inverse(rename)
    return tuple(tuple(rename[row[old]] for old in old_names) for row in rows)


if __name__ == "__main__":
    one = regina.Triangulation3.fromIsoSig("bkaagj")
    two = regina.Triangulation3.fromIsoSig("bkaagb")
    donors = [regina.Triangulation3(t) for t in (one, two, one, two)]
    for t in donors[2:]:
        assert t.pachner(t.tetrahedron(0))
    assert len({t.isoSig() for t in donors}) == 4
    library = [flag_matchings(t) for t in donors]
    rng = Random(203)
    for count in (2, 4):
        base = joined_library(library[:count])
        # Keep the literal sheet names and all rows fixed outside one B-part.
        long_cycle, = [orbit for orbit in cycles(base[1]) if len(orbit) > 2]
        indices = {}
        boundary = 0
        for i, core in enumerate(library[:count]):
            indices[i] = (boundary, boundary + core[1][0])
            boundary += len(core[0])
        marker = boundary
        padding = [x for x in long_cycle if base[0][x] == x]
        seen = set()
        for order in permutations(range(count)):
            word = [marker, *padding, *(x for i in order for x in indices[i])]
            row = list(base[1])
            for i, x in enumerate(word):
                row[x] = word[(i + 1) % len(word)]
            rows = (base[0], row, base[2])
            assert set(word) == set(long_cycle)
            assert len(set(orbit_labels(rows))) == 1
            if count == 2:
                assert material(rows).isSphere()
            recovered = decode(shuffled(rows, rng))
            assert recovered == tuple(rooted_code(library[i], 0) for i in order)
            seen.add(recovered)
        print("donors, sheets, decoded orders:", count, len(base[0]), len(seen))
