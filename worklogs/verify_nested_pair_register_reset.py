from collections import defaultdict
import regina as R


def ring(m):
    t=R.Triangulation3()
    for _ in range(2*m):
        t.newTetrahedron()
    for i in range(m):
        for j in (0,1):
            t.tetrahedron(2*i).join(j,t.tetrahedron(2*i+1),R.Perm4())
        for j in (2,3):
            t.tetrahedron(2*i+1).join(j,t.tetrahedron((2*i+2)%(2*m)),R.Perm4())
    assert t.isSphere()
    return t


def point(t,i,pos):
    return t.tetrahedron(i).vertex(pos).index()


def ed(t,i,a,b):
    return t.tetrahedron(i).edge(R.Edge3.edgeNumber[a][b])


def mate(t,slot):
    i,f=slot; s=t.tetrahedron(i)
    return s.adjacentTetrahedron(f).index(),s.adjacentGluing(f)[f]


def frame(t,slot):
    return [point(t,slot[0],j) for j in range(4)]


def attach(t,s,v,perm):
    i,f=s; j,g=v
    t.tetrahedron(i).join(f,t.tetrahedron(j),R.Perm4(*perm))


def faces(t,axis,target):
    hits={}
    for emb in axis.embeddings():
        i=emb.simplex().index()
        a,b,c,f=[emb.vertices()[j] for j in range(4)]
        if point(t,i,c)==target:
            hits[t.tetrahedron(i).triangle(f).index()]=(i,f,(a,b,c))
    return list(hits.values())


def getface(t,ref,who):
    i,u,v=ref; axis=ed(t,i,u,v)
    items=faces(t,axis,point(t,*who))
    assert len(items)==1,(ref,who,len(items))
    i,f,abc=items[0]
    if point(t,i,abc[0])!=point(t,ref[0],u):
        abc=(abc[1],abc[0],abc[2])
    return i,f,abc


def split(t,ports,who):
    oriented=[]
    for p in ports:
        i,f,abc=getface(t,p,who)
        orient=(*abc,f)
        m=mate(t,(i,f))
        g=t.tetrahedron(i).adjacentGluing(f)
        oriented.append([((i,f),orient),(m,tuple(g[j] for j in orient))])
    for k in (0,1):
        i,f=oriented[k][0][0]
        t.tetrahedron(i).unjoin(f)
    assert t.isBall()
    donors=sorted({point(t,o[0],fr[2]) for group in oriented for o,fr in group})
    assert len(donors)==2
    new={}
    for k, group in enumerate(oriented):
        for (i,f), abc in group:
            bank=donors.index(point(t,i,abc[2]))
            j=t.size();t.newTetrahedron()
            # Classes are K,Z,old split hub, new opposite receipt.
            new[k,bank]=j
    for k,group in enumerate(oriented):
        for (i,f),fr in group:
            bank=donors.index(point(t,i,fr[2]))
            j=new[k,bank]
            attach(t,(j,3),(i,f),fr)
    for k in (0,1):
        attach(t,(new[k,0],2),(new[k,1],2),range(4))
    for b in (0,1):
        for f in (0,1):
            attach(t,(new[0,b],f),(new[1,b],f),range(4))
    assert t.isSphere()
    return (new[0,0],3),[(new[0,b],2) for b in (0,1)],new


def hub_at(t,port,possible):
    i,a,b=port; axis=ed(t,i,a,b)
    ok=[ref for ref in possible if faces(t,axis,point(t,*ref))]
    assert len(ok)==1,(port,possible,len(ok))
    return ok[0]


def transfer(t,port,a,b):
    cuts=[]
    for who in (a,b):
        i,f,abc=getface(t,port,who)
        m=mate(t,(i,f)); g=t.tetrahedron(i).adjacentGluing(f)
        order=(*abc,f)
        cuts.append([((i,f),order),(m,tuple(g[j] for j in order))])
    for group in cuts:
        i,f=group[0][0];t.tetrahedron(i).unjoin(f)
    for group in cuts:
        group.sort(key=lambda one:ed(t,one[0][0],*one[1][:2]).index())
    for (s,aa),(r,bb) in zip(*cuts):
        assert ed(t,s[0],*aa[:2])==ed(t,r[0],*bb[:2])
        align=dict(zip(aa,bb))
        attach(t,s,r,[align[k] for k in range(4)])
    assert t.isSphere()


def rails(t,port,who):
    i,f,(a,b,c)=getface(t,port,who)
    return ed(t,i,a,c).index(),ed(t,i,b,c).index()


