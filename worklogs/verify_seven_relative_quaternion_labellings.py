"""Check the seven gluing equations on two sets of relative Schreier labellings."""

from regina import engine as regina

from verify_balanced_quaternion_free_basis import RESIDUAL, TREE, UNITS, multiply, reconstruct
from verify_seven_column_quaternion_repairs import FILLINGS, RETURNS
from verify_wheel_registration_counts import compose, inverse


def relatives(filling):
    """Evaluate the word of the right-Cayley tree path from 1 to each g."""
    paths = {0: tuple(range(len(filling[0])))}
    edges = [divmod(edge-1, 3) for edge in TREE]
    while len(paths) < 8:
        start = len(paths)
        for g, i in edges:
            h = multiply(g, UNITS[i])
            if g in paths and h not in paths:
                paths[h] = compose(paths[g], filling[i])
            elif h in paths and g not in paths:
                paths[g] = compose(paths[h], inverse(filling[i]))
        assert len(paths) > start
    return tuple(tuple(paths[i]) for i in range(8))


def check(relabellings):
    k = len(relabellings[0])
    images = [compose(reg, compose(q, inverse(reg))) for reg in relabellings for q in RETURNS]
    signed = {sign*(25+j): (row if sign == 1 else inverse(row))
              for j, row in enumerate(images) for sign in (1, -1)}
    basis_words = reconstruct()
    count = 7*(k-1)
    group = regina.GroupPresentation(count)
    matrix = regina.MatrixInt(count, count)

    def edge(h, x):
        return (h-1)*(k-1)+x-1 if h and x else None

    for r, j in enumerate(RESIDUAL):
        word = [-(25+j)]+basis_words[j]
        for x in range(k):
            y = x
            rel = regina.GroupExpression()
            for token in reversed(word):
                z = signed[token][y]
                h = (abs(token)-25)//3
                for u, sign in ((y, 1), (z, -1)):
                    letter = edge(h, u)
                    if letter is not None:
                        rel.addTermLast(letter, sign)
                        if x:
                            row = r*(k-1)+x-1
                            matrix.set(row, letter, matrix.entry(row, letter)+sign)
                y = z
            assert x == y
            group.addRelation(rel)
    group.simplify()
    assert group.countGenerators() == 0
    determinant = matrix.det()
    assert str(determinant) in ('1', '-1')
    return str(determinant)


def verify():
    common_moved = set.intersection(*({i for i, dest in enumerate(q) if i != dest} for q in RETURNS))
    assert common_moved == {1}
    orbit = {1}
    while True:
        reached = orbit | {q[i] for q in RETURNS for i in orbit}
        if reached == orbit:
            break
        orbit = reached
    assert len(orbit) == 7
    regs = [relatives(s) for s in FILLINGS]
    assert regs[0] != regs[1]
    for r in regs:
        print('Reduced 42 by 42 determinant', check(r))
    print('Both labelled solutions normally generate the free group of rank 42.')


if __name__ == '__main__':
    verify()
