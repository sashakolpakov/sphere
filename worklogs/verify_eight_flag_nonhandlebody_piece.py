"""Fixed native certificate: an eight-intersection non-handlebody piece in S3."""
from itertools import combinations
import regina
from verify_compulsory_native_rows import components

TABLE = {
    0: [1, 7, 8, 10], 1: [0, 2, 6, 11],
    2: [3, 1, 10, 12], 3: [2, 4, 11, 6],
    4: [5, 3, 12, 8], 5: [4, 6, 13, 9],
    6: [7, 5, 1, 3], 7: [6, 0, 9, 13],
    8: [9, 9, 0, 4], 9: [8, 8, 7, 5],
    10: [11, 13, 2, 0], 11: [10, 12, 3, 1],
    12: [13, 11, 4, 2], 13: [12, 10, 5, 7],
}
LETTERS = list('BABABCACBCBABC')
SIGNS = [1, -1, 1, -1, 1, -1, 1, -1, -1, 1, -1, 1, -1, 1]

def check():
    for i, row in TABLE.items():
        for colour, j in enumerate(row):
            assert TABLE[j][colour] == i and SIGNS[i] == -SIGNS[j]
    _, alpha = components(TABLE, (0, 1))
    _, beta = components(TABLE, (2, 3))
    assert [sorted(x) for x in alpha] == [list(range(8)), [8, 9], list(range(10, 14))]
    beta_by_name = {}
    for curve in beta:
        name, = {LETTERS[i] for i in curve}
        beta_by_name[name] = curve
    assert {name: len(curve) for name, curve in beta_by_name.items()} == {'A': 4, 'B': 6, 'C': 4}
    matrix = [[sum(SIGNS[i] for i in curve if LETTERS[i] == name)
               for curve in alpha] for name in 'ABC']
    assert matrix == [[-1, 0, 1], [3, -1, -2], [-2, 1, 1]]
    for omitted_row in range(3):
        for omitted_col in range(3):
            minor = [[matrix[i][j] for j in range(3) if j != omitted_col]
                     for i in range(3) if i != omitted_row]
            assert abs(minor[0][0] * minor[1][1] - minor[0][1] * minor[1][0]) == 1

    # Both beta-ball channels connect the three spots, so Lambda is the
    # theta graph with edges A,B,C. Its A edge is a spanning tree.
    for colour in (0, 1):
        edges = [(LETTERS[i], LETTERS[TABLE[i][colour]])
                 for i in range(8) if i < TABLE[i][colour]]
        reached = {'A'}
        while True:
            enlarged = reached | {v for u, v in edges if u in reached} | {u for u, v in edges if v in reached}
            if enlarged == reached:
                break
            reached = enlarged
        assert reached == set('ABC')
    # The actual signed attaching walk after collapsing A is B^3 C^-2.
    retained_word = [(LETTERS[i], SIGNS[i]) for i in range(8) if LETTERS[i] != 'A']
    assert retained_word == [('B', 1)] * 3 + [('C', -1)] * 2
    assert [(LETTERS[i], SIGNS[i]) for i in (8, 9)] == [('B', -1), ('C', 1)]
    # Abelianization is Z (gcd(3,2)=1), but a 3-cycle and a transposition
    # give a nonabelian S3 quotient, so the group is not free.
    def compose(p, q):
        return tuple(p[q[i]] for i in range(3))
    identity, b, c = (0, 1, 2), (1, 2, 0), (1, 0, 2)
    assert compose(compose(b, b), b) == compose(c, c) == identity
    assert compose(b, c) != compose(c, b)

    for omitted in range(4):
        triple = tuple(c for c in range(4) if c != omitted)
        assert len(components(TABLE, triple)[1]) == 1
        assert sum(len(components(TABLE, pair)[1]) for pair in combinations(triple, 2)) - 7 == 2
    tri = regina.Triangulation3()
    cells = [tri.newTetrahedron() for _ in TABLE]
    for i, row in TABLE.items():
        for colour, j in enumerate(row):
            if i < j:
                cells[i].join(colour, cells[j], regina.Perm4())
    assert tri.isValid() and tri.isClosed() and tri.isOrientable()
    assert tri.countVertices() == 4 and tri.isSphere()
    return dict(tetrahedra=tri.size(), sphere=True,
                alpha_lengths=[len(x) for x in alpha],
                beta_lengths={name: len(x) for name, x in beta_by_name.items()},
                selected_word='B^3 C^-2', selected_piece_handlebody=False,
                iso_signature=tri.isoSig())

if __name__ == '__main__':
    print(check())
