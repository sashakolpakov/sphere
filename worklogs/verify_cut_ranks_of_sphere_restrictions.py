"""Check prefix ranks against independent six-return row reduction."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product

from verify_clock_cycle_substitution import cycles, inverse, six_word_nullity
from verify_refined_return_face_access import Components
from verify_simultaneous_cube_insertions import cube_packet, material


def orbit_labels(rows):
    parts = Components(range(len(rows[0])))
    for row in rows:
        for i, j in enumerate(row):
            parts.join(i, j)
    return [parts.find(i) for i in range(len(rows[0]))]


def closed(rows):
    matchings = (tuple(range(len(rows[0]))), *rows)
    for left, middle, right in combinations(matchings, 3):
        returns = [tuple(inverse(x)[i] for i in y)
                   for x, y in ((left, middle), (left, right), (middle, right))]
        vertices = len(set(orbit_labels(returns)))
        if sum(len(cycles(row)) for row in returns) - len(left) != 2 * vertices:
            return False
    return True


def restrict(rows, kept):
    labels = {old: new for new, old in enumerate(kept)}
    restricted = []
    for row in rows:
        result = []
        for old in kept:
            nxt = row[old]
            while nxt not in labels:
                nxt = row[nxt]
            result.append(labels[nxt])
        restricted.append(tuple(result))
    return tuple(restricted)


@cache
def native_sphere(rows):
    return material(rows).isSphere()


def inspect(rows):
    rows = tuple(tuple(row) for row in rows)
    sphere_host = native_sphere(rows)
    n = len(rows[0])
    back = inverse(rows[0])
    chambers = orbit_labels([tuple(back[y] for y in row) for row in rows[1:]])
    ranks = {}
    counts = Counter()
    for size in range(1, n + 1):
        for kept in combinations(range(n), size):
            partial = restrict(rows, kept)
            if len(set(orbit_labels(partial))) != 1:
                continue
            edges = sum(len(cycles(row)) for row in partial)
            vertices = sum(len(set(orbit_labels(pair))) for pair in combinations(partial, 2))
            complement = Components(set(chambers))
            for i in set(range(n)).difference(kept):
                complement.join(chambers[i], chambers[back[i]])
            kappa = len({complement.find(ch) for ch in chambers})
            predicted = edges - vertices - size + kappa
            key = frozenset(kept)
            ranks[key] = six_word_nullity(partial)
            assert ranks[key] == predicted, (rows, kept, ranks[key], predicted)
            if sphere_host:
                assert native_sphere(partial) == (predicted == 0), (rows, kept)
                counts["sphere tests"] += 1
            counts["restrictions"] += 1
            counts["positive"] += predicted > 0
            for p, new_sheet in enumerate(kept):
                previous = key - {new_sheet}
                if previous not in ranks:
                    continue
                active = [row for row in partial if row[p] != p]
                slots = [i for i in range(size) if i != p]
                splits = 0
                for left, right in combinations(active, 2):
                    roots = orbit_labels(restrict((left, right), slots))
                    splits += roots[slots.index(left[p])] == roots[slots.index(right[p])]
                starts = max(0, len(active) - 1 - splits)
                delta = predicted - ranks[previous]
                assert max(0, delta) == starts and delta >= -1
                counts["extensions"] += 1
                counts["births"] += starts
                counts["deaths"] += delta < 0
    return counts


if __name__ == "__main__":
    for n in range(1, 5):
        stats = Counter()
        for rows in product(permutations(range(n)), repeat=3):
            if len(set(orbit_labels(rows))) != 1 or six_word_nullity(rows):
                continue
            if not closed(rows):
                continue
            stats.update(inspect(rows))
            stats["tables"] += 1
        print(n, dict(stats), flush=True)
    print("cube packet", dict(inspect(cube_packet(range(3)))), flush=True)
