from collections import defaultdict
from verify_local_meridian_fan_edits import R

def split_native(mesh,edge,*,record_images=None):
    """Optionally record (tetrahedron, original corner labels) for each daughter; 4 is new."""
    star={em.tetrahedron().index():[em.vertices()[j] for j in (0,1)] for em in edge.embeddings()}
    assert len(star)==edge.degree()
    new=R.Triangulation3()
    shell={};vermap={}
    def join(one,other,translate):
        te,labels,i=one;uu,target,j=other
        p=[j if k==i else target.index(translate(v)) for k,v in enumerate(labels)]
        te.join(i,uu,R.Perm4(*p))
    for te in mesh.tetrahedra():
        key=te.index();labels=list(range(4))
        if key in star:
            a,b=star[key]
            lab=[[4 if x==a else x for x in labels],[4 if x==b else x for x in labels]]
        else:lab=[labels]
        local=defaultdict(list)
        for L in lab:
            T=new.newTetrahedron()
            if record_images is not None:
                record_images.setdefault(key,[]).append((T,tuple(L)))
            if key not in star:T.setDescription(te.description())
            for i,v in enumerate(L):
                face=frozenset(L[:i]+L[i+1:]);local[face].append((T,L,i))
                if v!=4:vermap[te.vertex(v).index()]=(T,i)
        for f,occ in local.items():
            if len(occ)==2:
                join(*occ,lambda x:x)
            else:
                underlying=(set(star[key])|set(f)-{4}) if 4 in f else f
                miss,=set(range(4))-set(underlying)
                shell[key,miss,f]=occ[0]
    for (key,i,f),rec in shell.items():
        te=mesh.tetrahedron(key);to=te.adjacentTetrahedron(i).index();gl=te.adjacentGluing(i)
        translate=lambda v:4 if v==4 else gl[v]
        other=to,gl[i],frozenset(map(translate,f))
        if (key,i)<(to,gl[i]):join(rec,shell[other],translate)
    assert new.isValid() and new.size()==mesh.size()+edge.degree()
    return new,{v:te.vertex(i).index() for v,(te,i) in vermap.items()}

from collections import Counter
import verify_paired_hole_closed_meridian_exchange as paired


def support(faces):
    vertices=set()
    edges=Counter()
    for f in faces.values():
        vertices.update(f.vertex(j).index() for j in range(3))
        edges.update(f.edge(j).index() for j in range(3))
    return vertices,set(edges),set(faces),edges


def cap_data(mesh):
    rows={}
    caps={}
    for te in mesh.tetrahedra():
        fields=te.description().split()
        if 'material' in fields and 'on' not in fields:
            j=fields.index('material')
            a,t,u,v,off=map(int,fields[j+1:])
            rows[a]=(te,t,u,v,off)
        if 'private-cap' in fields:
            j=fields.index('private-cap')
            sign,a=map(int,fields[j+1:])
            if sign==1:caps[a]=te.triangle(3)
    return rows,caps


def geometric_union(mesh):
    rows,caps=cap_data(mesh)
    upper=paired.exterior_rows(mesh)
    x=upper[6][0].vertex(3)
    middle={}
    for em in paired.edge_ref(upper[6]).embeddings():
        te=em.tetrahedron()
        xi=next(i for i in range(4) if te.vertex(i)==x)
        face=te.triangle(xi)
        middle[face.index()]=face
    mv,me,mf,_=support(middle)
    assert len(mv)-len(me)+len(mf)==1 and len(mf)==11
    cap_all={caps[i].index():caps[i] for word in paired.CUFFS for i in word}
    for word,sides in zip(paired.CUFFS,(3,2),strict=True):
        cv,ce,cf,_=support({caps[i].index():caps[i] for i in word})
        assert (len(mv&cv),len(me&ce),len(mf&cf))==(sides+1,sides,0)
    clock_disk={**middle,**cap_all}
    te,t,u,_,_=rows[2]
    terminal,private=te.vertex(t),te.vertex(u)
    cone_face,=[f for f in mesh.triangles() if
                sum(f.vertex(k)==terminal for k in range(3))==2 and private in [f.vertex(k) for k in range(3)]]
    distal_disk={cone_face.index():cone_face,**cap_all}
    for j in range(2,20):
        te,_,_,_,off=rows[j]
        face=te.triangle(off)
        distal_disk[face.index()]=face
    cv,ce,cf,_=support(cap_all)
    kv,ke,kf,_=support(clock_disk)
    dv,de,df,boundary=support(distal_disk)
    assert len(dv)-len(de)+len(df)==1 and len(df)==35
    assert sum(v==1 for v in boundary.values())==1
    jrow=rows[8]
    branch=paired.edge_ref((jrow[0],jrow[2],jrow[3])).index()
    assert (kv&dv,ke&de,kf&df)==(cv,ce|{branch},cf)
    vertices,edges,faces,_=support({**clock_disk,**distal_disk})
    assert (len(vertices),len(edges),len(faces))==(24,69,46)
    return vertices,edges,faces


