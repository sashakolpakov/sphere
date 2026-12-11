"""Use a fresh terminal pole from the opposite material fan for a true height-two exchange."""

from collections import defaultdict,deque
from itertools import pairwise

from verify_active_released_loop_caps import attach_and_register
from verify_folded_rear_meridian_seam import triangulation, refill
from verify_short_middle_meridian_pillow import short_middle
from verify_local_meridian_fan_edits import R,join


def grow(tri,shape,frozen):
    """Expose one new pole on an embedded tree of registered native triangles."""
    te,zi,wi,ui,miss=frozen[shape[0]]
    mate=te.adjacentTetrahedron(miss); gl=te.adjacentGluing(miss)
    labels_right=[None]*4
    for i in range(4): labels_right[gl[i]]=i
    te.unjoin(miss)
    l,r=tri.newTetrahedron(),tri.newTetrahedron()
    caps=[zi,wi,ui,'fresh']
    for i in range(3): join((l,caps,i),(r,caps,i))
    join((l,caps,3),(te,list(range(4)),miss))
    join((r,caps,3),(mate,labels_right,gl[miss]))
    for x,y in shape[1:]:
        te,zi,xi,yi,off=frozen[x,y]
        e=te.edge(R.Edge3.edgeNumber[zi][xi])
        need=te.triangle(off)
        a=b=None
        for emb in e.embeddings():
            for i in (2,3):
                tr=emb.tetrahedron().triangle(emb.vertices()[i])
                if tr==need:b=emb,i
                if {tr.vertex(j).index() for j in range(3)}=={te.vertex(zi).index(),te.vertex(xi).index(),l.vertex(3).index()}:a=emb,i
        assert a and b and tri.move02(*a,*b)
    return l


