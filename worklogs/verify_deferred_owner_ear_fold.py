from collections import defaultdict
from verify_refined_opposite_page import disk_chart
from verify_open_pair_bridge import physical_edge
from verify_forced_switch_port_order import actual,exact,switch_at
from verify_doubled_fan_pair_merger import replace_patch,join_named
from verify_inherited_paired_toggles import temporal_chart
def extended_page(tri, names, paths, k, *, reduce=False):
    from verify_open_pair_bridge import face_sign, mate
    labels=[]
    for j,(seg,z) in enumerate(((paths[k-1][-2:],paths[k][0]),(paths[k+1][:2],paths[k][-1]))):
        i,=[i for i,r in enumerate(names) if {'A',*seg}<=set(r) and any(v.startswith('D') for v in r)]
        d,=set(names[i])-{'A',*seg}
        ic=exact(names,('A','C','H'+z,d)); ear=f'ear{k}.{j}'; rr=names[ic]
        tri,names,_=replace_patch(tri,names,[ic],[[ear]+rr[:f]+rr[f+1:] for f in range(4)])
        labels.append(ear)
    corners, chart, disk, side = disk_chart(tri, names, paths, k)
    up,um,a,c,b,d,s,t,hs,ht = chart
    dd=[]
    for j,(aaa,ccc) in enumerate(((a,c),(b,d))):
        name=labels[j]
        i=next(i for i,row in enumerate(names) if {'A','C',name}<=set(row) and aaa in corners[i] and ccc in corners[i])
        p=corners[i][names[i].index(name)];dd.append(p)
        face=(aaa,p,ccc) if j==0 else (aaa,ccc,p);disk.append(face);side=(*side,(i,next(f for f,v in enumerate(corners[i]) if v not in face)))
    # Each outer facet in the parameter filling has a prescribed old disk
    # triangle, on one of its two globally consistent orientation banks.
    exterior = {}
    for face, choice in zip(disk, side):
        for slot in (choice, mate(tri,choice)):
            sign = face_sign(tri,corners,slot,face)
            exterior[(frozenset(face),sign)] = slot
    assert len(exterior)==2*len(disk)
    for i,f in side:
        tri.tetrahedron(i).unjoin(f)
    assert tri.isValid() and tri.isBall()
    groups = defaultdict(list)
    banks = {}
    for sign in (1,-1):
        signed_labels = {z:(z,sign) for z in (s,t,hs,ht)}
        block = [
            [up,hs,a,c], [up,hs,s,a], [up,hs,s,c], [s,up,c,um],
            [up,um,s,t],
            [up,ht,b,d], [up,ht,t,b], [up,ht,t,d], [t,up,d,um]]
        for row in block+[[up,a,c,dd[0]],[up,b,d,dd[1]]]:
            i = tri.size()
            tri.newTetrahedron()
            corners.append(row)
            # Original names are only used by a later chart extractor.
            old_names = {up:'V+',um:'V-',a:'A',b:'A',c:'C',d:'C',
                         s:paths[k][0],t:paths[k][-1],
                         hs:'H'+paths[k][0],ht:'H'+paths[k][-1]}
            old_names.update(zip(dd,labels))
            names.append([old_names[v] for v in row])
            banks[i] = sign
            sym = [signed_labels.get(v,v) for v in row]
            for f in range(4):
                face=frozenset(sym[:f]+sym[f+1:])
                raw=frozenset(row[:f]+row[f+1:])
                if raw in (frozenset((up,a,c)),frozenset((up,b,d)),frozenset((a,c,dd[0])),frozenset((b,d,dd[1]))):face=(face,sign)
                groups[face].append((i,f))
    for occurrences in groups.values():
        if len(occurrences)==2:
            join_named(tri,corners,*occurrences)
        else:
            (i,f), = occurrences
            face = frozenset(corners[i][:f]+corners[i][f+1:])
            join_named(tri,corners,(i,f),exterior.pop((face,banks[i])))
    assert not exterior and tri.isSphere()
    from verify_open_pair_bridge import sector_component
    def single(left,right,axis):
        nums=actual(tri)
        one,other=left,right
        source=targ=None
        for pos,name in enumerate(names[one[0]]):
            if name==axis[0]:va=nums[one[0]][pos]
            if name==axis[1]:vb=nums[one[0]][pos]
        def ends(t):
            i,f=t;return set(nums[i][:f]+nums[i][f+1:])
        src,=ends(one)-{va,vb};dest,=ends(other)-{va,vb}
        assert src!=dest and physical_edge(tri,nums,one[0],va,vb)==physical_edge(tri,nums,other[0],va,vb)
        p=[one,mate(tri,one)];q=[other,mate(tri,other)]
        for i,f in (one,other):tri.tetrahedron(i).unjoin(f)
        seg=sector_component(tri,nums,one[0],va,vb)
        if q[0][0] not in seg:q.reverse()
        assert p[1][0] not in seg and q[0][0] in seg and q[1][0] not in seg
        for ff,gg in zip(p,q):join_named(tri,nums,ff,gg,{src:dest})
        assert tri.isSphere()
    sides=lambda f:groups[frozenset(f)][0]
    single(sides([up,c,um]),sides([up,d,um]),('V+','V-'))
    single(sides([up,c,dd[0]]),sides([up,d,dd[1]]),('V+','C'))
    for sign in (1,-1):
        left=groups[(frozenset((up,a,c)),sign)][0]
        right=groups[(frozenset((up,b,d)),sign)][0]
        ld=physical_edge(tri,names,left[0],'A','C').degree();rd=physical_edge(tri,names,right[0],'A','C').degree()
        print('test A faces',sign,ld,rd, [physical_edge(tri,names,x[0],'V+','C').index() for x in (left,right)])
        if min(ld,rd)>3:target=left,right
    single(*target,('V+','C'))
    assert tri.isValid() and tri.isOrientable() and tri.isClosed() and tri.isSphere()
    def image(vertex):
        return {tri.tetrahedron(i).vertex(j).index() for i,row in enumerate(corners)
                for j,z in enumerate(row) if z==vertex}
    for first,second in ((a,b),(c,d),(dd[0],dd[1])):
        assert len(image(first))==1 and image(first)==image(second)
    for vertex in (s,t,hs,ht):
        assert len(image(vertex))==2
    return tri,names,banks,labels

