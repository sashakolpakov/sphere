"""Compare face partitions with the first-return criterion and direct recognition."""
from itertools import permutations
from math import comb

from count_single_cycle_sphere_extensions import extension_counts, first_return, face_weight, symmetric_counts
from verify_two_return_port_order_mass import compose, cycles, inverse, noncrossing


def orbit_count(b, c):
    parent = list(range(len(b)))

    def root(x):
        while x != parent[x]:
            x = parent[x]
        return x

    for i in range(len(b)):
        for x in (b[i], c[i]):
            parent[root(i)] = root(x)
    return len({root(x) for x in parent})


def criterion(b, c, m):
    v, y = first_return(b,m), first_return(c,m)
    if not noncrossing(v) or not noncrossing(y):
        return False
    components = orbit_count(b,c)
    if orbit_count(v,y) != components:
        return False
    return len(cycles(b))+len(cycles(c))+len(cycles(compose(c,inverse(b)))) == len(b)+2*components


def check(n, m, native=False):
    perms = list(permutations(range(n)))
    records = [b for b in perms if all(min(row)<m for row in cycles(b))]
    if n >= 6:
        records = records[::max(1,len(records)//13)]
    successes = 0
    for b in records:
        direct = [0,0]
        for c in perms:
            passed = criterion(b,c,m)
            if native:
                from verify_full_wreath_native_doubling import triangulation
                a = tuple((*range(1,m),0,*range(m,n)))
                tri = triangulation((tuple(range(n)),a,b,c))
                assert passed == (tri.isValid() and not tri.isIdeal() and tri.isSphere()), (b,c,m)
            direct[(n-len(cycles(c)))%2] += passed
        assert extension_counts(b,m) == tuple(direct), (b,m,direct,extension_counts(b,m))
        successes += sum(direct)
    print(n,m,len(records),successes,flush=True)


if __name__ == "__main__":
    for h in range(10):
        for anchors in range(1,9):
            degree = 2*h+anchors+1
            assert face_weight((0,)*h+(1,)*anchors,1) == (anchors+1)*comb(degree,h)//degree
    for n in range(3,7):
        for m in range(2,n):
            check(n,m,n<=4)
    check(7,4)
    from count_two_overlapping_retained_cycles import overlap_counts
    for m in range(3,9):
        for h in range(1,9):
            b = (m,0,*range(2,m),*range(m+1,m+h),1)
            assert overlap_counts(m,h) == extension_counts(b,m)
    for m in (4,5,6,7):
        b = (m,0,*range(2,m),m+1,m+2,1)
        print(m,extension_counts(b,m),flush=True)
        if m%3:
            print(m,symmetric_counts(b,m),flush=True)