def access_chart(n=24,green=12,finish=attach_and_register,*,private_anchor=4,private_tip=5,other_red=None):
    assert n>=12 and 7<green<n-1
    banks=[(1,6)]
    if other_red is not None:
        starts=(other_red,) if isinstance(other_red,int) else tuple(other_red)
        for start in starts:
            assert 7<start and start+6<n and green not in range(start,start+7)
            assert all(start>b+1 or start+6<a for a,b in banks)
            banks.append((start,start+5))
    swept={i for pair in banks for i in pair}
    f,z,w='front','maintained','rear'
    labels=[]; rows={}
    for i in range(n):
        j=(i+1)%n
        for name,cell in (('front',[f,z,i,j]),('rear',[z,w,i,j]),('mount',['mount',w,i,j])):
            rows[name,i]=len(labels);labels.append(cell)
        if i in swept:
            s=('sweep',i)
            labels.extend([['mount',s,i,j],['mount',s,i,'bottom'],['mount',s,j,'bottom']])
        else: labels.append(['mount',i,j,'bottom'])
    tri,ports=triangulation(labels)
    refs={v:(j,k) for j,cell in enumerate(labels) for k,v in enumerate(cell)}
    def vertex(v):
        t,k=refs[v]
        return tri.tetrahedron(t).vertex(k).index()
    def side(s,t,u,v):
        cell=labels[s];te=tri.tetrahedron(s)
        assert set((t,u,v))<=set(cell)
        return te,cell.index(t),cell.index(u),cell.index(v),next(k for k in range(4) if cell[k] not in (t,u,v))
    # Rear access through w from a remote green port to a bounded consecutive
    # interval. The interval includes both banks of the old spoke.
    assert 1<=private_anchor<=7 and 2<=private_tip<=6
    shape=[(w,private_anchor),(w,green),
           *((x,x-1) for x in range(private_anchor,1,-1)),
           *((x,x+1) for x in range(private_anchor,7))]
    frozen={}
    for x,y in shape:
        s=rows['rear',y] if x==w else rows['rear',min(x,y)]
        frozen[x,y]=side(s,z,x,y)
    root=grow(tri,shape,frozen)
    t='terminal';refs[t]=(root.index(),3)
    assert tri.isBall()
    for i in range(n):
        for kind in ('front','rear','mount'):
            tri.tetrahedron(rows[kind,i]).setDescription(f'{kind} {i}')
    # Original F-z fan still backs every material side. The sparse z-t
    # second level now backs the prepared interval on precisely its front side.
    for i in range(1,7):
        front=tri.tetrahedron(rows['front',i]); loc=labels[rows['front',i]]
        distal=front.adjacentTetrahedron(loc.index(f))
        ids=[distal.vertex(k).index() for k in range(4)]
        labs=(t,i,i+1,z)
        assert set(ids)==set(map(vertex,labs))
        if i not in (1,6):
            distal.setDescription('material '+' '.join(map(str,(i,*[ids.index(vertex(v)) for v in labs]))))
    zt=[e for e in tri.edges() if {e.vertex(k).index() for k in range(2)}=={vertex(z),vertex(t)}]
    assert len(zt)==1 and zt[0].degree()==2*len(shape)
    # Four physical triangles cut open the height-two sheet.
    wall=[]; values={}
    for name in (f,z,t,green,private_tip):values[name]=vertex(name)
    for tip in (green,private_tip):
        front=tri.tetrahedron(rows['front',tip]); loc=labels[rows['front',tip]]
        fza=front.triangle(loc.index((tip+1)%n))
        zslot=front.edge(R.Edge3.edgeNumber[loc.index(z)][loc.index(tip)])
        targets={}
        for emb in zslot.embeddings():
            for k in (2,3):
                q=emb.tetrahedron().triangle(emb.vertices()[k])
                if {q.vertex(j).index() for j in range(3)}=={values[z],values[t],values[tip]}:
                    targets[q.index()]=q
        assert len(targets)==1,(tip,len(targets))
        for q,role in ((fza,f),(next(iter(targets.values())),t)):
            copies=[]
            for e in q.embeddings():
                tet=e.tetrahedron(); omit=e.vertices()[3]
                lookup={name:k for name,value in values.items() for k in range(4) if tet.vertex(k).index()==value}
                copies.append((tet,omit,lookup))
            assert len(copies)==2
            wall.append((tip,role,copies))
    for _,_,ports_here in wall:
        tet,omit,_=ports_here[0];tet.unjoin(omit)
    t_ids={name:{tet.vertex(look[name]).index() for _,_,cc in wall for tet,_,look in cc if name in look}
           for name in (f,z,t,green,private_tip)}
    assert [len(t_ids[name]) for name in (f,z,t,green,private_tip)]==[2,2,1,1,1],t_ids
    # The two duplicated F-z directions give the two cap rails. Record all
    # interface gluing data before restoring their coned shape.
    frontpair={(tet.vertex(look[f]).index(),tet.vertex(look[z]).index())
                for tip,role,cc in wall if role==f for tet,_,look in cc}
    assert len(frontpair)==2
    (fl,zl),(fr,zr)=frontpair
    tv=t_ids[t].pop();a=t_ids[green].pop();b=t_ids[private_tip].pop()
    chain=(fl,zl,tv,zr,fr)
    face_slots={}
    for tip,role,cc in wall:
        for tet,omit,look in cc:
            lab=[('outside',j) for j in range(4)]
            for key in (tip,z,role):lab[look[key]]=tet.vertex(look[key]).index()
            face_slots[frozenset(lab[:omit]+lab[omit+1:])]=tet,lab,omit
    for u,v in zip(chain,chain[1:]):
        cell=[a,b,u,v];te=tri.newTetrahedron()
        for i in range(4):
            key=frozenset(cell[:i]+cell[i+1:]);port=te,cell,i
            if key in face_slots:join(port,face_slots.pop(key))
            else:face_slots[key]=port
    assert set(face_slots)=={frozenset((a,b,fl)),frozenset((a,b,fr))}
    te.setDescription('green final bank')
    old_red=ports[frozenset((1,2,('sweep',1)))]
    old_red[0].setDescription('archived red '+str(old_red[1].index(1))+' '+str(old_red[1].index(2)))
    assert tri.isBall()
    # Identify each red pair of banks, preserving the unused occurrences by name.
    for a,b in banks:
        left=ports[frozenset((a,a+1,('sweep',a)))];right=ports[frozenset((b,b+1,('sweep',b)))]
        lab=[b+1 if x==a else b if x==a+1 else ('sweep',b) if x==('sweep',a) else x for x in left[1]]
        join((left[0],lab,left[2]),right)
        if a!=1:
            left[0].setDescription(f'pending-red {a} {left[1].index(a)} {left[1].index(a+1)}')
    assert tri.recogniseHandlebody()==len(banks)
    te,labels0,_=old_red
    edge=te.edge(R.Edge3.edgeNumber[labels0.index(1)][labels0.index(2)])
    edge=short_middle(tri,edge,3,genus=len(banks))
    out=[]
    refill(tri,edge,2,check_rear_copies=lambda mesh,fixed:out.extend(finish(mesh,fixed)),genus=len(banks))
    return tuple(out)


