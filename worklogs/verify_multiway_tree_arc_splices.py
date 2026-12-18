"""Check the literal pure-mother stabilizer of batched prefix-arc cuts."""
from verify_flag_origami_realization import regina
from verify_tree_shore_positive_cycles import compose, cycles, inverse
from verify_two_block_cubic_six_words import filled_group
from verify_two_cyclic_return_splittings import components


def cyclic(order):
    result = list(range(len(order)))
    for i, j in zip(order, order[1:] + order[:1]):
        result[i] = j
    return tuple(result)


def example(blocks):
    order = [i for block in blocks for i in block]
    b, n = len(blocks[0]), len(order)
    q = cyclic(order)
    layers = []
    for colour in range(b):
        g = list(range(n))
        for i in range(colour, n-1, b):
            g[i], g[i+1] = i+1, i
        layers.extend((q, compose(g,q)))
    d = len(layers)
    left = tuple(((s+1) % d)*n+i for s in range(d) for i in range(n))
    mid = tuple(s*n+i for s, row in enumerate(layers) for i in row)
    other = compose(mid, compose(left,inverse(mid)))
    assert len(components(left,other)) == 1
    assert (len(cycles(left)) + len(cycles(other)) +
            len(cycles(compose(left,inverse(other)))) == len(left)+2)

    polygon = regina.GroupPresentation(n)
    for row in layers:
        for orbit in cycles(row):
            word = regina.GroupExpression()
            for i in orbit:
                word.addTermLast(i, 1)
            polygon.addRelation(word)
    native = filled_group(dict(a=left,y=mid), ('a','y','ayAY'))
    for group in (polygon,native):
        group.simplify()
        assert group.countGenerators() == 0


if __name__ == '__main__':
    example([[0,2,1,3],[4,5,6,7]])
    example([[0,2,3,1,4],[5,8,6,7,9]])
    print("Both batched path actions have planar links and trivial native stabilizer.")
