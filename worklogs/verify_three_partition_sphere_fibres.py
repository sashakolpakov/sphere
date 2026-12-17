"""Compare whole rotation fibres with Regina and check prime joined examples."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import isqrt

from regina import engine as regina

from verify_cut_ranks_of_sphere_restrictions import cycles, inverse, orbit_labels, restrict
from verify_clock_cycle_substitution import six_word_nullity
from verify_flag_origami_realization import flag_matchings
from verify_simultaneous_cube_insertions import material


def planar_pair(left, right):
    back = inverse(left)
    mixed = [back[y] for y in right]
    count = len(cycles(left)) + len(cycles(right)) + len(cycles(mixed))
    return count - len(left) == 2 * len(set(orbit_labels((left, right))))


def check_fibres(n):
    fibres = defaultdict(set)
    multiplicities = Counter()
    forest_cases = 0
    for rows in product(permutations(range(n)), repeat=3):
        if len(set(orbit_labels(rows))) != 1 or not all(planar_pair(*pair) for pair in combinations(rows, 2)):
            continue
        key = tuple(frozenset(map(frozenset, cycles(row))) for row in rows)
        is_sphere = material(rows).isSphere()
        fibres[key].add((is_sphere, six_word_nullity(rows)))
        a, b, c = rows
        source_rank = n - len(key[0]) - len(key[1]) + len(set(orbit_labels((a, b))))
        target_rank = len(key[2]) + 1 - sum(
            len(set(orbit_labels((row, c)))) for row in (a, b))
        if not source_rank:
            assert is_sphere == (target_rank == 0)
            forest_cases += 1
        if is_sphere:
            back = inverse(a)
            different = [tuple(back[y] for y in row) for row in (b, c)]
            assert source_rank - target_rank == len(set(orbit_labels(different))) - 1
        multiplicities[key] += 1
    assert all(len(results) == 1 for results in fibres.values())
    print("degree, planar triples, partition triples, largest rotation fibre, forest cases:",
          n, sum(multiplicities.values()), len(fibres), max(multiplicities.values()), forest_cases, flush=True)


def prime_at_least(m):
    while any(m % i == 0 for i in range(2, isqrt(m) + 1)):
        m += 1
    return m


def joined_library(library):
    old_size = sum(len(table[0]) for table in library)
    prime = prime_at_least(old_size + 2)
    marker = ((1, 0), (0, 1), (0, 1))
    pieces = list(library) + [marker] + [((0,),) * 3] * (prime - old_size - 2)
    rows = [[], [], []]
    outgoing = []
    for piece in pieces:
        origin = len(rows[0])
        for row, local in zip(rows, piece):
            row.extend(origin + i for i in local)
        outgoing.append(origin + inverse(piece[1])[0])
    targets = [rows[1][i] for i in outgoing]
    for i, target in zip(outgoing, targets[1:] + targets[:1]):
        rows[1][i] = target
    return tuple(tuple(row) for row in rows)


if __name__ == "__main__":
    for degree in range(1, 5):
        check_fibres(degree)
    core = flag_matchings(regina.Triangulation3.fromIsoSig("bkaagj"))
    for j in range(12):
        sub = restrict(core, tuple(i for i in range(12) if i != j))
        assert len(set(orbit_labels(sub))) == 1 and six_word_nullity(sub) == 1
    for copies in (1, 2, 3, 5):
        rows = joined_library([core] * copies)
        a, b, c = rows
        assert len(set(orbit_labels((a, b)))) == 1
        assert sum(a[a[a[i]]] != i for i in range(len(a))) == 2
        assert material(rows).isSphere()
        kept = set(range(len(a))) - {12 * j + 1 for j in range(copies)}
        for j in range(copies + 1):
            partial = restrict(rows, tuple(sorted(kept)))
            assert len(set(orbit_labels(partial))) == 1
            assert six_word_nullity(partial) == copies - j
            if j < copies:
                kept.add(12 * j + 1)
        print("copies, prime degree, simultaneous rank:", copies, len(a), copies, flush=True)
