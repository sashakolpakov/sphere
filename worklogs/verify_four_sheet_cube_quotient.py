"""Check induction from the four-sheet cube chart and its group presentation."""
from regina import engine as regina
from verify_klein_tetrahedral_amalgam import cube_table, one_word
from verify_removed_exceptional_cycle import orbit_sets
from verify_ternary_square_triangle_test import compose, inverse, presentation

BASE = ((1,0,3,2), (0,1,3,2), (0,3,1,2))


def induce(r,p,q):
    d=len(r)
    identity=tuple(range(d))
    rows=[(identity,)*4, (p,p,q,q), (r,identity,inverse(r),r)]
    return tuple(tuple(d*b[s]+j for s,arrows in enumerate(row) for j in arrows)
                 for b,row in zip(BASE,rows))


def quotient_coordinates(u,v,x):
    projection = {0:0}
    queue = [0]
    for i in queue:
        for g,b in zip((u,v,x),BASE):
            j,target = g[i],b[projection[i]]
            if j not in projection:
                queue.append(j)
                projection[j] = target
            assert projection[j] == target
    assert len(queue)==len(u)
    fibre = [i for i in range(len(u)) if projection[i]==0]
    lookup = {i:j for j,i in enumerate(fibre)}
    third = [x[u[i]] for i in fibre]
    third_id = {i:j for j,i in enumerate(third)}
    r = tuple(lookup[x[i]] for i in fibre)
    p = tuple(lookup[v[i]] for i in fibre)
    q = tuple(third_id[u[v[i]]] for i in third)
    sections = [fibre,[u[i] for i in fibre],[u[i] for i in third],third]
    names = sum(sections,[])
    for g,lift in zip((u,v,x),induce(r,p,q)):
        assert all(g[names[i]]==names[j] for i,j in enumerate(lift))
    return r,p,q


def owners(parts):
    return {i:j for j,part in enumerate(parts) for i in part}


def plane(r,s):
    return sum(len(orbit_sets((g,))) for g in (r,s,compose(s,r)))==len(r)+2*len(orbit_sets((r,s)))


def graph_labels(edges,n):
    parents=list(range(n))
    def root(i):
        while parents[i]!=i:
            i=parents[i]
        return i
    labels=[]
    count=0
    for i,j in edges:
        a,b=root(i),root(j)
        if a==b:
            count+=1
            labels.append(count)
        else:
            parents[a]=b
            labels.append(0)
    assert len({root(i) for i in range(n)})==1
    return labels,count


def incidence_group(r,p,q):
    assert plane(r,p) and plane(r,q)
    red,blue = orbit_sets((r,p)),orbit_sets((r,q))
    red_id,blue_id = owners(red),owners(blue)
    triples=orbit_sets((r,))
    triple=owners(triples)
    edges=[(red_id[c[0]],len(red)+blue_id[c[0]]) for c in triples]
    labels,count=graph_labels(edges,len(red)+len(blue))
    last=compose(p,compose(inverse(r),q))
    rows=[]
    for orbit in orbit_sets((last,)):
        row=[]
        for i in orbit:
            for j,sign in ((i,1),(q[i],-1)):
                label=labels[triple[j]]
                if label:
                    row.append((label-1,sign))
        rows.append(row)
    return presentation(count,rows)


def triangles(n):
    return tuple(3*(i//3)+(i+1)%3 for i in range(3*n))


def matchings(sites):
    if not sites:
        yield {}
        return
    a,*rest=sites
    for j,b in enumerate(rest):
        for pairs in matchings(rest[:j]+rest[j+1:]):
            yield {a:b,b:a,**pairs}


def matching_perm(pairs,n):
    return tuple(pairs.get(i,i) for i in range(n))


if __name__=='__main__':
    for t in (regina.Example3.threeSphere(),regina.Example3.lens(5,2),
              regina.Example3.s2xs1(),regina.Example3.poincare()):
        r,p,q=quotient_coordinates(*cube_table(t))
        assert all(len(c)==3 for c in orbit_sets((compose(q,r),)))
        assert all(len(c)==2 for c in orbit_sets((compose(p,compose(inverse(r),q)),)))
        g=incidence_group(r,p,q)
        g.simplify()
        assert g.abelianisation()==t.homology()
        assert (g.countGenerators()==0)==t.isSphere()
        print(t.isoSig(),len(r),g.abelianisation(),flush=True)
    r=triangles(2)
    ms=[matching_perm(m,len(r)) for m in matchings(list(range(len(r))))]
    checked=0
    for p in ms:
        for q in ms:
            if len(orbit_sets((r,p,q)))==1 and plane(r,p) and plane(r,q):
                g=incidence_group(r,p,q)
                g.simplify()
                h=one_word(*induce(r,p,q))
                assert g.abelianisation()==h.abelianisation()
                assert (g.countGenerators()==0)==(h.countGenerators()==0)
                checked+=1
    print('paired planar six-sheet inputs',checked)
