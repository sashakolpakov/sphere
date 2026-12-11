"""Close the two-sided slit, recolor its old edge link, and collapse the true front rung."""

from collections import defaultdict
from itertools import pairwise

from verify_folded_rear_meridian_seam import fixture,triangulation
from verify_short_middle_meridian_pillow import short_middle
from verify_sparse_fan_towers import ladder
from verify_local_meridian_fan_edits import R


def cap_exterior(mesh,face_edge,rim_words=((2,3,4,5),)):
    capped_rows={row for word in rim_words for row in word}
    tri=R.Triangulation3(mesh)
    anchor=face_edge.embedding(0)
    e_mark=(anchor.tetrahedron().index(),anchor.vertices()[0],anchor.vertices()[1])
    rim={}
    for te in tri.tetrahedra():
        if not te.description().startswith('material '):continue
        a,_,u,v,_=map(int,te.description().split()[1:])
        if a in capped_rows:
            eid=te.edge(R.Edge3.edgeNumber[u][v]).index()
            rim[eid]=a,te.vertex(u).index(),te.vertex(v).index()
    old={};inc=defaultdict(list)
    for f in tri.triangles():
        if not f.isBoundary():continue
        e=f.embedding(0)
        old[f.index()]=e.tetrahedron().index(),e.vertices(),[f.vertex(j).index() for j in range(3)]
        for j in range(3):
            edge=f.edge(j);p=f.edgeMapping(j)
            inc[edge.index()].append((f.index(),j,p[0],p[1]))
    def parity(i,j,k):
        return -1 if (int(i>j)+int(i>k)+int(j>k))%2 else 1
    neighbours=defaultdict(list)
    for left,right in inc.values():
        f,i,a,b=left;g,j,c,d=right
        ss=-parity(i,a,b)*parity(j,c,d)
        neighbours[f].append((g,ss));neighbours[g].append((f,ss))
    orientation={min(old):1};q=list(orientation)
    while q:
        f=q.pop()
        for g,ss in neighbours[f]:
            s=orientation[f]*ss
            if g in orientation:assert orientation[g]==s
            else:orientation[g]=s;q.append(g)
    cones={}
    for f,(t,p,_) in old.items():
        te=tri.newTetrahedron();te.setDescription(f'X face {f} on {tri.tetrahedron(t).description()}')
        te.join(3,tri.tetrahedron(t),p);cones[f]=te
    cap={}
    for eid,pair in inc.items():
        if eid not in rim:
            (f,i,a,b),(g,j,c,d)=pair
            p=[None]*4;p[i],p[a],p[b],p[3]=j,c,d,3
            cones[f].join(i,cones[g],R.Perm4(*p))
            continue
        key,start,end=rim[eid]
        for f,i,a,b in pair:
            nodes=old[f][2]
            if nodes[a]!=start:a,b=b,a
            assert nodes[b]==end
            side=orientation[f]*parity(i,a,b)
            te=tri.newTetrahedron();cap[side,key]=te
            te.setDescription(f'private-cap {side} {key}')
            te.join(2,cones[f],R.Perm4(a,b,i,3))
    for word in rim_words:
        for a,b in pairwise([*word,word[0]]):
            for side in (-1,1):
                cap[side,a].join(0,cap[side,b],R.Perm4(1,0,2,3))
            cap[-1,a].join(3,cap[1,a],R.Perm4())
    assert tri.isValid() and tri.isSphere()
    t,a,b=e_mark
    return tri,tri.tetrahedron(t).edge(R.Edge3.edgeNumber[a][b]),cones[min(cones)].vertex(3).index()


def old_chart(edge,X):
    em=list(edge.embeddings())
    for reverse in (False,True):
        p=[[e.vertices()[i] for i in (0,1,3,2)] if reverse else [e.vertices()[i] for i in range(4)] for e in em]
        if all(e.tetrahedron().adjacentTetrahedron(c[2])==em[(j+1)%len(em)].tetrahedron()
               for j,(e,c) in enumerate(zip(em,p,strict=True))):break
    else:raise AssertionError('wrong cyclic edge order')
    x,=[j for j,(e,c) in enumerate(zip(em,p,strict=True)) if e.tetrahedron().vertex(c[2]).index()==X]
    first=(x+1)%len(em)
    em=em[first:]+em[:first];p=p[first:]+p[:first]
    labels={}; names={}
    for j,(e,c) in enumerate(zip(em,p,strict=True)):
        te=e.tetrahedron();lab=[None]*4
        assert te.index() not in labels
        for k,v in zip(c,('c','d',j,(j+1)%len(em)),strict=True):lab[k]=v
        labels[te.index()]=lab
        names[j]=te.vertex(c[2]).index()
    return labels,names