def new_pair(t,axis,one,two):
    cuts=[]
    valid={}
    for n,emb in enumerate(axis.embeddings()):
        valid[emb.simplex().triangle(emb.vertices()[3]).index()]=n
    for who in (one,two):
        ((i,f,abc),)=faces(t,axis,point(t,*who))
        cuts.append(valid[t.tetrahedron(i).triangle(f).index()])
    n=t.size()
    assert t.zeroTwoMove(axis,*cuts)
    assert t.isSphere()
    targets={point(t,*one),point(t,*two)}
    tet=t.tetrahedron(n); loc=[i for i in range(4) if tet.vertex(i).index() in targets]
    assert len(loc)==2
    return n,*loc


def word(t,allslots,u):
    def chart(p):
        i,f,(a,b,c)=getface(t,p,u)
        return ed(t,i,a,c).index(),t.tetrahedron(i).triangle(f).index()
    pairs={key:chart(p) for key,p in allslots.items()}
    axes={r for r,face in pairs.values()}
    if len(axes)!=1:
        return {'split':pairs}
    axis=t.edge(axes.pop())
    tab={face:k for k,(r,face) in pairs.items()}
    assert len(tab)==len(allslots)
    return [tab[face] for e in axis.embeddings() if (face:=e.simplex().triangle(e.vertices()[3]).index()) in tab]


def probe(n,requests):
    names=[v+str(i) for i in range(n) for v in ('s','p','t','e')]
    names += ['a'+str(i) for i in reversed(range(n))]
    names += ['L'+str(i) for i in range(n)]
    names += ['c'+str(i) for i in range(n)] + ['R'+str(i) for i in range(n)]
    t=ring(len(names))
    # Kz_s is the edge of cells 2i+1, 2i+2.
    ports={name:(2*i+1,0,1) for i,name in enumerate(names)}
    active_u,active_b=(0,2),(0,3)
    def get(z):return ports[z]
    unspent=dict(ports)
    record=[]
    for i,(l,r) in enumerate(requests):
        tag=str(i)
        d0,p1,p2,d2=[get(s+tag) for s in ('s','p','t','e')]
        a,c=get('a'+tag),get('c'+tag)
        q1,q2=get('R'+str(r)),get('L'+str(l))
        w1,branches,_=split(t,[p1,q1],active_u)
        uin=hub_at(t,p2,branches)
        if point(t,*uin)!=point(t,*hub_at(t,q2,branches)):
            return dict(completed=len(record),blocked=(i,l,r),reason='second chord leaves first donor')
        uout=next(b for b in branches if point(t,*b)!=point(t,*uin))
        w2,branches,_=split(t,[p2,q2],uin)
        umid=hub_at(t,c,branches)
        uinner=next(b for b in branches if point(t,*b)!=point(t,*umid))
        axis=t.edge(rails(t,c,umid)[0])
        receipt=new_pair(t,axis,w1,w2)
        v,banks,_=split(t,[d0,d2],active_b)
        active_b=hub_at(t,a,banks)
        transfer(t,d0,v,uout)
        transfer(t,d2,v,uinner)
        v2,banks,_=split(t,[a,c],active_b)
        if i+1<n:
            active_b=hub_at(t,get('s'+str(i+1)),banks)
            assert point(t,*active_b)==point(t,*hub_at(t,get('a'+str(i+1)),banks))
            assert point(t,*active_b)==point(t,*hub_at(t,get('c'+str(i+1)),banks))
        transfer(t,a,v2,v)
        transfer(t,c,v2,umid)
        active_u=v2
        for key in ['s'+tag,'p'+tag,'t'+tag,'e'+tag,'a'+tag,'c'+tag,'L'+str(l),'R'+str(r)]:
            del unspent[key]
        available=word(t,unspent,active_u)
        print('remaining',i,available)
        assert len({rails(t,z,active_u) for z in unspent.values()})<=1
        record.append((q1,q2,w1,w2,receipt))
        for u,v,x,y,p in record:
            getface(t,u,x);getface(t,v,y)
            assert {point(t,p[0],j) for j in p[1:]}=={point(t,*x),point(t,*y)}
    return dict(completed=len(record),blocked=None,tetrahedra=t.size())


if __name__=='__main__':
    outcome=probe(4,[(1,2),(2,1),(0,3),(3,0)])
    assert outcome['completed']==1 and outcome['blocked']==(1,2,1)
    print(outcome)
