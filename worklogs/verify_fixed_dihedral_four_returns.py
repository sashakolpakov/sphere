"""Compare the fixed-dihedral words, native homology and numerical matching inverse."""

from verify_double_colour_black_splices import triangulation
from verify_flag_origami_realization import regina
from verify_two_cyclic_return_splittings import after, components, inverse
from verify_two_block_cubic_six_words import filled_group


def check(k, a, expected_sphere=None):
    n = 2*k
    r = [i ^ 1 for i in range(n)]
    s = [2*((j+1)%k)+1 if not role else 2*((j-1)%k)
         for j in range(k) for role in range(2)]
    b = after(r, after(s, a))
    c = after(r, a)
    native = filled_group(dict(a=r, b=b, c=c), ('a','b','c','bA','cA','cB'))
    group = regina.GroupPresentation(n+1)
    seam_count = 0
    for masks in ((), (r,), (s,), (s,r)):
        row = a
        for step in masks:
            row = after(step,row)
        seen = set()
        for start in range(n):
            if start in seen:
                continue
            word = regina.GroupExpression()
            i = start
            while i not in seen:
                seen.add(i)
                word.addTermLast(i,1)
                target = a[i]
                if masks and masks[0] is s and target in (0,s[0]):
                    word.addTermLast(n, 1 if target == 0 else -1)
                    seam_count += 1
                i = row[i]
            group.addRelation(word)
    assert seam_count == 4
    assert group.abelianisation() == native.abelianisation()
    if expected_sphere is not None:
        actual = triangulation([list(range(n)),r,b,c])
        assert actual.isSphere() == expected_sphere
        for presentation in (native,group):
            presentation.simplify()
            assert (presentation.countGenerators() == 0) == expected_sphere


def matching(pi, expected_sphere):
    k = len(pi)
    a = [0]*(2*k)
    for i, j in enumerate(pi):
        a[2*i] = 2*j+1
        a[2*j+1] = 2*i
    check(k,a,expected_sphere)
    t = [(i+1)%k for i in range(k)]
    x = pi
    y = after(t,inverse(x))
    r, s = inverse(x), after(inverse(x), after(inverse(y), x))
    u = [i^1 for i in range(2*k)]
    alpha = [2*(x[j] if not e else r[j])+(1-e) for j in range(k) for e in range(2)]
    beta = [2*(s[j] if not e else y[j])+(1-e) for j in range(k) for e in range(2)]
    gamma = after(u,after(beta,inverse(alpha)))
    assert alpha == a
    assert [gamma[2*i] for i in range(k)] == [2*j+1 for j in t]
    assert [after(u,alpha)[2*i]//2 for i in range(k)] == x
    assert [after(beta,u)[2*i]//2 for i in range(k)] == y
    assert len(components(after(y,x))) == 1


if __name__ == '__main__':
    matching([1,0,2,4,3], True)
    matching([2,0,1], False)
    check(4, [1,5,3,7,0,2,4,6])
    print('Verified the four literal return families and positive-grade inverse.')
