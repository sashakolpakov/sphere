"""Read modular maps after cotree deletion and verify their native free groups."""
from random import Random

from verify_cubic_prism_sphere_actions import four_row_group
from verify_removed_exceptional_cycle import orbit_sets
from verify_ternary_square_triangle_test import compose, inverse


def sample(v,rng):
    m=3*v+1
    pi=tuple(3*(i//3)+(i+1)%3 if i<3*v else i for i in range(m))
    order=list(range(m))
    while True:
        rng.shuffle(order)
        s=[None]*m
        for i,j in zip(order[::2],order[1::2]):
            s[i],s[j]=j,i
        f=compose(s,inverse(pi))
        if len(orbit_sets((f,)))==1:
            return pi,tuple(s),f


def cotree(pi,s,rng):
    vertex={i:k for k,cycle in enumerate(orbit_sets((pi,))) for i in cycle}
    union=list(range(1+max(vertex.values())))
    def root(a):
        while union[a]!=a:
            a=union[a]
        return a
    edges=[i for i,j in enumerate(s) if i<j]
    rng.shuffle(edges)
    outside=set()
    for i in edges:
        a,b=root(vertex[i]),root(vertex[s[i]])
        if a==b:
            outside.add(i)
        else:
            union[a]=b
    incidences={}
    for e in outside:
        for i in (e,s[e]):
            incidences.setdefault(vertex[i],[]).append(i)
    unused=set(outside)
    result=[]
    for start in sorted(incidences,key=lambda w:len(incidences[w])):
        w=start
        while True:
            i=next((i for i in incidences[w] if min(i,s[i]) in unused),None)
            if i is None:
                break
            unused.remove(min(i,s[i]))
            result.append(i)
            w=vertex[s[i]]
    assert not unused
    assert len({vertex[i] for i in result})==len(result)
    return result


def ladder(pi,s,f):
    m=len(pi)
    vertices={(side,row,i):{} for side in 'LR' for row in 'UV' for i in range(m)}
    b=[]
    address=[]
    def edge(first,second,kind):
        j=len(b)
        b.extend((j+1,j))
        vertices[first][kind],vertices[second][kind]=j,j+1
        address.extend(((*first,kind),(*second,kind)))
    for i in range(m):
        for row in 'UV':
            edge(('L',row,i),('R',row,i),'I')
            edge(('L',row,i),('R',row,f[i]),'S')
        edge(('L','U',i),('R','V',i),'C')
    a=[None]*len(b)
    h=[None]*len(b)
    for (side,row,i),slots in vertices.items():
        order='ISC' if (side,row) in (('L','U'),('R','V')) else 'IS'
        for x,y in zip(order,order[1:]+order[:1]):
            a[slots[x]]=slots[y]
    inverse_pi=inverse(pi)
    for i in range(m):
        for row,other,j in (('U','V',pi[i]),('V','U',inverse_pi[i])):
            ordinary='ISC' if row=='U' else 'IS'
            paired=('SIC' if pi[i]==i else 'ICS') if row=='U' else 'IS'
            for x,y in zip(ordinary,paired):
                u=vertices['L',row,i][x]
                v=vertices['R',other,j][y]
                h[u],h[v]=v,u
    return tuple(a),tuple(b),tuple(h),address


def cut(pi,s,f,S):
    a,b,h,address=ladder(pi,s,f)
    omitted={pi[i] for i in S}
    keep=set(range(len(a)))
    for orbit in orbit_sets((compose(h,b),)):
        if address[orbit[0]][0]=='R':
            continue
        if any(row=='U' and typ=='S' and j in omitted
               for _,row,j,typ in (address[x] for x in orbit)):
            keep.difference_update(orbit)
            keep.difference_update(h[x] for x in orbit)
    roster=sorted(keep)
    labels={v:i for i,v in enumerate(roster)}
    def restrict(perm):
        result=[]
        for x in roster:
            y=perm[x]
            while y not in keep:
                y=perm[y]
            result.append(labels[y])
        return tuple(result)
    return *map(restrict,(a,b,h)),[address[x] for x in roster]


def verify_recovery(pi,s,f,S,table):
    a,b,h,addresses=table
    m=len(pi)
    inverse_h={x:addresses[h[i]] for i,x in enumerate(addresses)}
    # Use the old U labels as arbitrary names; V labels here are local chart names.
    partner={}
    cross={}
    rail={'U':{},'V':{}}
    for i,src in enumerate(addresses):
        side,row,index,kind=src
        if side!='L':
            continue
        if row=='U':
            partner[index]=inverse_h[src][2]
        dst=addresses[b[i]]
        if kind=='C':
            cross[dst[2]]=index
        elif kind=='S':
            rail[row][index]=dst[2]
    found={i:cross[j] for i,j in partner.items() if j in cross}
    for i in set(range(m)).difference(found):
        j=next(j for j in found if found[j]==i)
        found[i]=next(k for k in found if found[k]==j)
    assert tuple(found[i] for i in range(m))==pi
    for i in range(m):
        cross[partner[i]]=found[i]
    assert len(cross)==m
    for i,j in rail['V'].items():
        u,v=cross[i],cross[j]
        assert rail['U'].get(u,v)==v
        rail['U'][u]=v
    assert tuple(rail['U'][i] for i in range(m))==f


def link_genera(a,b):
    parts=orbit_sets((a,b))
    owner={j:i for i,part in enumerate(parts) for j in part}
    twice=[len(part)+2 for part in parts]
    for g in (a,b,compose(inverse(a),b)):
        for orbit in orbit_sets((g,)):
            twice[owner[orbit[0]]]-=1
    return sorted(k//2 for k in twice)


if __name__=='__main__':
    rng=Random(86771)
    checks=0
    for v in (3,7,11,19,39,79):
        for _ in range(6):
            pi,s,f=sample(v,rng)
            S=cotree(pi,s,rng)
            for opened in ([],S):
                table=cut(pi,s,f,opened)
                a,b,h,_=table
                verify_recovery(pi,s,f,opened,table)
                assert link_genera(a,b)==[0]
                assert link_genera(compose(inverse(a),b),compose(inverse(a),h))==[len(opened)]
                if v<=11:
                    group=four_row_group((tuple(range(len(a))),a,b,h))
                    group.simplify()
                    assert (group.countGenerators(),group.countRelations())==(len(S),0)
                checks+=1
    print('verified closed and open marked modular ladders',checks)
