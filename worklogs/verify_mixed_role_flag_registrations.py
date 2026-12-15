"""Enumerate the interleaved destinations of both marked star roles, up to four pieces."""

from collections import Counter
from itertools import permutations

from regina import engine as regina
from verify_extensive_surface_genus import compose, reverse
from verify_nonlocal_port_permutations import registered_chain


def mixed_rows(base, destination):
    rows = [dict(row) for row in base]
    for idx, to in enumerate(destination):
        j, source_type = divmod(idx, 2)
        k, target_type = divmod(to, 2)
        a, b = (1, 2) if source_type == 0 else (3, 4)
        if target_type == 0:
            left, right = 1, 5
        elif source_type == 0:
            left, right = 3, 4
        else:
            left, right = 4, 3
        x, y = 6 * j, 6 * k
        rows[3][x + a], rows[3][x + b] = y + left, y + right
        rows[1][x + a], rows[1][x + b] = y + right, y + left
    return rows


def is_sphere(rows):
    # First use the mod-two abelianization of the four positive-word families.
    # Every word visits each site at most once, so its vector is a bit mask.
    sites = set(rows[0].values())
    basis = {}
    for i, j in ((2, 3), (2, 1), (0, 3), (0, 1)):
        word = compose(rows[j], reverse(rows[i]))
        unseen = sites.copy()
        while unseen:
            x = next(iter(unseen))
            vector = 0
            while x in unseen:
                vector |= 1 << x
                unseen.remove(x)
                x = word[x]
            while vector:
                leading = vector.bit_length() - 1
                if leading not in basis:
                    basis[leading] = vector
                    break
                vector ^= basis[leading]
    if len(basis) != len(sites):
        return False
    tri = regina.Triangulation3()
    cells = tri.newTetrahedra(2 * len(sites))
    black = {x: j for j, x in enumerate(sorted(rows[0]))}
    white = {x: j + len(sites) for j, x in enumerate(sorted(sites))}
    identity = regina.Perm4()
    for i, row in enumerate(rows):
        for x, y in row.items():
            cells[black[x]].join(i, cells[white[y]], identity)
    return tri.isSphere()


def small_census(length):
    base = registered_chain(tuple(range(length)))
    counts = Counter()
    for dest in permutations(range(2 * length)):
        if is_sphere(mixed_rows(base, dest)):
            moved = sum(k % 2 for k in dest[::2])
            counts[moved] += 1
    return [counts[k] for k in range(length + 1)]


if __name__ == '__main__':
    for n, expected in enumerate(([1, 1], [2, 4, 2], [5, 15, 15, 5], [14, 56, 84, 56, 14]), start=1):
        observed = small_census(n)
        assert observed == expected, (n, observed)
        print(n, observed, sum(observed), flush=True)
