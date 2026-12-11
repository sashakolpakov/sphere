"""Refill the actual old bank of a solid torus when its rear pole occurs twice."""

from collections import defaultdict
from itertools import pairwise

from verify_backed_meridian_fan_splits import cycle_edges
from verify_local_meridian_fan_edits import R, join
from verify_sparse_fan_towers import ladder, sparse_tower, split


def triangulation(cells):
    tri = R.Triangulation3()
    faces = defaultdict(list)
    for tetra in cells:
        t = tri.newTetrahedron()
        for i in range(4):
            faces[frozenset(tetra[:i] + tetra[i+1:])].append((t, tetra, i))
    for faces_here in faces.values():
        if len(faces_here) == 2:
            join(*faces_here)
        else:
            assert len(faces_here) == 1
    return tri, {f: a[0] for f,a in faces.items() if len(a) == 1}


def fixture(h, do_split=True, archive_depth=0, mark_terminal_rim=False, *, rim_size=10, remote=0):
    rim = list(range(rim_size))
    pole = [('pole',j) for j in range(h+1)]
    source = sparse_tower([h]*rim_size,pole)
    if do_split:
        split(source,pole,remote,5,1,'ear')
    rear = pole[-1]
    for j in range(archive_depth):
        fresh = ('long rear', j)
        source.extend([[rear,fresh,a,b] for a,b in cycle_edges(rim)])
        rear = fresh
    back = [('bottom',)]
    for a,b in cycle_edges(rim):
        source.append([('mount',),rear,a,b])
        if a in (1,6):
            s=('sweep',a)
            source.extend([[('mount',),s,a,b],[('mount',),s,a,*back],[('mount',),s,b,*back]])
        else:
            source.append([('mount',),a,b,*back])
    tri,ports=triangulation(source)
    assert tri.isBall()
    if mark_terminal_rim:
        far=('long rear',0) if archive_depth else ('mount',)
        for a,b in cycle_edges(rim):
            if a in (1,6): continue
            labels=(pole[-1],a,b,far)
            j=next(i for i,cell in enumerate(source) if set(cell)==set(labels))
            positions=[source[j].index(k) for k in labels]
            tri.tetrahedron(j).setDescription('material '+' '.join(map(str,(a,*positions))))
    left=ports[frozenset((1,2,('sweep',1)))]
    right=ports[frozenset((6,7,('sweep',6)))]
    aa=[7 if x==1 else 6 if x==2 else ('sweep',6) if x==('sweep',1) else x for x in left[1]]
    join((left[0],aa,left[2]),right)
    assert tri.isOrientable() and tri.isValid() and tri.isSolidTorus()
    a=left[1].index(1); b=left[1].index(2)
    return tri,left[0].edge(R.Edge3.edgeNumber[a][b])


