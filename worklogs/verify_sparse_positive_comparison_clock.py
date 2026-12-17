"""Check the positive cycle words and sparse slot deletions on the four-sheet quotient."""
from itertools import permutations
from random import Random

from verify_four_sheet_cube_quotient import incidence_group, plane
from verify_removed_exceptional_cycle import orbit_sets
from verify_ternary_square_triangle_test import compose, inverse, presentation


def theta_chart(a,b,permutation):
    n=len(a)
    rotation,red,blue=([None]*(6*n) for _ in range(3))

    def dart(shore,i,h):
        return (shore*n+i)*3+h%3

    for h,pairing in enumerate((range(n),a,b)):
        for i in range(n):
            left,right=dart(0,i,h),dart(1,i,h)
            rotation[left],rotation[right]=dart(0,i,h+1),dart(1,i,h-1)
            partner=dart(1,permutation[i],h+1)
            red[left],red[partner]=partner,left
            partner=dart(1,pairing[i],h)
            blue[left],blue[partner]=partner,left
    return tuple(rotation),tuple(red),tuple(blue)


def positive_rows(a,b,permutation):
    return [tuple(orbit) for col in (range(len(a)),a,b)
            for orbit in orbit_sets((compose(inverse(permutation),col),))]


def planar_blue(a,b):
    faces=sum(len(orbit_sets((g,))) for g in (a,b,compose(inverse(a),b)))
    return len(orbit_sets((a,b)))==1 and faces==len(a)+2


def cyclic(word):
    return min(word[i:]+word[:i] for i in range(len(word)))


def theta_test(a,b,permutation):
    rotation,red,blue=theta_chart(a,b,permutation)
    assert plane(rotation,red) and plane(rotation,blue)
    n=len(a)
    last=compose(red,compose(inverse(rotation),blue))
    inverse_partner=inverse(permutation)
    native_words=[]
    for orbit in orbit_sets((last,)):
        positive=tuple(inverse_partner[x//3-n] for x in orbit if x//3>=n)
        if positive:
            word=positive
        else:
            word=tuple(reversed(tuple(inverse_partner[blue[x]//3-n] for x in orbit)))
        native_words.append(cyclic(word))
    rows=positive_rows(a,b,permutation)
    assert sorted(native_words)==sorted(cyclic(tuple(reversed(w))) for w in rows for _ in range(2))
    native=incidence_group(rotation,red,blue)
    reduced=presentation(n,[[(i,1) for i in w] for w in rows])
    assert reduced.abelianisation()==native.abelianisation()
    reduced.simplify()
    native.simplify()
    assert (reduced.countGenerators()==0)==(native.countGenerators()==0)


def sparse_clock(permutation,columns,keep):
    n=len(permutation)
    vertices=[[] for _ in range(2*n)]
    edges=[]
    partners=[]
    slots=[]
    expected=[]
    for h,col in enumerate(columns):
        t=compose(inverse(permutation),col)
        for orbit in orbit_sets((t,)):
            if not keep(h,orbit):
                continue
            expected.append(orbit)
            first=len(edges)
            for i in orbit:
                pair=len(edges)
                left,right=2*pair,2*pair+1
                slots.extend((i,n+permutation[i]))
                vertices[i].append((h,left))
                vertices[n+permutation[i]].append((h,right))
                partners.extend((right,left))
                edges.append(pair)
            for step in range(len(orbit)):
                edges[first+step]=first+(step+1)%len(orbit)

    rotation=[None]*len(slots)
    blue=[None]*len(slots)
    for i,ports in enumerate(vertices):
        order=[address for _,address in sorted(ports,reverse=(i>=n))]
        assert order
        for j,k in zip(order,order[1:]+order[:1]):
            rotation[j]=k
    for i,j in enumerate(edges):
        left,right=2*i,2*j+1
        blue[left],blue[right]=right,left
    return tuple(rotation),tuple(blue),tuple(partners),slots,expected


def sparse_test(permutation,columns,keep):
    a,b,h,slots,selected=sparse_clock(permutation,columns,keep)
    assert planar_blue(a,b)
    rows=positive_rows(a,b,h)
    t=compose(h,b)
    read=[]
    for orbit in orbit_sets((t,)):
        if orbit[0]%2==0:
            read.append(cyclic(tuple(slots[x] for x in orbit)))
    assert sorted(read)==sorted(cyclic(row) for row in selected)
    if len(rows)<100:
        original=presentation(len(a),[[(i,1) for i in row] for row in rows])
        expected=presentation(len(permutation),[[(i,1) for i in row] for row in selected])
        assert expected.abelianisation()==original.abelianisation()
        original.simplify()
        expected.simplify()
        assert (expected.countGenerators()==0)==(original.countGenerators()==0)


if __name__=='__main__':
    random=Random(4321)
    count=0
    for n in range(1,8):
        samples=(((a,b,h) for a in permutations(range(n)) for b in permutations(range(n))
                  for h in permutations(range(n))) if n<=3 else
                 (tuple(tuple(random.sample(range(n),n)) for _ in range(3)) for _ in range(70)))
        for a,b,h in samples:
            if planar_blue(a,b):
                theta_test(a,b,h)
                count+=1
    print('positive theta charts',count)
    count=0
    for n in range(2,16):
        forward=[tuple(list(range(1,j))+[0]+list(range(j,n))) for j in range(1,n+1)]
        # The two geodesics to the numerical n-cycle use unrelated nested partitions.
        backward=[tuple(list(range(i))+list(range(i+1,n))+[i]) for i in range(1,n-1)]
        columns=forward+backward
        for _ in range(10):
            partner=tuple(random.sample(range(n),n))
            sparse_test(partner,columns,lambda lev,orb: lev in (0,n-1) or random.random()<0.25)
            count+=1
    print('incomplete comparison clocks',count)
