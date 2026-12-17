"""Check the finite quotient, bounded digits and the lifted station-tree group."""

from fractions import Fraction
from itertools import product
from random import Random


def bounded_digits(coefficients):
    l = len(coefficients)
    data = [[Fraction(l*(i == j)-(j == (i-1) % l)-(j == (i+1) % l))
             for j in range(l)] + [Fraction(coefficients[i])] for i in range(l)]
    for j in range(l):
        pivot = data[j][j]
        data[j] = [entry / pivot for entry in data[j]]
        for i in range(l):
            if i != j:
                multiple = data[i][j]
                data[i] = [a - multiple*b for a, b in zip(data[i], data[j])]
    u = [round(row[-1]) for row in data]
    digits = tuple(coefficients[j] - l*u[j] + u[(j-1) % l] + u[(j+1) % l]
                   for j in range(l))
    assert max(map(abs, digits)) <= (l+2)//2
    return digits


def station_inventory(l):
    x = (1, 0)
    def advance(v):
        return (-v[1], v[0]+l*v[1])
    basis = [x]
    for _ in range(l+1):
        basis.append(advance(basis[-1]))
    a, c = basis[l][0]-1, basis[l][1]
    b, d = basis[l+1][0], basis[l+1][1]-1
    det = abs(a*d-b*c)
    # Multiplication by the adjugate identifies the lattice quotient with
    # its image in the two residues modulo the determinant.
    def residue(v):
        return (d*v[0]-b*v[1]) % det, (a*v[1]-c*v[0]) % det
    def value(digits):
        return residue(tuple(sum(n*e[j] for n, e in zip(digits, basis)) for j in range(2)))
    rng = Random(l)
    for _ in range(16):
        before = tuple(rng.randrange(-10**7, 10**7) for _ in range(l))
        assert value(before) == value(bounded_digits(before))
    if l <= 5:
        cube = list(product(range(l-2), repeat=l))
        assert len({value(digits) for digits in cube}) == len(cube)
        limit = (l+2)//2
        alphabet = range(-limit, limit+1)
        assert len({value(digits) for digits in product(alphabet, repeat=l)}) == det
    if l == 3:
        check_tree_presentation(l, det, basis, residue)
    return l*det


def check_tree_presentation(l, det, basis, residue):
    from collections import deque
    from verify_ternary_square_triangle_test import presentation

    # The four generators are x, y, t, and their named digit x².
    mother = [(1, 2, -1, -2), (3, 1, -3, -2),
              (3, 2, -3, *(-2,)*l, 1), (4, -1, -1)]
    at_root = [(3,)*l,
               (3,)*l + (1,) + (-3,)*l + (-1,),
               (3,)*l + (2,) + (-3,)*l + (-2,)]
    address = [(0, 0, 0)]
    lookup = {address[0]: 0}
    moves = []
    for a, b, t in address:
        row = []
        dx = residue(basis[t])
        dy = residue(basis[t+1])
        for c, d, shift in ((*dx, 0), (*dy, 0), (0, 0, 1), (2*dx[0], 2*dx[1], 0)):
            target = ((a+c) % det, (b+d) % det, (t+shift) % l)
            if target not in lookup:
                lookup[target] = len(address)
                address.append(target)
            row.append(lookup[target])
        moves.append(row)
    assert len(address) == l*det
    predecessors = [[None]*4 for _ in address]
    for i, targets in enumerate(moves):
        for s, j in enumerate(targets):
            predecessors[j][s] = i

    def lift(i, word):
        lifted = []
        for value in word:
            s = abs(value)-1
            j = moves[i][s] if value > 0 else predecessors[i][s]
            lifted.append((4*(i if value > 0 else j)+s, 1 if value > 0 else -1))
            i = j
        return i, lifted

    rows = []
    for i in range(len(address)):
        for word in mother:
            final, lifted = lift(i, word)
            assert i == final
            rows.append(lifted)
    order = Random(17).sample(range(len(address)), len(address))
    for source, target in zip(order, order[1:]):
        pending = deque([source])
        paths = {source: ()}
        while target not in paths:
            i = pending.popleft()
            for value in (1, -1, 2, -2, 3, -3, 4, -4):
                j, _ = lift(i, (value,))
                if j not in paths:
                    paths[j] = paths[i]+(value,)
                    pending.append(j)
        assert len(paths[target]) <= 3*l
        rows.append(lift(source, paths[target])[1])
    for word in at_root:
        final, lifted = lift(order[0], word)
        assert final == order[0]
        rows.append(lifted)
    group = presentation(4*len(address), rows)
    group.simplify()
    assert group.countGenerators() == group.countRelations() == 0


if __name__ == '__main__':
    for l in range(3, 12):
        print(f'l={l}, {station_inventory(l)} stations')
