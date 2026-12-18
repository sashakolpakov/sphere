"""Check the owner budget using the original face images and actual conjugate diagrams."""

from itertools import combinations, product

from verify_flag_origami_realization import flag_matchings, origami_tables, regina
from verify_two_cyclic_return_splittings import after, components, inverse


def split(l,m,a):
    b = l[a]
    c = l[b]
    assert l[c] == a and len({a,b,c}) == 3
    z = len(l)
    ll, mm = list(l)+[c], list(m)+[b]
    ll[b], ll[c] = a, z
    mm[inverse(m)[b]] = z
    old, new = after(l,m), after(ll,mm)
    assert all(new[i] == j or new[i] == z and new[z] == j for i,j in enumerate(old))
    return ll, mm


def open_pieces(edges, opened):
    # The halfedge at an opened vertex on its chosen edge is an external end.
    reach = [set() for _ in edges]
    for vertex in {v for edge in edges for v in edge}:
        chosen = opened.get(vertex)
        ports = [i for i,edge in enumerate(edges) if vertex in edge and i != chosen]
        for i in ports:
            reach[i].update(ports)
    unseen = set(range(len(edges)))
    count = 0
    while unseen:
        current = [unseen.pop()]
        for i in current:
            for j in reach[i] & unseen:
                unseen.remove(j)
                current.append(j)
        count += 1
    return count


def local_check(edges, vertices):
    for j in range(vertices+1):
        for subset in combinations(range(vertices),j):
            options = [[i for i,e in enumerate(edges) if v in e] for v in subset]
            for choices in product(*options):
                assert open_pieces(edges,dict(zip(subset,choices))) <= 1+j//2


def check(tri):
    l,m = origami_tables(flag_matchings(tri))
    triples = [list(sorted(o)) for o in components(l) if len(o) == 3]
    n,v = tri.size(),tri.countVertices()
    assert len(triples) == 4*n
    for batch in ([], triples[:1], triples[1::3], triples[::2], triples):
        ll, mm = list(l), list(m)
        for j,o in enumerate(batch):
            ll, mm = split(ll, mm, o[j%3])
        compare = after(mm,after(ll,inverse(mm)))
        a0 = len(components(ll,compare))
        owner = [i if ll[ll[i]] != i else ll[i] for i in range(len(ll))]
        s = len(batch)
        assert 2*(a0-(4*n+v)) <= s
        assert len(components(owner,mm)) >= n+v-2*s
        assert len(components(mm))-len(components(ll)) == -4*n-s


if __name__ == '__main__':
    local_check([(0,1)]*3,2)
    local_check(list(combinations(range(4),2)),4)
    for tri in (regina.Example3.simplicialSphere(),regina.Example3.threeSphere(),
                regina.Example3.lens(5,2),regina.Example3.threeTorus()):
        check(tri)
    print('Verified both local budgets and simultaneous rank-flag splits on four closed inputs.')
