"""Calculate all four residues before collapsing the periodic anchor."""

from itertools import combinations, permutations, product
from random import Random

from verify_periodic_two_word_exchange import registers
from verify_wheel_registration_counts import compose, cycles, inverse


def partition(rows):
    n = len(rows[0])
    parent = list(range(n))

    def root(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for row in rows:
        for i, j in enumerate(row):
            parent[root(i)] = root(j)
    return [root(i) for i in range(n)]


def four_rows(d, a, step, lam, sigma):
    m = d*len(lam)
    sites = range(m)
    k = [i*d+(j+1)%d for i in range(len(lam)) for j in range(d)]
    z = []
    for i,j in product(range(len(lam)),range(d)):
        phase = (j+step) % d
        z.append((lam[i] if phase < a else sigma[i])*d + phase)
    target = []
    for i in range(len(lam)):
        for phase in (0,a):
            here = i*d+phase
            block = [here]
            here = z[here]
            while here % d not in (0,a):
                block.append(here)
                here=z[here]
            target.append(block)
    rotation = list(sites)
    for block in target:
        for u,v in zip(block,block[1:]+block[:1]):
            rotation[u]=v
    f = z+[m+j for j in inverse(rotation)]
    mu = list(sites)
    for i in range(len(lam)):
        h=i*d
        mu[h],mu[h+a]=h+a,h
    aa = [m+j for j in mu]+list(sites)
    ss = [m+j for j in k]+list(inverse(k))
    cc = compose(f,aa)
    bb = compose(inverse(aa),ss)
    return tuple(range(2*m)),inverse(aa),inverse(cc),bb


def sheet_group(lam, sigma, orbit, words):
    from regina import engine as regina

    rels=[list(word) for word in words]
    reached={orbit[0]}
    while len(reached)<len(set(orbit)):
        label,u,v=next((k*len(lam)+i,orbit[i],orbit[row[i]])
                       for k,row in enumerate((lam,sigma)) for i in range(len(lam))
                       if (orbit[i] in reached)!=(orbit[row[i]] in reached))
        reached.update((u,v))
        rels.append([label])
    g=regina.GroupPresentation(2*len(lam))
    for word in rels:
        r=regina.GroupExpression()
        for letter in word:
            r.addTermLast(letter,1)
        g.addRelation(r)
    return g


def native_homology(rows, lam, sigma, orbit, words):
    from regina import engine as regina

    table=regina.Triangulation3()
    cells=table.newTetrahedra(2*len(rows[0]))
    for col,row in enumerate(rows):
        for i,j in enumerate(row):
            cells[i].join(col,cells[len(row)+j],regina.Perm4())
    g=sheet_group(lam,sigma,orbit,words)
    g.simplify()
    assert table.homology()==g.abelianisation()
    if not g.countGenerators():
        assert table.isClosed() and table.isSphere()
    return table.isClosed()


def verify(d,a,step,lam,sigma,checked):
    n=len(lam)
    if len(set(partition((lam,sigma))))>1:
        return
    (p,q),words=registers(d,a,step,lam,sigma)
    outer=partition((p,q))
    k=len(set(outer))
    t=len(cycles(compose(q,p)))
    u=compose(sigma,inverse(lam))
    pp=compose(inverse(u),compose(p,u))
    if (d,a,step)==(9,4,2):
        x=compose(inverse(sigma),compose(p,sigma))
        face_transport=compose(x,p)
        assert compose(q,pp)==compose(face_transport,compose(compose(q,p),inverse(face_transport)))
    new_orbits=partition((q,pp))
    b=len(set(new_orbits))
    assert sorted(map(len,cycles(compose(q,p))))==sorted(map(len,cycles(compose(q,pp))))
    m=d*n
    cpq=len(cycles(p))+len(cycles(q))
    defect=n+2*k-t-cpq
    rows=four_rows(d,a,step,lam,sigma)
    delta={(i,j):compose(inverse(rows[j]),rows[i]) for i,j in combinations(range(4),2)}
    pairs={ij:len(cycles(value)) for ij,value in delta.items()}
    assert list(pairs.values())==[m-n,m-2*n+cpq,3*n,2*n+t,m,m-2*n+t]
    terms=[]
    for triple in combinations(range(4),3):
        rot=[delta[ij] for ij in combinations(triple,2)]
        comps=len(set(partition(rot)))
        chi=sum(len(cycles(v)) for v in rot)-2*m
        terms.append((comps,2*comps-chi))
    assert terms==[(k,defect),(n,0),(b,2*(b-k)+defect),(t,0)]
    rotations=[delta[ij] for ij in ((0,2),(0,3),(2,3))]
    orbit023=partition(rotations)
    for label in set(new_orbits):
        small={i for i in range(n) if new_orbits[i]==label}
        tag=orbit023[d*min(small)]
        large={i for i,v in enumerate(orbit023) if v==tag}
        assert len(large)==2*d*len(small)
        actual=sum(c[0] in large for r in rotations for c in cycles(r))-len(large)
        expected=sum(c[0] in small for r in (q,pp,compose(q,pp)) for c in cycles(r))-len(small)
        assert actual==expected
    kind=(k>1,t>k,b>k,defect>0)
    checked[kind]=checked.get(kind,0)+1
    if not defect and checked[kind]<=2:
        assert native_homology(rows,lam,sigma,outer,words)==(k==b)


def check_central_lifts(rng):
    checked=0
    positive_genus=0
    for j in (5,7,10,12,15):
        def factor(order):
            labels=rng.sample(range(j),j)
            row=list(range(j))
            for start in range(0,j-order+1,order):
                block=labels[start:start+order]
                for x,y in zip(block,block[1:]+block[:1]):
                    row[x]=y
            return row

        for _ in range(5):
            ell,vee=factor(2),factor(5)
            if len(set(partition((ell,vee))))>1:
                continue
            v=inverse(compose(vee,vee))
            genus2=j+2-len(cycles(ell))-len(cycles(v))-len(cycles(compose(v,ell)))
            for h in (1,3):
                def lift(row,order):
                    shift=[None]*j
                    for group in cycles(row):
                        if len(group)==1:
                            shift[group[0]]=pow(order,-1,h)
                        else:
                            for x in group[:-1]:
                                shift[x]=rng.randrange(h)
                            shift[group[-1]]=(1-sum(shift[x] for x in group[:-1]))%h
                    return tuple(row[x]*h+(t+shift[x])%h for x in range(j) for t in range(h))

                lam,big_v=lift(ell,2),lift(vee,5)
                sigma=inverse(compose(big_v,big_v))
                (p,q),words=registers(9,4,2,lam,sigma)
                assert compose(q,p)==tuple(range(h*j))
                assert len(set(partition((lam,sigma))))==1
                assert sheet_group(lam,sigma,partition((p,q)),words).abelianisation().rank()>=genus2
                checked+=1
                positive_genus+=(genus2>0)
    assert checked and positive_genus
    return checked,positive_genus


def main():
    rng=Random(53489)
    checked={}
    for n in range(1,8):
        perms=list(permutations(range(n))) if n<=4 else None
        pairs=product(perms,repeat=2) if perms else (
            (tuple(rng.sample(range(n),n)),tuple(rng.sample(range(n),n))) for _ in range(125))
        for lam,sigma in pairs:
            for d,a,step in ((9,4,2),(5,2,1),(5,2,3)):
                verify(d,a,step,lam,sigma,checked)
    central,positive=check_central_lifts(rng)
    print(f'{sum(checked.values())} transitive periodic arrays; '
          f'{sum(v for (multi,faces,singular,old),v in checked.items() if multi)} with multiple anchor components; '
          f'{sum(v for (multi,faces,singular,old),v in checked.items() if singular and not old)} with just the last residue singular; '
          f'{central} central lifts, {positive} with a positive-genus surface quotient.')


if __name__=='__main__':
    main()