def make_induced(mesh,vertices,edges,faces):
    all_edges={edge.index() for edge in mesh.edges() if all(edge.vertex(i).index() in vertices for i in range(2))}
    extras=all_edges-edges
    assert all(any(tr.edge(k).index() in extras for k in range(3))
               for tr in mesh.triangles() if tr.index() not in faces and
               all(tr.vertex(k).index() in vertices for k in range(3)))
    endpoints=[(mesh.edge(j).vertex(0).index(),mesh.edge(j).vertex(1).index()) for j in extras]
    cost=0
    while endpoints:
        u,v=endpoints.pop()
        target,=[ed for ed in mesh.edges() if {ed.vertex(k).index() for k in (0,1)}=={u,v}]
        cost+=target.degree()
        mesh,mp=split_native(mesh,target)
        vertices={mp[k] for k in vertices}
        endpoints=[(mp[u],mp[v]) for u,v in endpoints]
    return mesh,vertices,cost


def normal_crush(mesh,vertices):
    coords=[]
    kept={}
    for te in mesh.tetrahedra():
        inside=[k for k in range(4) if te.vertex(k).index() in vertices]
        assert len(inside)<4
        v=[0]*7
        if len(inside)==2:v[4+R.quadSeparating[inside[0]][inside[1]]]=1
        elif len(inside)==1:v[inside[0]]=1
        elif len(inside)==3:v[next(k for k in range(4) if k not in inside)]=1
        if len(inside)!=2:kept[te.index()]=len(kept)
        coords.extend(v)
    sphere=R.NormalSurface(mesh,R.NormalCoords.Standard,coords)
    assert sphere.embedded() and len(sphere.components())==1 and sphere.eulerChar()==2
    result=sphere.crush()
    assert result.size()==len(kept) and all(part.isSphere() for part in result.triangulateComponents())
    return result,kept


def check(h):
    tri,trunk,x=paired.two_holes(h,archive_branch=False)
    mesh,_=paired.refill_closed(tri,trunk,x,h,return_mesh=True)
    vertices,edges,faces=geometric_union(mesh)
    mesh,vertices,cost=make_induced(mesh,vertices,edges,faces)
    result,kept=normal_crush(mesh,vertices)
    front=paired.exterior_rows(mesh)
    ports=[]
    for j in (22,26):
        te,f,x=front[j]
        image=result.tetrahedron(kept[te.index()])
        ports.append({image.vertex(k).index() for k in range(4) if k not in (f,x)})
    clock,=ports[0]&ports[1]
    branch=[]
    for te in mesh.tetrahedra():
        fields=te.description().split()
        if 'lower-branch' not in fields or 'on' in fields or te.index() not in kept:continue
        j=fields.index('lower-branch')
        row,tip,slot=map(int,fields[j+1:])
        if row not in (8,14):continue
        nr=result.tetrahedron(kept[te.index()])
        assert nr.vertex(slot).index()==clock and nr.vertex(tip).index()!=clock
        branch.append(paired.edge_ref((nr,tip,slot)).index())
    assert len(branch)==4 and len(set(branch))==1
    owner=[]
    for j in (0,21,27,28,29,30,31):
        te,fi,xi=front[j]
        row=te.adjacentTetrahedron(xi)
        f=int(row.description().split()[-1])
        z=1-f
        path=[]
        for _ in range(h):
            nr=result.tetrahedron(kept[row.index()])
            edge=paired.edge_ref((nr,f,z))
            assert edge.component()==result.vertex(clock).component()
            path.append(edge.index())
            p=row.adjacentGluing(f)
            row=row.adjacentTetrahedron(f)
            f,z=p[z],p[f]
        owner.append(tuple(path))
    assert len(set(owner))==1
    return cost,result.vertex(clock).component().size(),len(owner[0])


if __name__=='__main__':
    for height in (1,2,3,5):
        print(height,*check(height))
