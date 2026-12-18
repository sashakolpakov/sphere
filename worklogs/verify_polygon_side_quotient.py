"""Compare the polygon side quotient with the filled free-mother presentation."""
from verify_flag_origami_realization import regina
from verify_tree_shore_positive_cycles import compose, cycles, inverse
from verify_two_block_cubic_six_words import filled_group
from verify_two_cyclic_return_splittings import components


def polygon_group(a, y):
    b = compose(y, compose(a, inverse(y)))
    vertices = components(a, b)
    vertex = {i: j for j, orbit in enumerate(vertices) for i in orbit}
    parent = list(range(len(vertices)))
    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    rank = 0
    labels = {}
    for block in cycles(a):
        heads = {vertex[i] for i in block}
        tails = {vertex[y[i]] for i in block}
        assert len(heads) == len(tails) == 1
        u, v = root(heads.pop()), root(tails.pop())
        if u != v:
            parent[u] = v
            name = -1
        else:
            name = rank
            rank += 1
        labels.update((i, name) for i in block)
    group = regina.GroupPresentation(rank)
    for face in cycles(y):
        word = regina.GroupExpression()
        for i in face:
            if labels[i] >= 0:
                word.addTermLast(labels[i], 1)
        group.addRelation(word)
    return group


def check(a, expected, involution=False):
    k = len(a)
    t = tuple((i+1) % k for i in range(k))
    y = compose(inverse(a),t)
    native = filled_group(dict(a=a,y=y), ('a','y','ayAY'))
    quotient = polygon_group(a,y)
    assert str(quotient.abelianisation()) == expected
    if involution:
        assert all(a[a[i]] == i for i in range(k))
        assert native.abelianisation() == quotient.abelianisation()
        for group in (native, quotient):
            group.simplify()
            if expected == "0":
                assert group.countGenerators() == 0


if __name__ == "__main__":
    check((1,0,2,4,3), "0", involution=True)
    check((2,3,0,1), "Z_2", involution=True)
    check((1,2,0), "0")
    print("The polygon quotient includes the disk and projective-plane stabilizers.")
