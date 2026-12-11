"""Close the folded native handle by its actual material cuff cap with registered arms."""

from collections import defaultdict

from verify_folded_rear_meridian_seam import fixture, refill
from verify_short_middle_meridian_pillow import short_middle
from verify_local_meridian_fan_edits import R, join
from verify_terminal_star_cuff_refunds import cone_cell


def attach_and_register(mesh,fixed,order=(2,3,4,5),*,extra_cuffs=(),all_caps=False,exterior_cone=False):
    """Return the filled sphere with D', its two arms, and the released pole directions.

    Each reference is a fixed tetrahedron index followed by its local face, edge or corner.
    """
    fixed_idx=fixed.index()
    tri=mesh
    fixed=tri.tetrahedron(fixed_idx)
    rows={}
    for te in tri.tetrahedra():
        if te.description().startswith('material '):
            a,ti,ui,vi,miss=map(int,te.description().split()[1:])
            rows[a]=te.index(),ti,ui,vi,miss
    active=[(rows[a][0], rows[a][2], rows[a][3]) for a in order]
    rim_start=tri.tetrahedron(rows[order[0]][0]).vertex(rows[order[0]][2])
    owner=fixed.vertex(1)
    loop=fixed.edge(R.Edge3.edgeNumber[1][2])
    assert loop.degree()==4
    contact=next(f for f in tri.triangles() if loop in [f.edge(i) for i in range(3)]
                 and [f.vertex(i) for i in range(3)].count(rim_start)==1
                 and [f.vertex(i) for i in range(3)].count(owner)==2)
    # Use the cone from the PRIVATE endpoint as the distinguished tetrahedron, even
    # when the initial native orientation chose the central endpoint as its first.
    contact_row=next(e for e in contact.embeddings() if fixed.vertex(3) in
                     [e.tetrahedron().vertex(j) for j in range(4)])
    fc=contact_row.tetrahedron()
    ind=[fc.vertex(j).index() for j in range(4)]
    z=ind.index(fixed.vertex(3).index())
    c=ind.index(rim_start.index())
    tl,tr=[j for j in range(4) if j not in (z,c)]
    distinguished=(fc.index(),c,tl,tr,z)
    cap_disk=[(rows[a][0],rows[a][4]) for a in order]+[(fc.index(),z)]

    closed,caps,all_arms=close_with_registered_cuffs(mesh,[active,*extra_cuffs],exterior_cone=exterior_cone)
    assert closed.tetrahedron(fixed_idx).edge(R.Edge3.edgeNumber[1][2]).degree()==4
    result=closed,cap_disk+caps[0],distinguished,all_arms[0]
    return (*result,caps,all_arms) if all_caps else result