def contract(mesh,axis,marks,rows):
    """Trace even marks all of whose old carrier tetrahedra are collapsed."""
    removed={em.tetrahedron().index() for em in axis.embeddings()}
    par=list(range(mesh.countEdges()))
    def find(i):
        while i!=par[i]:
            par[i]=par[par[i]];i=par[i]
        return i
    for emb in axis.embeddings():
        te=emb.tetrahedron()
        p=emb.vertices()
        for k in (2,3):
            a,b=[te.edge(R.Edge3.edgeNumber[p[j]][p[k]]).index() for j in (0,1)]
            par[find(a)]=find(b)
    needed={find(e.index()) for e in marks}; refs={}
    for e in mesh.edges():
        key=find(e.index())
        if key not in needed or key in refs: continue
        for em in e.embeddings():
            if em.tetrahedron().index() not in removed:
                refs[key]=em.tetrahedron(),em.vertices()[0],em.vertices()[1]
                break
    trace=[refs[find(e.index())] for e in marks]
    rows={k:t for k,t in rows.items() if t.index() not in removed}
    assert mesh.collapseEdge(axis)
    return [t.edge(R.Edge3.edgeNumber[a][b]) for t,a,b in trace],rows


def mark_vertices(marks):
    pairs=[{e.vertex(i).index() for i in (0,1)} for e in marks]
    assert all(len(s)==2 for s in pairs) and all(len(a&b)==1 for a,b in pairwise(pairs))
    assert len(set.union(*pairs))==len(pairs)+1
    return [*list(pairs[0]-pairs[1]),*[next(iter(a&b)) for a,b in pairwise(pairs)],*list(pairs[-1]-pairs[-2])]


def path_pillow(tri,w,x,faces):
    before=tri.size()
    old=[]
    for i,face in enumerate(faces):
        names=[w,x[i],x[i+1]]
        on={}
        for em in face.embeddings():
            te=em.tetrahedron();off=em.vertices()[3]
            p=[next(k for k in range(4) if k!=off and te.vertex(k).index()==v) for v in names]+[off]
            sign=te.orientation()*R.Perm4(*p).sign()
            on[sign]=te,R.Perm4(*p)
        assert set(on)=={-1,1}
        old.append(on)
    for on in old:
        te,p=on[1];te.unjoin(p[3])
    pp={(s,i):tri.newTetrahedron() for s in (-1,1) for i in range(len(faces))}
    for i,on in enumerate(old):
        for s,(te,p) in on.items():
            pp[s,i].join(3,te,p)
            if i:
                pp[s,i-1].join(1,pp[s,i],R.Perm4(0,2,1,3))
        pp[-1,i].join(0,pp[1,i],R.Perm4())
    pp[-1,0].join(2,pp[1,0],R.Perm4())
    pp[-1,len(faces)-1].join(1,pp[1,len(faces)-1],R.Perm4())
    assert tri.isValid() and tri.isOrientable() and tri.size()==before+2*len(faces)
    return [pp[1,0].edge(R.Edge3.edgeNumber[1][3]),pp[1,len(faces)-1].edge(R.Edge3.edgeNumber[2][3])]


