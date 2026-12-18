"""Check the two-block, role-preserving involution against the pure pair returns."""

from verify_double_colour_black_splices import triangulation
from verify_rectangle_return_group import doubled, filled_group
from verify_two_cyclic_return_splittings import after, components, inverse


def check(l, m, expected, sphere):
    n = len(l)
    unit = list(range(n))
    match = [3*row[i]+j for i in unit for j, row in enumerate((unit, l, m))]
    p = doubled(match, inverse(match), True)
    r = [3*i+j for i in range(2*n) for j in (1, 0, 2)]
    s = [3*i+j for i in range(2*n) for j in (0, 2, 1)]
    assert after(p, p) == list(range(6*n))
    assert len(components(r, s, p)) == 1
    recovered = [[(p[3*i+j]-3*n)//3 for i in unit] for j in range(3)]
    assert recovered == [unit, list(l), list(m)]
    x, y = after(p, r), after(p, after(r, after(s, r)))
    a = doubled(list(range(6*n)), list(range(6*n)), True)
    alpha, beta = doubled(x, r, True), doubled(s, y, True)
    c = after(a, alpha)
    native = filled_group(dict(a=a, b=beta, c=c), ('a', 'b', 'c', 'bA', 'cA', 'cB'))
    pure = filled_group(dict(l=l, m=m), ('l', 'm', 'lmLM'))
    assert native.abelianisation() == pure.abelianisation()
    assert str(pure.abelianisation()) == expected
    tri = triangulation((list(range(12*n)), a, beta, c))
    assert tri.size() == 24*n
    if sphere:
        assert tri.isValid() and tri.isClosed()
    assert tri.isSphere() == sphere
    if sphere:
        for group in (native, pure):
            group.simplify()
            assert group.countGenerators() == 0


if __name__ == '__main__':
    check([0], [0], '0', True)
    check([1, 2, 0], [0, 1, 2], '0', True)
    check([1, 0, 2], [2, 1, 0], '0', True)
    check([1, 2, 0], [1, 2, 0], 'Z_3', False)
    print('Decoded both matchings and verified four native face tables and their groups.')
