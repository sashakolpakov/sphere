"""Check planar cotree first returns and signed word groups independently of the full presentation."""
from verify_active_hexagon_compression import components, first_return
from verify_flag_origami_realization import flag_matchings, regina
from verify_quartic_dihedral_mother import integral_presentation
from verify_two_rail_involution_path import cycles, inverse, product


def partition(moves):
    labels = components(*moves)
    return [[i for i, label in enumerate(labels) if label == root] for root in sorted(set(labels))]


def planar(p, k):
    return all(sum(len(cycles(first_return(row, sites))) for row in (p, k, product(p, k)))
               == len(sites) + 2 for sites in partition((p, k)))


def reduce_tree(p, k, c, reverse=False):
    pages = components(p, k)
    parent = list(range(len(p)))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    tree = list(range(len(p)))
    kept = []
    blocks = partition((c, k))
    for block in (reversed(blocks) if reverse else blocks):
        i = block[0]
        left, right = root(pages[i]), root(pages[c[i]])
        if left == right:
            kept.append(block)
        else:
            parent[left] = right
            for j in block:
                tree[j] = c[j]
    assert len(kept) == len(blocks) - len(set(pages)) + 1
    darts = sorted(i for block in kept for i in block)
    x = first_return(product(inverse(p), tree), darts)
    kd, cd = (first_return(row, darts) for row in (k, c))
    assert first_return(product(inverse(p), c), darts) == product(x, cd)
    assert planar(inverse(x), kd)
    if all(p[p[i]] == i != p[i] for i in range(len(p))):
        assert all(x[x[i]] == i != x[i] for i in range(len(x)))
    return x, kd, cd


def words_on_cotree(x, k, c):
    blocks = partition((c, k))
    letter = [None] * len(c)
    for j, block in enumerate(blocks):
        i = block[0]
        for site in (i, k[i], k[k[i]]):
            letter[site], letter[c[site]] = (j, 1), (j, -1)
    group = regina.GroupPresentation(len(blocks))
    for orbit in cycles(product(x, c)):
        word = regina.GroupExpression()
        for i in orbit:
            word.addTermLast(*letter[i])
        group.addRelation(word)
    group.simplify()
    return group


def check(p, k, c, reverse=False):
    assert planar(p, k)
    old = integral_presentation(product(c, inverse(p)), product(c, k), c)
    x, kd, cd = reduce_tree(p, k, c, reverse)
    collapsed = words_on_cotree(x, kd, cd)
    assert collapsed.abelianisation() == old.abelianisation()
    parts = partition((x, kd, cd))
    defect = len(partition((x, kd))) - len(parts)
    homology = regina.AbelianGroup()
    homology.addRank(defect)
    for part in parts:
        xx, kk, cc = (first_return(move, part) for move in (x, kd, cd))
        compact = integral_presentation(product(cc, xx), product(cc, kk), cc)
        homology.addGroup(compact.abelianisation())
    assert homology == old.abelianisation()
    return len(x)//6, defect, old, collapsed


def check_flags(tri):
    size = tri.size()
    first, second, third = flag_matchings(tri)
    # With rank 3 as reference the A,B,C rows are rank 2,1,0 respectively.
    c = inverse(third)
    b = product(c, first)
    a = product(c, second)
    p, k = product(inverse(a), c), product(c, b)
    for reverse in (False, True):
        r, defect, old, group = check(p, k, c, reverse)
        assert r == size + 1 and defect == 0
        assert old.abelianisation() == tri.homology()
        assert group.countGenerators() <= 1  # The examples below have cyclic group.
    return r, str(group.abelianisation())


def branch_example(shift):
    # A central trivalent vertex and three looped leaves on either page.
    n = 24
    p, c = list(range(n)), list(range(n))
    k = tuple(i - i%3 + (i+1)%3 for i in range(n))
    for base in (0, 12):
        for j in range(3):
            stem, side = base + j, base + 3*(j+1)
            p[stem], p[side] = side, stem
            p[side+1], p[side+2] = side+2, side+1
    for j in range(4):
        other = 0 if j == 0 else 1+(1-j+shift)%3
        for i in range(3):
            u, v = 3*j+i, 12+3*other+(-i)%3
            c[u], c[v] = v, u
    r, defect, old, group = check(tuple(p), k, tuple(c))
    assert r == 3 and defect == (2 if shift else 0)
    assert group.countRelations() == old.countRelations() == 0
    assert group.countGenerators() == old.countGenerators() == defect
    return defect


if __name__ == "__main__":
    for tri in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere(),
                regina.Example3.s2xs1(), regina.Example3.lens(5, 2)):
        print(tri.isoSig(), check_flags(tri))
    print("Two branch registrations have free ranks", [branch_example(i) for i in (0, 1)])
