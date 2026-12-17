"""Build the actual orientation quotient of a paired chamber table."""

from collections import Counter

from regina import engine as regina

from verify_growing_common_power_roots import compose, inverse, relative
from verify_plane_edge_pairing_commutator_transfer import edge_pairings, half_group, small_plane_maps
from verify_tree_shore_positive_cycles import native_table


def quotient_chambers(a, c, h):
    n = len(a)
    b = compose(a, c)
    u = compose(a, compose(h, inverse(a)))
    x = compose(u, h)
    table = native_table(a, relative(x, b), x)
    quotient = regina.Triangulation3()
    cells = quotient.newTetrahedra(n)
    identity = regina.Perm4()
    # native_table uses A, B, I, X.  The involution interchanges I and X.
    exchange = regina.Perm4(2, 3)
    black = {i: j for j, i in enumerate(i for i in range(n) if i < h[i])}
    white = {i: n // 2 + j for j, i in enumerate(i for i in range(n) if i < u[i])}
    for colour, row in enumerate((a, b, range(n), x)):
        for origin, source in black.items():
            target = row[origin]
            if target in white:
                cells[source].join(colour, cells[white[target]], identity)
            else:
                cells[source].join(colour, cells[white[u[target]]], exchange)
    return table, quotient


def census():
    for n, shapes in small_plane_maps(4):
        c = tuple(i ^ 1 for i in range(n))
        counts = Counter()
        for a in shapes:
            for h in edge_pairings(c):
                table, quotient = quotient_chambers(a, c, h)
                assert quotient.isValid() and not quotient.isOrientable()
                cover = quotient.doubleCover()
                assert cover.isIsomorphicTo(table) is not None
                assert half_group(a, c, h).abelianisation() == quotient.homology()
                counts[(table.isClosed(), quotient.isClosed())] += 1
        print(f'darts={n} pairs={sum(counts.values())} closed (native, quotient)={dict(sorted(counts.items()))}')


if __name__ == '__main__':
    census()
