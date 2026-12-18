"""Verify two different normal-kernel repairs with identical named return words."""

from collections import Counter

from regina import engine as regina

from verify_multiple_numerical_return_charts import based_group, matching_rows
from verify_periodic_two_word_exchange import registers
from verify_wheel_registration_counts import compose, inverse


FILLINGS = (
    ((5, 6, 4, 2, 0, 1, 3), (3, 6, 5, 1, 2, 0, 4), (0, 2, 6, 5, 3, 4, 1)),
    ((2, 4, 6, 3, 0, 1, 5), (4, 5, 3, 0, 6, 2, 1), (3, 6, 1, 0, 2, 4, 5)),
)
RETURNS = ((0, 4, 2, 5, 1, 3, 6), (0, 3, 2, 6, 4, 5, 1), (1, 2, 0, 3, 4, 5, 6))
# Images of 1,i,j,k under left multiplication by i,j,-k.
QUATERNION = ((1, 4, 3, 6), (2, 7, 4, 1), (7, 6, 1, 0))


def native(filling, degree):
    p, sigma = [], []
    for colour in range(3):
        for col in range(7):
            for h in range(degree):
                p.append((7*((colour+1) % 3)+col)*degree+h)
                new_h = 0 if degree == 1 else (QUATERNION[colour][h % 4]+4*(h//4)) % 8
                sigma.append((7*colour+filling[colour][col])*degree+new_h)
    lam = compose(inverse(sigma), p)
    (p_check, q), words = registers(9, 4, 2, lam, sigma)
    assert tuple(p) == tuple(p_check)
    assert tuple(q) == tuple((7*i+dest)*degree+h for i, row in enumerate(RETURNS)
                             for dest in row for h in range(degree))
    group = based_group(lam, sigma, p, q, words)
    if degree == 8:
        assert group.countGenerators() == 0
    aa, cc, bb = matching_rows(9, 4, 2, lam, sigma)
    rows = (range(len(bb)), inverse(aa), inverse(cc), bb)
    table = regina.Triangulation3()
    cells = table.newTetrahedra(2*len(bb))
    for colour, row in enumerate(rows):
        for i, dest in enumerate(row):
            cells[i].join(colour, cells[len(bb)+dest], regina.Perm4())
    assert table.size() == 756*degree and table.isConnected() and table.isValid() and table.isClosed()
    return table, group


def check_projection(parent, cover):
    def project(tet):
        bank, site = divmod(tet, 9*21*8)
        sheet, phase = divmod(site, 9)
        return bank*9*21 + 9*(sheet//8) + phase

    for cell in cover.tetrahedra():
        base = parent.tetrahedron(project(cell.index()))
        for colour in range(4):
            assert project(cell.adjacentTetrahedron(colour).index()) == base.adjacentTetrahedron(colour).index()
            assert cell.vertex(colour).degree() == base.vertex(colour).degree()
        for e in range(6):
            assert cell.edge(e).degree() == base.edge(e).degree()


def refinement(tables):
    labels = [[tuple(sorted(t.edge(j).degree() for j in range(6))) for t in tab.tetrahedra()]
              for tab in tables]
    neighbours = [[[t.adjacentTetrahedron(j).index() for j in range(4)] for t in tab.tetrahedra()]
                  for tab in tables]
    for depth in range(4):
        counts = [Counter(row) for row in labels]
        assert counts[2] == Counter({a: 8*b for a, b in counts[0].items()})
        assert counts[3] == Counter({a: 8*b for a, b in counts[1].items()})
        assert (counts[0] == counts[1]) == (depth < 3)
        if depth < 3:
            classes = {label: i for i, label in enumerate(sorted(set().union(*counts)))}
            numeric = [[classes[label] for label in row] for row in labels]
            labels = [[(row[i], tuple(sorted(row[j] for j in adj))) for i, adj in enumerate(graph)]
                      for row, graph in zip(numeric, neighbours)]


def verify():
    parents, covers = [], []
    for filling in FILLINGS:
        parent, group = native(filling, 1)
        print('Base return presentation', group, flush=True)
        cover, _ = native(filling, 8)
        check_projection(parent, cover)
        parents.append(parent)
        covers.append(cover)
    refinement(parents+covers)
    print('Two connected eightfold covers, trivial lifted presentations, distinct unmarked tables at depth 3.')


if __name__ == '__main__':
    verify()
