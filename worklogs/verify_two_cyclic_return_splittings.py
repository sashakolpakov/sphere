"""Read the cotree return words from the two cyclic splittings of a square action."""

from regina import engine as regina
from verify_rectangle_return_group import orbit_indices, square_group
from verify_tetrahedral_face_pairs_in_two_planar_maps import after, components, inverse


def seam(a, b, c, d):
    product = after(a, b)
    assert product == after(c, d)
    left, right = orbit_indices(a, b), orbit_indices(c, d)
    cycles = components(product)
    n = len(a)
    parent = list(range(2*n))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    rank = 0
    labels = [0]*n
    cotree = []
    for cycle in cycles:
        i = min(cycle)
        u, v = root(left[i]), root(n + right[i])
        if u != v:
            parent[u] = v
        else:
            rank += 1
            cotree.append(i)
            for site in cycle:
                labels[site] = rank
    return labels, cotree


def defect(a, b):
    def count(p):
        return len(components(p))
    return len(a) + 2*len(components(a, b)) - count(a) - count(b) - count(after(a, b))


def check(x, r, y):
    xi, yi = inverse(x), inverse(y)
    s = after(r, after(yi, x))
    u, v = after(x, after(s, xi)), after(yi, after(x, y))
    p_edges, p_cotree = seam(x, r, u, y)
    _, q_cotree = seam(s, y, r, v)
    groups = []
    if defect(x, r) == defect(y, s) == 0:
        groups.append(square_group(x, r, y, s))
    if not groups:
        return
    planar = all(defect(a, b) == 0 for a, b in ((x, r), (u, y), (s, y), (r, v)))
    balanced = len(p_cotree) == len(q_cotree)
    if groups[0].abelianisation().rank() == 0:
        assert planar and balanced
    if not (planar and balanced):
        return
    group = regina.GroupPresentation(len(p_cotree))
    for start in q_cotree:
        i = start
        relation = regina.GroupExpression()
        while True:
            j = y[i]
            k = x[j]
            l = u[k]
            i = xi[l]
            for edge in (-p_edges[j], p_edges[k], -p_edges[l], p_edges[i]):
                if edge:
                    relation.addTermLast(abs(edge)-1, 1 if edge > 0 else -1)
            if i == start:
                break
        group.addRelation(relation)
    assert group.abelianisation() == groups[0].abelianisation()
    for item in (group, groups[0]):
        item.simplify()
    assert (group.countGenerators() == 0) == (groups[0].countGenerators() == 0)


if __name__ == '__main__':
    for n in (3, 5, 7):
        cycle = [(i+1) % n for i in range(n)]
        check(cycle, list(range(n)), cycle)
        check(cycle, inverse(cycle), cycle)
        check(cycle, [(1-i) % n for i in range(n)], [(i+2) % n for i in range(n)])
    # Here Y and S are trivial and the two splittings have different orbit lists.
    check([1, 2, 3, 0], [3, 0, 1, 2], list(range(4)))
    print('Compared cotree and square presentations on ten actions.')