if __name__=='__main__':
    tri,rr,p,_=temporal_chart((True,False,True,False),opposite=True)
    for k in (1,3):tri,rr=switch_at(tri,rr,p,k,marked=True)
    tri,rr,b,ls=extended_page(tri,rr,p,2)
    print('S3',tri.isSphere(),ls)
    for e in tri.edges():
        en={rr[em.simplex().index()][em.vertices()[j]] for em in e.embeddings() for j in (0,1)}
        word=[rr[em.simplex().index()][em.vertices()[2]] for em in e.embeddings()]
        if (set(ls)&en and ('V+' in en or 'A' in en or 'C' in en)) or (en=={'A','C'} and set(ls)&set(word)):print(e.index(),e.degree(),en,word)
    for e in tri.edges():
        em=e.embedding(0);i=em.simplex().index()
        ends={rr[i][em.vertices()[j]] for j in (0,1)}
        if ends=={'V+','C'}:
            print('V+C',e.index(),e.degree(),[(rr[s.simplex().index()][s.vertices()[2]],b.get(s.simplex().index())) for s in e.embeddings()])
    active=set(b); starts={i for i in active if set(ls)&set(rr[i])}
    reached=set(starts);q=list(starts)
    while q:
        cc=q.pop()
        for f in range(4):
            adj=tri.tetrahedron(cc).adjacentTetrahedron(f).index()
            if adj in active and adj not in reached:reached.add(adj);q.append(adj)
    print('left unvisited',[(i,b[i],rr[i]) for i in active-reached])
