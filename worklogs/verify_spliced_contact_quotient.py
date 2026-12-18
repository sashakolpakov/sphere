"""Check the coupled feedback rank of two different lane banks."""

from verify_permutation_cycle_splits import native_table, planar


def permutation(n, blocks):
    row = list(range(n))
    for block in blocks:
        for i, j in zip(block, block[1:] + block[:1]):
            row[i] = j
    return tuple(row)


def check(pairs):
    r = len(pairs)
    m = 2*r
    alpha = permutation(2*m, [(2*i, 2*i+1, 2*i+2, 2*i+3)
                               for i in range(0, m, 2)])
    beta = permutation(2*m, [tuple(range(0, 2*m, 2))])
    pi = permutation(m, pairs)
    wire = permutation(2*m, [(2*i, 2*pi[i]+1) for i in range(m)])
    assert planar(alpha, wire) and planar(beta, wire)
    unvisited = set(range(m))
    orbits = 0
    while unvisited:
        todo = [min(unvisited)]
        while todo:
            i = todo.pop()
            if i in unvisited:
                unvisited.remove(i)
                todo.extend((pi[i], i ^ 1))
        orbits += 1
    table = native_table(alpha, beta, wire)
    group = table.group()
    assert group.countRelations() == 0 and group.countGenerators() == r - orbits
    assert table.isSphere() == (r == orbits)
    return r - orbits


if __name__ == "__main__":
    assert check([(0, 1), (2, 3), (4, 5), (6, 7)]) == 0
    assert check([(0, 2), (1, 3), (4, 5), (6, 7)]) == 1
    assert check([(0, 7), (1, 2), (3, 4), (5, 6)]) == 3
    print("Contact parts agree in all three cases; residual free ranks are 0, 1 and 3.")
