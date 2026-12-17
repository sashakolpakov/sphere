"""Check a three-sheet sphere insertion and all six proper subbatches."""
from itertools import combinations

try:
    from regina import engine as regina
except ImportError:
    import regina

from verify_clock_cycle_substitution import six_word_nullity


def cube_packet(kept):
    rows = [[i ^ mask for i in range(8)] for mask in (1, 2, 4)]
    names = {t: 8 + j for j, t in enumerate(sorted(kept))}
    insertions = [{6: (0, 1, 2)}, {3: (1, 2, 0)}, {6: (0,), 5: (1,), 0: (2,)}]
    for row, gaps in zip(rows, insertions):
        row.extend(range(8, 8 + len(names)))
        for source, order in gaps.items():
            for t in reversed(order):
                if t in names:
                    new = names[t]
                    row[source], row[new] = new, row[source]
    return rows


def material(rows):
    n = len(rows[0])
    mesh = regina.Triangulation3()
    tetrahedra = mesh.newTetrahedra(2 * n)
    for colour, row in enumerate([range(n), *rows]):
        for source, target in enumerate(row):
            tetrahedra[source].join(colour, tetrahedra[n + target], regina.Perm4())
    return mesh


def main():
    expected = {(): 0, (0,): 1, (1,): 1, (2,): 2,
                (0, 1): 1, (0, 2): 1, (1, 2): 1, (0, 1, 2): 0}
    for width in range(4):
        for selected in combinations(range(3), width):
            rows = cube_packet(selected)
            rank = six_word_nullity(rows)
            mesh = material(rows)
            sphere = mesh.isSphere()
            assert rank == expected[selected]
            assert sphere == (width in (0, 3))
            print(selected, "binary rank", rank, "sphere", sphere)


if __name__ == "__main__":
    main()
