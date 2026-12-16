"""Test synchronized hub rotations, their pin gaps, and periodic two-turn paths."""

from itertools import permutations
from math import factorial,gcd

from verify_aligned_word_macro import numbered,is_planar


def raw(s, h_order, zpin, hpin, zgap=0, hgap=0):
    n = len(s)
    inv = {j:i for i,j in enumerate(s)}
    rows = [[('B',t,i) for i in range(4)] for t in range(n)]
    rows += [[('X',t,i) for i in range(2)] for t in range(n)]
    zrot = [('B',j,0) for j in range(n)]
    hrot = [('X',j,0) for j in h_order]
    if zpin:
        z = ('Z',0,0)
        rows.append([z])
        zrot.insert(zgap,z)
    if hpin:
        h = ('H',0,0)
        rows.append([h])
        hrot.insert(hgap,h)
    orders = [zrot,hrot]
    orders += [[('B',t,1),('B',inv[t],3)] for t in range(n)]
    orders += [[('X',t,1),('B',t,2)] for t in range(n)]
    return numbered(rows,orders)


def formula(n,d):
    h = gcd(n,d)
    ell = n//h
    total = 0
    for e in range(1+h//2):
        if h!=2*e and ell%2==0:
            continue
        total += factorial(h)*ell**e//(factorial(h-2*e)*2**e*factorial(e))
    return total


def check(n):
    count = [0]*n
    for s in permutations(range(n)):
        sinv = {j:i for i,j in enumerate(s)}
        order = [sinv[j] for j in range(n)]
        d = s[s[0]]
        compatible = all(s[s[j]] == (j+d)%n for j in range(n))
        assert is_planar(*raw(s,order,False,False)) == compatible
        if not compatible:
            continue
        count[d]+=1
        assert is_planar(*raw(s,order,True,False))
        assert is_planar(*raw(s,order,False,True))
        admissible = [k for k in range(n) if is_planar(*raw(s,order,True,True,hgap=k))]
        assert admissible == ([0] if d==0 else []), (n,s,d,admissible)
        for t in range(n):
            for e in (-1,0,1):
                u = s[(sinv[t]+e)%n]
                for f in (-1,0,1):
                    j = (s[u]+f)%n
                    assert j == (s[t]+e+f)%n
                    if j==t:
                        h = gcd(n,d)
                        assert (s[t]-t)%h in {v%h for v in range(-2,3)}
    assert count == [formula(n,d) for d in range(n)]
    return count


if __name__ == '__main__':
    for n in range(3,8):
        print(n,check(n),flush=True)