def refill(tri,edge,h,require_folded=True,check_rear_copies=False,*,genus=1):
    # Regina orders embeddings along the true interval link. Its third/fourth
    # local vertices run in the interval direction, up to one common reversal.
    embeddings=list(edge.embeddings())
    for rev in (False,True):
        perms=[[e.vertices()[k] for k in range(4)] if not rev else [e.vertices()[0],e.vertices()[1],e.vertices()[3],e.vertices()[2]]
               for e in embeddings]
        if all(embeddings[j].tetrahedron().adjacentTetrahedron(perms[j][2])==embeddings[j+1].tetrahedron()
               for j in range(len(embeddings)-1)):
            break
    else:
        raise AssertionError('incorrect edge-link order')
    c,d='c','d'
    m=len(embeddings)
    chart={}
    for j,(e,perm) in enumerate(zip(embeddings,perms,strict=True)):
        t=e.tetrahedron().index()
        assert t not in chart
        labels=[None]*4
        for i,lab in zip(perm,(c,d,j,j+1),strict=True):
            labels[i]=lab
        chart[t]=labels
    middle=list(range(h,m+1-h))
    physical_link=[e.tetrahedron().vertex(perm[2]).index() for e,perm in zip(embeddings,perms,strict=True)]
    physical_link.append(embeddings[-1].tetrahedron().vertex(perms[-1][3]).index())
    if require_folded:
        assert len(set(physical_link[j] for j in middle))<len(middle)
    left=list(range(h)); right=list(range(m,m-h,-1))
    polygon=ladder(left,right,middle[0])
    polygon.extend((middle[0],a,b) for a,b in pairwise([*middle[1:],right[-1]]))
    newcells=[(end,*face) for end in (c,d) for face in polygon]
    new,ports=triangulation(newcells)
    outside={t.index():new.newTetrahedron() for t in tri.tetrahedra() if t.index() not in chart}
    for old,t in outside.items():
        t.setDescription(tri.tetrahedron(old).description())
    def new_face(t,i):
        if t in outside:
            return outside[t],i,list(range(4))
        old=chart[t]
        tnew,labels,missing=ports[frozenset(old[:i]+old[i+1:])]
        local=[missing if j==i else labels.index(lab) for j,lab in enumerate(old)]
        return tnew,missing,local
    for t in tri.tetrahedra():
        old=t.index()
        for i in range(4):
            mate=t.adjacentTetrahedron(i)
            if mate is None:
                continue
            perm=t.adjacentGluing(i)
            idx=(mate.index(),perm[i])
            if (old,i)>=idx or (old in chart and chart[old][i] not in (c,d)):
                continue
            a,ai,ap=new_face(old,i)
            b,bi,bp=new_face(*idx)
            p=[None]*4
            for j in range(4):
                p[ap[j]]=bp[perm[j]]
            assert p[ai]==bi
            a.join(ai,b,R.Perm4(*p))
    assert new.isValid() and new.isOrientable() and new.recogniseHandlebody()==genus
    # Mark persistent outside witnesses for every old vertex that is a pole.
    for t in new.tetrahedra():
        if not t.description():
            t.setDescription(str(t.index()))
    witnesses={}
    for j in (*left,*right):
        for t,lab in enumerate(newcells):
            if j in lab:
                vertex=new.tetrahedron(t).vertex(lab.index(j))
                for e in vertex.embeddings():
                    if e.tetrahedron().index()>=len(newcells):
                        witnesses[j]=(e.tetrahedron().description(),e.vertex())
                        break
                if j in witnesses:
                    break
        assert j in witnesses
    for j in reversed(range(h)):
        tets={t.description():t for t in new.tetrahedra()}
        ids=[]
        for lab in (left[j],right[j]):
            t,i=witnesses[lab]
            ids.append(tets[t].vertex(i).index())
        rung=next(e for e in new.edges() if {v.index() for v in (e.vertex(0),e.vertex(1))}==set(ids))
        assert rung.degree()==(4 if j else 2)
        assert new.collapseEdge(rung)
        assert new.recogniseHandlebody()==genus
    if check_rear_copies:
        # This actual tetrahedron survives the rung collapses. Two different
        # edges to the same true owner meet one edge in the surviving pole link.
        p,q=middle[0],middle[-1]
        assert physical_link[p]==physical_link[q]
        labels=('c',p,q,right[-1])
        i=newcells.index(labels)
        cell=next(t for t in new.tetrahedra() if t.description()==str(i))
        assert cell.vertex(1)==cell.vertex(2)
        assert cell.vertex(3)!=cell.vertex(1)
        e0=cell.edge(R.Edge3.edgeNumber[3][1])
        e1=cell.edge(R.Edge3.edgeNumber[3][2])
        assert e0!=e1
        if callable(check_rear_copies):
            check_rear_copies(new,cell)
    return len(middle), new.size()


if __name__=='__main__':
    for h in (1,2,3,5):
        unsplit,_=fixture(h,False)
        tri,edge=fixture(h)
        assert tri.size()-unsplit.size()==2*h
        k,finished=refill(tri,edge,h)
        assert finished-tri.size()==k-2*h-1
        assert finished-unsplit.size()==k-1
        print(f'height {h}, middle {k}: {unsplit.size()} -> {tri.size()} -> {finished}')