def close_with_registered_cuffs(mesh,words,*,exterior_cone=False):
    """Fill along a complete system of disjoint private cuff curves.

    Each cyclic word lists (tetrahedron index, start corner, end corner).
    Return the closed sphere, the cap-face references by word, and two
    transverse arm references per cap. Original tetrahedron numbers persist.
    With exterior_cone, confine collars to the two cones on each private cap.
    """
    tri=R.Triangulation3(mesh)
    material={}
    private_vertices=set()
    for i,word in enumerate(words):
        starts,ends=[],[]
        for j,(index,a,b) in enumerate(word):
            tet=tri.tetrahedron(index)
            edge=tet.edge(R.Edge3.edgeNumber[a][b])
            assert edge.isBoundary() and edge.index() not in material
            start,end=tet.vertex(a).index(),tet.vertex(b).index()
            material[edge.index()]=(i,j,start,end)
            starts.append(start)
            ends.append(end)
        assert len(starts)>=2 and len(starts)==len(set(starts))
        assert ends==starts[1:]+starts[:1] and private_vertices.isdisjoint(starts)
        private_vertices.update(starts)
    boundary={}
    occurrences=defaultdict(list)
    for face in tri.triangles():
        if not face.isBoundary(): continue
        i=face.index()
        emb=face.embedding(0)
        boundary[i]=(emb.tetrahedron().index(),[emb.vertices()[j] for j in range(4)],
                     [face.vertex(j).index() for j in range(3)])
        for j in range(3):
            em=face.edgeMapping(j)
            occurrences[face.edge(j).index()].append((i,j,em[0],em[1]))
    assert all(len(x)==2 for x in occurrences.values())
    neighbours=defaultdict(list)
    def parity(i,j,k):
        return -1 if (int(i>j)+int(i>k)+int(j>k))%2 else 1
    for left,right in occurrences.values():
        i,j,u,v=left
        k,l,a,b=right
        factor=-parity(j,u,v)*parity(l,a,b)
        neighbours[i].append((k,factor));neighbours[k].append((i,factor))
    orient={next(iter(boundary)):1}; queue=list(orient)
    while queue:
        i=queue.pop()
        for k,factor in neighbours[i]:
            target=orient[i]*factor
            if k in orient: assert orient[k]==target
            else: orient[k]=target;queue.append(k)
    assert len(orient)==len(boundary)
    # Collar the entire cut-and-capped parameter sphere before pairing the
    # two sides of each private disk to recover the exterior handlebody.
    apex=('outer cone',)
    blocks={}
    for i,(t,per,labels) in boundary.items():
        data=cone_cell(tri,[*labels,apex],not exterior_cone,None)
        blocks[i]=data
        old_labels=[None]*4
        for k in range(3): old_labels[per[k]]=labels[k]
        old_labels[per[3]]=('fourth',t)
        join(data[0],(tri.tetrahedron(t),old_labels,per[3]))
    def patch(a,b):
        assert set(a)==set(b)
        for key,port in a.items(): join(port,b[key])
    sleeves={}; lateral={}; arm_marks=[{} for word in words]
    for eid,pair in occurrences.items():
        if eid not in material:
            (i,j,_,_),(k,l,_,_)=pair
            patch(blocks[i][1][j],blocks[k][1][l])
            continue
        cuff,a,start,end=material[eid]
        centre=("material cap centre",cuff)
        for i,j,u,v in pair:
            labels=boundary[i][2]
            if labels[u]!=start: u,v=v,u
            assert (labels[u],labels[v])==(start,end)
            sign=orient[i]*parity(j,u,v)
            local_apex=("private cone",cuff,sign) if exterior_cone else apex
            data=cone_cell(tri,[centre,start,end,local_apex],True,sign)
            sleeves[cuff,sign,a]=data
            if exterior_cone:
                wall=cone_cell(tri,[apex,start,end,local_apex],True,None)
                lateral[cuff,sign,a]=wall
                patch(wall[1][0],data[1][0])
                exterior_face,=blocks[i][1][j].values()
                join(exterior_face,wall[0])
            else:
                patch(blocks[i][1][j],data[1][0])
            if a==0: arm_marks[cuff][sign]=data[2]
    caps=[]
    arms=[]
    for cuff,word in enumerate(words):
        faces=[]
        for a in range(len(word)):
            b=(a+1)%len(word)
            for sign in (-1,1):
                patch(sleeves[cuff,sign,a][1][1],sleeves[cuff,sign,b][1][2])
                if exterior_cone:
                    patch(lateral[cuff,sign,a][1][1],lateral[cuff,sign,b][1][2])
            cap=sleeves[cuff,1,a][0]
            join(cap,sleeves[cuff,-1,a][0])
            faces.append((cap[0].index(),cap[2]))
        caps.append(faces)
        arms.append([(te.index(),a,b) for te,a,b in arm_marks[cuff].values()])
    assert tri.isValid() and tri.isOrientable() and tri.isClosed() and tri.isSphere()
    for pair in arms:
        (t,a,b),(u,c,d)=pair
        left,right=tri.tetrahedron(t),tri.tetrahedron(u)
        assert left.vertex(a)==right.vertex(c) and left.vertex(b)!=right.vertex(d)
    return tri,caps,arms