def detached_chart(n,green,*,detach=path_pillow,initial_parts=None,watch=None,active_start=1,spent=()):
    """Return the closed mesh, named native rows, marked path and reusable slots after detachment."""
    from verify_released_disk_marked_bypass import bypass
    source,disk,fixed,arms=access_chart(n,green) if initial_parts is None else initial_parts
    tri,unified,path,kept=bypass(source,disk,fixed,arms,exit_index=0,rear_pillow=False)
    rows={te.description():tri.tetrahedron(kept[te.index()])
          for te in source.tetrahedra() if te.index() in kept and te.description().startswith(('front ','rear ','mount '))}
    if watch:
        rows.update({label:tri.tetrahedron(kept[i]) for label,i in watch.items()})
    def names():
        row=rows[f'rear {green+1}']
        return row.vertex(0).index(),row.vertex(1).index()
    z,w=names()
    t=next(unified.vertex(k).index() for k in (0,1) if unified.vertex(k).index()!=z)
    def between(a,b):
        return [e for e in tri.edges() if {e.vertex(k).index() for k in (0,1)}=={a,b}]
    wt,=between(w,t)
    assert wt.degree()==6
    marks,rows=contract(tri,wt,[tri.edge(i) for i in path],rows)
    trail=mark_vertices(marks)
    z,w=names()
    rear={te.edge(0).index() for k,te in rows.items() if k.startswith('rear')}
    assert len(rear)==2
    third=[]
    for j in rear:
        third.append({em.tetrahedron().vertex(em.vertices()[k]).index()
                      for em in tri.edge(j).embeddings() for k in (2,3)})
    possible=[x for x in set.intersection(*third)&set(trail) if any(e.degree()==4 for e in between(w,x))]
    assert len(possible)==1
    x=possible[0]
    wp,=[e for e in between(w,x) if e.degree()==4]
    marks,rows=contract(tri,wp,marks,rows)
    trail=mark_vertices(marks)
    z,w=names()
    assert trail.count(w)==1
    place=trail.index(w)-1
    assert 0<=place<len(marks)-1
    rear={te.edge(0).index() for k,te in rows.items() if k.startswith('rear')}
    front={te.edge(0).index() for k,te in rows.items() if k.startswith('front')}
    assert len(rear)==len(front)==1
    prefix=marks[place:place+2]
    surf=tri.vertex(w).buildLink(); incl=tri.vertex(w).buildLinkInclusion()
    radial={};physical={}; face_tab={}; adj=defaultdict(set)
    for q in surf.triangles():
        te=tri.tetrahedron(incl.tetImage(q.index())); p=incl.facetPerm(q.index())
        for i in range(3):
            u=q.vertex(i).index()
            radial[te.edge(R.Edge3.edgeNumber[p[3]][p[i]]).index()]=u
            physical[u]=te.vertex(p[i]).index()
            for j in range(i):
                v=q.vertex(j).index()
                adj[u].add(v);adj[v].add(u)
                face_tab[frozenset((u,v))]=te.triangle(p[3-i-j])
    start,end=[radial[e.index()] for e in prefix]
    no=radial[next(iter(rear))]
    prev={start:None};queue=deque([start])
    while queue and end not in prev:
        here=queue.popleft()
        for v in sorted(adj[here]-{no}-set(prev)):
            queue.append(v);prev[v]=here
    route=[];v=end
    while v is not None:
        route.append(v);v=prev[v]
    route.reverse()
    value=[physical[k] for k in route]
    mount=rows[f'mount {green+1}'].vertex(0).index()
    green_vertex=rows[f'mount {green}'].vertex(2).index()
    private=rows[f'mount {active_start+3}'].vertex(2).index()
    assert len(route)>=5 and value[2]==value[-3]==mount and {value[1],value[-2]}=={green_vertex,private}
    if not spent:assert len(route)==5
    # Outside this marked turn store edge occurrences in old tetrahedra. The
    # two-cone pillow changes only the germ used by its interior radii.
    stored=[(e.embedding(0).tetrahedron(),e.embedding(0).vertices()[0],e.embedding(0).vertices()[1]) for e in marks]
    new=detach(tri,w,value,[face_tab[frozenset(pair)] for pair in pairwise(route)])
    marks=[te.edge(R.Edge3.edgeNumber[a][b]) for te,a,b in stored]
    marks[place:place+2]=new
    trail=mark_vertices(marks)
    z,w=names()
    assert not set(trail)&{z,w,rows[f'front {green+1}'].vertex(0).index()}
    dormant=set(range(n)) - set(range(active_start,active_start+6)) - {green-1,green} - set(spent)
    for i in dormant:
        a,b=rows[f'front {i}'],rows[f'rear {i}']
        assert a.adjacentTetrahedron(0)==b
        assert all(a.vertex(j)==b.vertex(j) for j in (2,3))
    return tri,rows,marks,dormant


def check_reset(n,green):
    tri,rows,marks,dormant=detached_chart(n,green)
    trail=mark_vertices(marks)
    # A second disjoint six-edge interval, with another independent remote
    # material port on the other shore of the first access.
    start=green+2 if n-green>=10 else 8
    remote=8 if start>green else green+1
    mid=start+3; q='w'
    shape=[(q,mid),(q,remote),(mid,mid-1),(mid-1,mid-2),(mid-2,start),
           (mid,mid+1),(mid+1,mid+2),(mid+2,mid+3)]
    assert set(range(start,start+6))<=dormant and remote in dormant
    frozen={}
    for a,b in shape:
        ri=b if a==q else min(a,b)
        row=rows[f'rear {ri}']
        ai=1 if a==q else 2+(a!=ri)
        bi=2+(b!=ri)
        frozen[a,b]=row,0,ai,bi,6-ai-bi
    saved=[(e.embedding(0).tetrahedron(),e.embedding(0).vertices()[0],e.embedding(0).vertices()[1]) for e in marks]
    terminal=grow(tri,shape,frozen)
    tv=terminal.vertex(3).index()
    assert tri.isValid() and all(part.isSphere() for part in tri.triangulateComponents())
    tri_marks=[te.edge(R.Edge3.edgeNumber[a][b]) for te,a,b in saved]
    assert len(mark_vertices(tri_marks))==len(trail)
    for a in range(start,start+6):
        front=rows[f'front {a}']; cover=front.adjacentTetrahedron(0)
        assert {cover.vertex(j).index() for j in range(4)}=={tv,front.vertex(1).index(),front.vertex(2).index(),front.vertex(3).index()}
    return len(trail)-1,len(dormant)


if __name__=='__main__':
    for n,green in ((24,12),(36,17),(64,32),(40,27)):
        print(n,green,check_reset(n,green))
