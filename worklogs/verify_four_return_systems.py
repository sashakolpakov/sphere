"""Check the full macro row and its four reduced cycle systems."""

from itertools import permutations
from random import Random

from regina import engine as regina
from verify_doubled_partner_genus_halving import packet_addresses
from verify_fixed_boundary_guarded_fillings import filling_data
from verify_involution_packet_frontier import gates
from verify_second_guarded_filling import native_union, presentation
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def interleaved(permutation):
    n = len(permutation)
    out = list(range(2*n))
    for i, j in enumerate(permutation):
        out[2*i], out[2*j+1] = 2*j+1, 2*i
    return tuple(out)


def sphere_matching_group(partner, systems):
    representatives = [i for i, j in enumerate(partner) if i < j]
    names = {}
    for j, i in enumerate(representatives):
        names[i], names[partner[i]] = j+1, -(j+1)
    group = regina.GroupPresentation(len(representatives))
    for gate in systems:
        for orbit in cycles(compose(inverse(gate), partner)):
            word = regina.GroupExpression()
            for i in orbit:
                v = names[i]
                word.addTermLast(abs(v)-1, 1 if v > 0 else -1)
            group.addRelation(word)
    group.simplify()
    return group


def macro_chart(partner, extra_b, extra_c, native=False):
    k = len(partner)
    base_parts = range(5*k)
    mu = tuple(5*partner[i//5]+4-i%5 for i in base_parts)
    pi = tuple(2*j+u for j in mu for u in range(2))
    _, _, first = filling_data(pi)
    site = {a: x for x, a in packet_addresses(mu, len(first)//2).items()}
    b = tuple((i+1 if i%2 else i-1) % k for i in range(k))
    c = tuple(i^1 for i in range(k))

    def gate(step, _words, _reference):
        row = list(range(len(step)))

        def swap(x, y):
            assert row[x] == x and row[y] == y
            row[x], row[y] = y, x

        def apply(order, points):
            assert all(row[x] == x for x in points)
            for i, j in enumerate(order):
                row[points[i]] = points[j]

        for x, y in gates(mu):
            swap(site[x], site[y])
        def A(i):
            return site[mu[i], 4]

        def B(i):
            return site[mu[i], 7]

        def C(i):
            return site[i, 12]

        def D(i):
            return site[i, 15]

        for i in range(k):
            v = 5*i
            swap(A(v), A(v+1))
            swap(A(v+2), A(v+3))
            swap(D(v+1), D(v+2))
            swap(D(v+3), D(v+4))
        apply(b, [B(5*i + (3 if i%2 else 1)) for i in range(k)])
        apply(c, [C(5*i + (0 if i%2 else 4)) for i in range(k)])
        apply(extra_b, [B(5*i + (1 if i%2 else 3)) for i in range(k)])
        apply(extra_c, [C(5*i + (4 if i%2 else 0)) for i in range(k)])
        return tuple(row)

    expected = sphere_matching_group(partner, (b,c,extra_b,extra_c))
    actual, rows, first, second = presentation(pi, gate)
    assert actual.abelianisation() == expected.abelianisation()
    if not expected.countRelations():
        assert actual.countRelations()==0 and actual.countGenerators()==expected.countGenerators()
    if native:
        tri = native_union(rows, first, second)
        assert tri.isValid()
        if not expected.countGenerators():
            tri.simplify()
            assert tri.isSphere()


if __name__ == '__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--native',action='store_true')
    args=parser.parse_args()
    rng=Random(69094)
    for n in (1,2,3,4,8):
        k=2*n
        cycle=tuple((i+1)%k for i in range(k))
        reverse=inverse(cycle)
        identity=tuple(range(k))
        b=tuple((i+1 if i%2 else i-1)%k for i in range(k))
        c=tuple(i^1 for i in range(k))
        samples=list(permutations(range(n))) if n<=3 else [rng.sample(range(n),n) for _ in range(2)]
        count=0
        for perm in samples:
            for x,y in ((identity,identity),(cycle,reverse),(c,b)):
                macro_chart(interleaved(perm),x,y,args.native and n==1 and count==0)
                count+=1
        print(n,'matched edges:',count,'material macro rows',flush=True)
