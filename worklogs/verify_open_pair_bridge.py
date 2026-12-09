"""Probe the passive AC bridge and identify the two retired station banks."""
from collections import defaultdict
import regina as R
from verify_doubled_fan_pair_merger import join_named


def initial(widths):
    n=len(widths)
    paths=[[f'x{i}']+[f's{i}.{j}' for j in range(1,w)]+[f'x{(i+1)%n}'] for i,w in enumerate(widths)]
    tri=R.Triangulation3()
    rows,faces=[],defaultdict(list)
    for i,path in enumerate(paths):
        x,y=path[0],path[-1]
        for sign in ('+','-','p'):
            if sign=='p':
                items=[(None,['A','C',z,w]) for z,w in zip(path,path[1:])]
            else:
                ext='A' if sign=='+' else 'C'
                u,v,t='U'+sign,'V'+sign,'T'+sign
                if i%2==0:
                    p=f'B{i}'
                    items=[(None,[a,u,z,w]) for z,w in zip(path,path[1:]) for a in (ext,p)]
                    items += [(None,[p,u,t,end]) for end in (x,y)]
                    items += [('c',[p,t,x,y]),('c',[p,v,x,y]),('c',[t,v,x,y]),('p',['B',v,x,y]),('p',[p,v,x,y])]
                else:
                    items=[(None,[a,v,z,w]) for z,w in zip(path,path[1:]) for a in ('B',ext)]
                    items += [(None,[ext,v,t,end]) for end in (x,y)]
                    items += [('c',[ext,t,x,y]),('c',[ext,u,x,y]),('c',[t,u,x,y])]
            for kind,row in items:
                idx=len(rows)
                tri.newTetrahedron()
                rows.append(row)
                for f in range(4):
                    face=row[:f]+row[f+1:]
                    flag=(kind,sign if kind=='c' else '') if x in face and y in face else None
                    if not any(label.startswith(('x','s')) for label in face): flag=('region',i)
                    faces[(tuple(sorted(face)),flag)].append((idx,f))
    for key,occ in faces.items():
        assert len(occ)==2,(key,occ)
        join_named(tri,rows,*occ)
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()
    return tri,rows,paths


def occurrence(tri,rows,face,extra=None):
    wanted=set(face)
    hits=[]
    for i,row in enumerate(rows):
        if wanted.issubset(row) and (extra is None or extra in row):
            f=next(j for j in range(4) if row[j] not in wanted)
            hits.append((i,f))
    if extra is not None:
        assert len(hits)==1,(face,extra,hits)
    else:
        assert len(hits)==2,(face,hits)
        i,f=hits[0]; j,g=hits[1]
        assert tri.tetrahedron(i).adjacentTetrahedron(f).index()==j
    return hits[0]


def mate(tri,occ):
    i,f=occ
    tet=tri.tetrahedron(i)
    return tet.adjacentTetrahedron(f).index(),tet.adjacentGluing(f)[f]


def physical_edge(tri,rows,i,a,b):
    return tri.tetrahedron(i).edge(R.Edge3.edgeNumber[rows[i].index(a)][rows[i].index(b)])


def pass_pillow(tri,rows,x,y):
    first=occurrence(tri,rows,['A','C',x]); second=occurrence(tri,rows,['A','C',y]); ends=[]
    # Isolate the sector between the marked endpoints of the chosen gap in the AC link.
    indices=[]
    for occ in (first,second):
        indices.append([occ,mate(tri,occ)])
        tri.tetrahedron(occ[0]).unjoin(occ[1])
    set0=sector_component(tri,rows,first[0],'A','C')
    if indices[1][0][0] not in set0:
        indices[1].reverse()
    for side in (0,1):
        i=len(rows); tri.newTetrahedron(); rows.append(['A','C',x,y]); ends.append(i)
        join_named(tri,rows,(i,3),indices[0][side]); join_named(tri,rows,(i,2),indices[1][side])
    for f in (0,1):
        join_named(tri,rows,(ends[0],f),(ends[1],f))
    assert tri.isSphere()
    return ends


def sector_component(tri,rows,start,a,b):
    todo=[start]; seen={start}
    while todo:
        i=todo.pop()
        for f,name in enumerate(rows[i]):
            if name in (a,b):
                continue
            t=tri.tetrahedron(i).adjacentTetrahedron(f)
            if t is not None and t.index() not in seen:
                j=t.index()
                assert a in rows[j] and b in rows[j]
                todo.append(j); seen.add(j)
    return seen


def edge_sector_flags(tri,initial):
    reached={initial};todo=[initial]
    while todo:
        i,corners=todo.pop()
        tet=tri.tetrahedron(i)
        for face in range(4):
            if face in corners or tet.adjacentTetrahedron(face) is None:
                continue
            target=tet.adjacentTetrahedron(face).index()
            gluing=tet.adjacentGluing(face)
            other=(target,tuple(sorted(gluing[v] for v in corners)))
            if other not in reached:
                reached.add(other)
                todo.append(other)
    return reached