def refill_closed(tri,edge,X,h,auxiliary=None,inspect=None,*,return_mesh=False):
    source,names=old_chart(edge,X)
    m=len(names)
    if auxiliary is not None and names[0]==auxiliary:
        convert=lambda j:(m-2-j)%m if isinstance(j,int) else j
        source={i:[convert(v) for v in lab] for i,lab in source.items()}
        names={convert(j):v for j,v in names.items()}
    assert m==2*h+4+int(auxiliary is not None) and names[m-1]==X
    if auxiliary is not None:assert names[m-2]==auxiliary
    left=list(range(h))
    right=list(range(2*h+2,h+2,-1))
    t,s,tt=h,h+1,h+2
    assert names[t]==names[tt]
    polygon=ladder(left,right,t)+[(t,s,tt),(t,tt,right[-1]),(left[0],right[0],m-1)]
    if auxiliary is not None:polygon.append((right[0],m-2,m-1))
    newcells=[(end,*f) for end in ('c','d') for f in polygon]
    new,ports=triangulation(newcells)
    outside={te.index():new.newTetrahedron() for te in tri.tetrahedra() if te.index() not in source}
    for j,v in outside.items():
        label=tri.tetrahedron(j).description()
        v.setDescription(f'outside {j} {label}'.strip())
    def newface(t,i):
        if t in outside:return outside[t],i,list(range(4))
        old=source[t]
        te,labels,miss=ports[frozenset(old[:i]+old[i+1:])]
        return te,miss,[miss if k==i else labels.index(v) for k,v in enumerate(old)]
    for te in tri.tetrahedra():
        j=te.index()
        for i in range(4):
            p=te.adjacentGluing(i);mate=te.adjacentTetrahedron(i)
            k,ii=mate.index(),p[i]
            if (j,i)>=(k,ii) or (j in source and source[j][i] not in ('c','d')):continue
            l,li,lm=newface(j,i);r,ri,rm=newface(k,ii)
            arrow=[None]*4
            for u in range(4):arrow[lm[u]]=rm[p[u]]
            l.join(li,r,R.Perm4(*arrow))
    assert new.isValid() and new.isSphere()
    roles={}
    for v in left+right+[m-1]:
        roles[v]=next((outside[te.index()],i) for te in tri.tetrahedra() if te.index() in outside
                      for i in range(4) if te.vertex(i).index()==names[v])
    pre_external=[]
    for te in tri.tetrahedra():
        if te.index() in source:continue
        ids=[te.vertex(i).index() for i in range(4)]
        if X not in ids:continue
        for side in (left[0],right[0]):
            if names[side] in ids:
                pre_external.append((outside[te.index()],ids.index(X),ids.index(names[side])))
    for j in reversed(range(h)):
        vv=[roles[k][0].vertex(roles[k][1]).index() for k in (left[j],right[j])]
        candidates=[e for e in new.edges() if {e.vertex(i).index() for i in (0,1)}==set(vv)]
        rung,=[e for e in candidates if e.degree()==4 and all(not a.tetrahedron().description() for a in e.embeddings())]
        assert new.collapseEdge(rung)
    assert new.isValid() and new.isSphere()
    fx={te.edge(R.Edge3.edgeNumber[a][b]).index() for te,a,b in pre_external}
    assert len(fx)==(1 if auxiliary is None else 2)
    assert new.size()-tri.size()==-2*h+int(auxiliary is not None)
    if inspect is not None:
        amarks={}
        for lab in ('c','d',m-2):
            matched=None
            if lab in ('c','d'):
                for te in tri.tetrahedra():
                    if te.index() in source:
                        actual=te.vertex(source[te.index()].index(lab)).index();break
            else:actual=auxiliary
            for te in tri.tetrahedra():
                if te.index() in outside:
                    for k in range(4):
                        if te.vertex(k).index()==actual:matched=outside[te.index()],k;break
                if matched is not None:break
            assert matched is not None
            amarks[lab]=matched
        inspect(new,fx,amarks)
    if return_mesh:return new,fx
    return new.size(),len(pre_external)


if __name__=='__main__':
    for h,depth in ((1,0),(2,5),(3,20),(5,50)):
        base,e=fixture(h,do_split=False,archive_depth=depth,mark_terminal_rim=True)
        orig,_,_=cap_exterior(base,e)
        mid,e=fixture(h,archive_depth=depth,mark_terminal_rim=True)
        e=short_middle(mid,e,h+1)
        mesh,edge,X=cap_exterior(mid,e)
        assert mesh.size()-orig.size()==2*h+2+4
        size,count=refill_closed(mesh,edge,X,h)
        assert size-orig.size()==6
        print(h,orig.size(),mesh.size(),size,count,'unchanged outer fan incidences')


def single_exterior_lane(h=2,depth=5):
    """Return the closed postfold sphere, two FX edges and c,b,d lane witnesses."""
    original,edge=fixture(h,archive_depth=depth,mark_terminal_rim=True)
    edge=short_middle(original,edge,h+1)
    tri,edge,X=cap_exterior(original,edge)
    chart,positions=old_chart(edge,X)
    last=len(positions)-1
    target=next(te for te in tri.tetrahedra()
                if te.index() in chart and {last-1,last}<=set(chart[te.index()]))
    anchor=next(em for em in edge.embeddings() if em.tetrahedron()!=target)
    bank,ca,da=anchor.tetrahedron(),anchor.vertices()[0],anchor.vertices()[1]
    xrow,xi=next((te,i) for te in tri.tetrahedra() if te!=target for i in range(4) if te.vertex(i).index()==X)
    assert tri.pachner(target)
    newcells={te.index() for te in list(tri.tetrahedra())[-4:]}
    b,=[v.index() for v in tri.vertices() if {em.tetrahedron().index() for em in v.embeddings()}==newcells]
    result=[]
    def record(mesh,fx,marks):
        bi,=set(marks)-{'c','d'}
        vertices=[marks[k][0].vertex(marks[k][1]).index() for k in ('c',bi,'d')]
        lanes=[]
        for u,v in pairwise(vertices):
            e,=[edge for edge in mesh.edges() if {edge.vertex(j).index() for j in (0,1)}=={u,v}]
            assert e.degree()==2
            lanes.append(e.index())
        result.extend((mesh,tuple(sorted(fx)),tuple(vertices),tuple(lanes)))
    refill_closed(tri,bank.edge(R.Edge3.edgeNumber[ca][da]),xrow.vertex(xi).index(),h,b,record)
    return tuple(result)


if __name__=='__main__':
    mesh,fx,_,_=single_exterior_lane()
    print('upper red lane survives with two true FX directions of degrees',*[mesh.edge(i).degree() for i in fx])