def filled(h,depth=0):
    """Construct the actual checked closed example at tower height h."""
    initial,edge=fixture(h,archive_depth=depth,mark_terminal_rim=True)
    edge=short_middle(initial,edge,h+1)
    result=[]
    def collect(mesh,fixed): result.extend(attach_and_register(mesh,fixed))
    refill(initial,edge,h,check_rear_copies=collect)
    return tuple(result)


def direct_crush(mesh,disk,fixed,arms):
    faces=[mesh.tetrahedron(i).triangle(j) for i,j in disk]
    ve={f.vertex(i).index() for f in faces for i in range(3)}
    ee={f.edge(i).index() for f in faces for i in range(3)}
    assert {e.index() for e in mesh.edges() if all(e.vertex(j).index() in ve for j in range(2))}==ee
    assert {f.index() for f in mesh.triangles() if all(f.vertex(j).index() in ve for j in range(3))}=={f.index() for f in faces}
    f,c,l,r,z=fixed; cell=mesh.tetrahedron(f)
    owner=[cell.edge(R.Edge3.edgeNumber[z][j]) for j in (l,r)]
    oldz=cell.vertex(z)
    witnesses=[[] for _ in owner]
    coords=[]; keep={}
    for t in mesh.tetrahedra():
        old=[j for j in range(4) if t.vertex(j).index() in ve]
        v=[0]*7
        if len(old)==2: v[4+R.quadSeparating[old[0]][old[1]]]=1
        else:
            keep[t.index()]=len(keep)
            if len(old)==1:
                v[old[0]]=1
                for zi in range(4):
                    if t.vertex(zi)!=oldz: continue
                    e=t.edge(R.Edge3.edgeNumber[zi][old[0]])
                    for j,u in enumerate(owner):
                        if u==e: witnesses[j].append((t.index(),zi,old[0]))
            elif len(old)==3: v[next(i for i in range(4) if i not in old)]=1
            else: assert not old
        coords.extend(v)
    assert all(witnesses)
    normal=R.NormalSurface(mesh,R.NormalCoords.Standard,coords)
    assert normal.embedded() and len(normal.components())==1 and normal.eulerChar()==2
    result=normal.crush()
    assert result.size()==len(keep) and all(part.isSphere() for part in result.triangulateComponents())
    def from_old(ref):
        j,a,b=ref
        t=result.tetrahedron(keep[j])
        return t.vertex(a),t.vertex(b),t.edge(R.Edge3.edgeNumber[a][b])
    pair=[{from_old(w)[2].index() for w in group} for group in witnesses]
    assert pair[0]==pair[1] and len(pair[0])==1
    a,b=map(from_old,arms)
    assert a[0]==b[0] and len({a[0].index(),a[1].index(),b[1].index()})==3
    merged=result.edge(next(iter(pair[0])))
    assert a[0] in [merged.vertex(i) for i in range(2)]
    assert a[0].component()==merged.component()
    return result,merged,(a,b)


if __name__=='__main__':
    for h,depth in ((1,0),(2,5),(3,20),(5,50)):
        mesh,disk,fixed,arms=filled(h,depth)
        result,merged,pair=direct_crush(mesh,disk,fixed,arms)
        print(f'  restored {merged.degree()}-tet owner edge, both marked arms in a sphere of size {merged.component().size()}')

    from verify_star_tower_boundary_paths import original_handlebody
    for genus,height in ((2,2),(3,2),(5,3)):
        native,table,top,_,poles=original_handlebody(genus,height)
        words=[
            [(table[str((top[j],top[j+1],poles[0],poles[1]))].index(),0,1)
             for j in range(6*i+1,6*i+4)] for i in range(genus)
        ]
        sphere,caps,arms=close_with_registered_cuffs(native,words)
        assert len(arms)==len(caps)==genus and all(len(disk)==3 for disk in caps)
        vertices=[{sphere.tetrahedron(t).triangle(k).vertex(j).index()
                   for t,k in disk for j in range(3)} for disk in caps]
        assert sum(map(len,vertices))==len(set().union(*vertices))
        print(f"  genus {genus}: {sphere.size()} tetrahedra, {genus} disjoint registered caps")
