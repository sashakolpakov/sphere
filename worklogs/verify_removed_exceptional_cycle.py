"""Remove and restore the common cycle in a fixed-square permutation table."""

from collections import Counter
from itertools import permutations
from random import Random

from count_fixed_square_sphere_tables import trivial_square_group
from verify_triangular_partition_sphere_transfer import partition, planar_connected


def orbit_sets(generators):
    n=len(generators[0])
    unseen=set(range(n))
    result=[]
    while unseen:
        root=min(unseen)
        pending=[root]
        unseen.remove(root)
        for x in pending:
            for perm in generators:
                y=perm[x]
                if y in unseen:
                    unseen.remove(y)
                    pending.append(y)
        result.append(tuple(pending))
    return result


def constellations(c,matching,ports):
    """Test each cut chart and trace the unique exposed face at each piece."""
    face=tuple(c[matching[x]] for x in range(len(c)))
    face_cycles=orbit_sets([face])
    owner={d:i for i,cycle in enumerate(face_cycles) for d in cycle}
    cut=orbit_sets([c,matching])
    vertex=partition(c)
    mlabel=partition(matching)
    for fragment in cut:
        exposed=set(fragment)&set(ports)
        if not exposed or len({owner[x] for x in exposed})!=1:
            return None
        euler=sum(len({labels[x] for x in fragment}) for labels in (vertex,mlabel,owner))-len(fragment)
        if euler!=2:
            return None
    index={v:i for i,v in enumerate(ports)}
    trace=[]
    for v in ports:
        x=face[v]
        while x not in index:
            x=face[x]
        trace.append(index[x])
    return tuple(trace)


def deletion_test(c):
    n=len(c)
    a,b=tuple(i^1 for i in range(n)),tuple(i^3 for i in range(n))
    ports=tuple(x for x in range(n) if c[x]==x)
    if not ports:
        return None
    ra,rb=(constellations(c,m,ports) for m in (a,b))
    if ra is None or rb is None:
        return None
    ai={v:i for i,v in enumerate(ra)}
    face=tuple(ai[rb[x]] for x in range(len(ports)))
    components=orbit_sets([ra,rb])
    euler=len(orbit_sets([ra]))+len(orbit_sets([rb]))+len(orbit_sets([face]))-len(ports)
    return components if euler==2*len(components) else None


def completions(c):
    ports=[x for x in range(len(c)) if c[x]==x]
    a,b=tuple(i^1 for i in range(len(c))),tuple(i^3 for i in range(len(c)))
    for tail in permutations(ports[1:]):
        order=(ports[0],*tail)
        restored=list(c)
        for x,y in zip(order,order[1:]+order[:1]):
            restored[x]=y
        if planar_connected(a,tuple(restored)) and planar_connected(b,tuple(restored)):
            yield tuple(restored)


def check_factorization(c,components):
    """Check that trivial group forces whole squares inside the proposed pieces."""
    n=len(c)
    ports=tuple(x for x in range(n) if c[x]==x)
    parts=tuple(-1 if x in ports else partition(c)[x] for x in range(n))
    trivial=trivial_square_group(parts)
    if not trivial:
        return False
    side=[]
    for offset in (1,3):
        cut=orbit_sets([c,tuple(x^offset for x in range(n))])
        fragments={x:i for i,piece in enumerate(cut) for x in piece}
        which={fragments[ports[j]]:g for g,piece in enumerate(components) for j in piece}
        side.append(tuple(which[fragments[x]] for x in range(n)))
    assert side[0]==side[1]
    for start in range(0,n,4):
        assert len(set(side[0][start:start+4]))==1
    for g in range(len(components)):
        sites=[x for x in range(n) if side[0][x]==g]
        inv={v:i for i,v in enumerate(sites)}
        part=tuple(inv[c[v]] for v in sites)
        assert len(deletion_test(part))==1
        assert trivial_square_group(tuple(parts[v] for v in sites))
    return True


def promote(c):
    pairs=[(x,y) for x,y in enumerate(c) if x<y and c[y]==x]
    result=list(c)
    for x,y in pairs:
        f=len(result)
        result[y]=f
        result.extend((x,f+2,f+3,f+1))
    return tuple(result)


def check(c,stats):
    result=deletion_test(c)
    records=list(completions(c))
    assert bool(result)==bool(records),(c,result,records)
    stats['cut tables']+=1
    if result:
        ternary=promote(c)
        assert all(ternary[ternary[ternary[x]]]==x for x in range(len(ternary)))
        assert deletion_test(ternary)==result
        ports=tuple(x for x in range(len(c)) if c[x]==x)
        for m in (1,3):
            old=constellations(c,tuple(x^m for x in range(len(c))),ports)
            new=constellations(ternary,tuple(x^m for x in range(len(ternary))),ports)
            assert old==new
        stats['extendible']+=1
        stats['compatible root orders']+=len(records)
        if check_factorization(c,result):
            stats['trivial group']+=1
            if len(result)>1:
                stats['trivial and split']+=1


if __name__=='__main__':
    for n in (4,8):
        stats=Counter()
        for c in permutations(range(n)):
            sizes=Counter(partition(c)).values()
            if 1 in sizes and max(sizes)<=3:
                check(c,stats)
        print(n//4,dict(stats),flush=True)
    rng=Random(123)
    stats=Counter()
    while stats['cut tables']<300:
        c=list(range(12))
        rng.shuffle(c)
        c=tuple(c)
        sizes=Counter(partition(c)).values()
        if 1 in sizes and max(sizes)<=3 and sum(c[i]==i for i in range(12))<=7:
            check(c,stats)
    print('3 sampled',dict(stats))
