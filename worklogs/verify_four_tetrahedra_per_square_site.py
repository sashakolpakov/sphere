"""Build and recognize the direct four-matching realization of square registrations."""

from verify_double_colour_black_splices import triangulation
from verify_rectangle_return_group import doubled, square_group
from verify_two_block_cubic_six_words import filled_group
from verify_two_cyclic_return_splittings import after, components, defect, inverse


def check(x, r, y, sphere):
    n = len(x)
    unit = list(range(n))
    s = after(r, after(inverse(y), x))
    a = doubled(unit, unit, True)
    alpha, beta = doubled(x, r, True), doubled(s, y, True)
    c = after(a, alpha)
    b = after(inverse(beta), c)
    assert len(components(a, b, c)) == 1
    assert after(b, b) == list(range(2*n)) and all(b[i] != i for i in range(2*n))
    rows = [list(range(2*n)), a, beta, c]
    u, v = after(x, after(s, inverse(x))), after(inverse(y), after(x, y))
    for omitted, pair in zip((3, 2, 1, 0), ((s, y), (x, r), (r, v), (u, y))):
        sub = [row for j, row in enumerate(rows) if j != omitted]
        generators = [after(inverse(sub[0]), other) for other in sub[1:]]
        assert len(components(*generators)) == len(components(*pair))
        assert defect(*pair) == 0
    native = filled_group(dict(a=a, b=beta, c=c), ('a', 'b', 'c', 'bA', 'cA', 'cB'))
    square = square_group(x, r, y, s)
    assert native.abelianisation() == square.abelianisation()
    tri = triangulation(rows)
    assert tri.size() == 4*n and tri.isValid() and tri.isClosed()
    assert tri.homology() == square.abelianisation()
    assert tri.isSphere() == sphere
    if sphere:
        native.simplify()
        assert native.countGenerators() == 0


if __name__ == '__main__':
    check([1, 0, 2], [2, 1, 0], [2, 1, 0], True)
    check([2, 0, 3, 1], [3, 1, 0, 2], [0, 2, 3, 1], True)
    check([1, 2, 3, 0], [3, 0, 1, 2], list(range(4)), True)
    for n in (2, 3, 5):
        cycle = [(i+1) % n for i in range(n)]
        check(cycle, inverse(cycle), cycle, False)
    print('Verified six direct face tables, their four residues and sphere recognition.')