def switch(tri,rows,one,other,a,b):
    first=[one,mate(tri,one)]; sec=[other,mate(tri,other)]
    assert physical_edge(tri,rows,one[0],a,b).index()==physical_edge(tri,rows,other[0],a,b).index()
    # A paired bank may print another historical name for an identified corner.
    # Transport its ordered face coordinates across its actual facet gluing.
    frames={}
    for t,f in (one,other):
        ia,ib=rows[t].index(a),rows[t].index(b)
        it,=set(range(4))-{f,ia,ib}
        frame=(ia,ib,it,f)
        tet=tri.tetrahedron(t)
        gluing=tet.adjacentGluing(f)
        frames[t,f]=frame
        frames[mate(tri,(t,f))]=tuple(gluing[k] for k in frame)
    for i,f in (one,other): tri.tetrahedron(i).unjoin(f)
    # A tetrahedron can meet one global edge twice after a binding-pole merge.
    def edge_occurrence(slot):
        return slot[0],tuple(sorted(frames[slot][:2]))
    initial=edge_occurrence(one)
    reached=edge_sector_flags(tri,initial)
    if edge_occurrence(sec[0]) not in reached: sec.reverse()
    assert edge_occurrence(first[1]) not in reached
    assert edge_occurrence(sec[0]) in reached and edge_occurrence(sec[1]) not in reached
    for source,target in zip(first,sec):
        i,f=source
        j,g=target
        mapping=dict(zip(frames[source],frames[target]))
        tri.tetrahedron(i).join(f,tri.tetrahedron(j),R.Perm4(*(mapping[v] for v in range(4))))
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()


def face_sign(tri,rows,occ,oriented):
    i,f=occ
    other=[k for k in range(4) if k!=f]
    mapping=[other.index(rows[i].index(name)) for name in oriented]
    inv=sum(1 for a in range(3) for b in range(a+1,3) if mapping[a]>mapping[b])
    return tri.tetrahedron(i).orientation()*(-1)**(f+inv)


def disk_inflate(tri,rows,path):
    banks={}
    for u in ('U+','U-'):
        for idx,(l,r) in enumerate(zip(path,path[1:])):
            face=[u,l,r] if u=='U+' else [u,r,l]
            occ=occurrence(tri,rows,face)
            pair=[occ,mate(tri,occ)]
            signs=[face_sign(tri,rows,m,face) for m in pair]
            assert sorted(signs)==[-1,1]
            banks[(u,idx)]={sign:slot for sign,slot in zip(signs,pair)}
    for slots in banks.values():
        i,f=slots[1]
        tri.tetrahedron(i).unjoin(f)
    # Keep true labels in row names; the two x,y copies are distinguished by their new facets.
    cyc=path+path[-2:0:-1]; m=len(cyc); ids=[]
    for i in range(m):
        ids.append(len(rows)); tri.newTetrahedron(); rows.append(['U+','U-',cyc[i],cyc[(i+1)%m]])
    for i,idx in enumerate(ids):
        join_named(tri,rows,(idx,2),(ids[(i+1)%m],3))
        edge_i=i if i<len(path)-1 else m-1-i
        sign=1 if i<len(path)-1 else -1
        for f,u in ((0,'U-'),(1,'U+')):
            join_named(tri,rows,(idx,f),banks[(u,edge_i)][sign])
    assert tri.isValid() and tri.isOrientable() and tri.isClosed() and tri.isSphere()
    return ids


def check(widths):
    tri,rows,paths=initial(widths)
    x,y=paths[1][0],paths[1][-1]
    ends=pass_pillow(tri,rows,x,y)
    for apex,opp,sign in (('A','C','+'),('C','A','-')):
        cap=occurrence(tri,rows,[apex,x,y],'U'+sign)
        passive=(ends[0],rows[ends[0]].index(opp))
        assert physical_edge(tri,rows,cap[0],apex,y).index()==physical_edge(tri,rows,passive[0],apex,y).index()
        switch(tri,rows,cap,passive,apex,x)
    # At each radial edge the adjacent two triangles of this disk must use the SAME germ.
    for u in ('U+','U-'):
        for f1,f2,corner in (([u,'B0',x],[u,x,y],x),([u,x,y],[u,'B2',y],y)):
            i=occurrence(tri,rows,f1)[0]; j=occurrence(tri,rows,f2)[0]
            assert physical_edge(tri,rows,i,u,corner).index()==physical_edge(tri,rows,j,u,corner).index()
    i=occurrence(tri,rows,['U+',x,y])[0]; j=occurrence(tri,rows,['U-',x,y])[0]
    assert physical_edge(tri,rows,i,x,y).index()==physical_edge(tri,rows,j,x,y).index()
    ids=disk_inflate(tri,rows,['B0',x,y,'B2'])
    def vertices(i,s): return tri.tetrahedron(i).vertex(rows[i].index(s)).index()
    def passive_inc(n1,n2):
        hit=[i for i,row in enumerate(rows) if set(row)=={'A','C',n1,n2}]
        assert len(hit)==1
        return hit[0]
    def rec(v,left,right):
        prev=vertices(passive_inc(left,v),v); nxt=vertices(passive_inc(v,right),v)
        archive={t:{vertices(i,v) for i,row in enumerate(rows) if v in row and t in row} for t in ('T+','T-')}
        assert all(len(x)==1 for x in archive.values())
        return (prev,nxt,*[next(iter(archive[t])) for t in ('T+','T-')])
    sides=[rec(x,paths[0][-2],paths[1][1]),rec(y,paths[1][-2],paths[2][1])]
    paired_banks=[(vertices(ids[k],x),vertices(ids[k],y)) for k in (1,4)]
    # B0 and B2 gates already have one common U+U− axis. Patch with renamings on its two banks.
    tri.tetrahedron(ids[0]).unjoin(3);tri.tetrahedron(ids[3]).unjoin(3)
    join_named(tri,rows,(ids[0],3),(ids[2],2),{'B0':'B2'})
    join_named(tri,rows,(ids[3],3),(ids[-1],2),{'B2':'B0'})
    assert tri.isValid() and tri.isOrientable() and tri.isClosed() and tri.isSphere()
    return dict(widths=widths,tetrahedra=tri.size(),bank_order='passive left, passive right, T+, T-',x_banks=sides[0],y_banks=sides[1],paired_banks=paired_banks)


if __name__=='__main__':
    print(check([3,7,4,5,11,8,5,9]))
