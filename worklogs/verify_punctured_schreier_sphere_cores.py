"""Compare the directed deletion test against physical four-colour cuts.

With Regina available, python3 worklogs/verify_punctured_schreier_sphere_cores.py
checks all connected named actions through four sheets. --through 6 also
counts the prime spheres through degree six, up to simultaneous conjugacy.
"""

import argparse
from itertools import permutations

from verify_all_colour_sphere_atom_series import atom
from verify_edge_orbit_sphere_registration import inverse, triangulation
from verify_rigid_chamber_replacements import conjugacy_classes


def reaches_all(rows, omit=None):
    size = len(rows[0])
    start = next(i for i in range(size) if i != omit)
    known, queue = {start}, [start]
    for v in queue:
        for row in rows:
            w = row[v]
            if w != omit and w not in known:
                known.add(w)
                queue.append(w)
    return len(known) == size - (omit is not None)


def punctured_strong(rows):
    back = tuple(inverse(p) for p in rows)
    return all(
        reaches_all(rows, v) and reaches_all(back, v) for v in range(len(rows[0]))
    )


def physical_prime(rows):
    size = len(rows[0])
    sites = range(size)
    edges = [(i, size + p[i]) for i in sites for p in rows]
    # Take only the shore avoiding the last white chamber.
    for mask in range(1, 1 << (2 * size - 1)):
        odd_cut = mask.bit_count() % 2 and 1 < mask.bit_count() < 2 * size - 1
        crossings = sum(((mask >> i) ^ (mask >> j)) & 1 for i, j in edges)
        if crossings == 2 or (crossings == 4 and odd_cut):
            return False
    return True


def census(n):
    perms = list(permutations(range(n)))
    ids = {p: i for i, p in enumerate(perms)}
    conjugation = [
        [ids[tuple(g[p[j]] for j in back)] for p in perms]
        for g, back in zip(perms, map(inverse, perms), strict=True)
    ]
    group = range(len(perms))
    total = rooted = classes = 0
    for a, za in conjugacy_classes(group, conjugation, len(perms)):
        for b, zab in conjugacy_classes(za, conjugation, len(perms)):
            for c, zabc in conjugacy_classes(zab, conjugation, len(perms)):
                rows = (perms[0], perms[a], perms[b], perms[c])
                if not reaches_all(rows):
                    continue
                total += 1
                prime = atom(rows) if n == 2 else punctured_strong(rows)
                if n <= 4:
                    assert physical_prime(rows) == prime
                if prime:
                    mesh = triangulation(rows)
                    if mesh.isValid() and mesh.isClosed() and mesh.isSphere():
                        assert n % len(zabc) == 0
                        rooted += n // len(zabc)
                        classes += 1
    print(
        f"{n} sheets: {rooted} rooted prime spheres, {classes} conjugacy classes "
        f"among {total} transitive conjugacy classes",
        flush=True,
    )
    return rooted, classes


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, choices=range(2, 7), default=4)
    args = parser.parse_args()
    for size in range(2, args.through + 1):
        result = census(size)
        assert (
            result
            == {2: (3, 3), 3: (0, 0), 4: (62, 26), 5: (390, 78), 6: (8310, 1532)}[size]
        )
