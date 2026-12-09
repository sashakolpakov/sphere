from collections import defaultdict
from verify_refined_opposite_page import disk_chart
from verify_open_pair_bridge import physical_edge
from verify_forced_switch_port_order import actual,exact,switch_at
from verify_doubled_fan_pair_merger import replace_patch,join_named
from verify_inherited_paired_toggles import temporal_chart
def extended_page(tri, names, paths, k, *, pillow_side=False):
    from verify_open_pair_bridge import face_sign, mate
    choices = (pillow_side, pillow_side) if isinstance(pillow_side, bool) else tuple(pillow_side)
    assert len(choices) == 2
    labels=[]
    for j,(seg,z) in enumerate(((paths[k-1][-2:],paths[k][0]),(paths[k+1][:2],paths[k][-1]))):
        i,=[i for i,r in enumerate(names) if {'A',*seg}<=set(r) and any(v.startswith('D') for v in r)]
        d,=set(names[i])-{'A',*seg}
        ic=exact(names,('A','C','H'+z,d))
        if choices[j]:
            ic=tri.tetrahedron(ic).adjacentTetrahedron(names[ic].index(d)).index()
            assert len([v for v in names[ic] if v.startswith('H')])==2
        ear=f'ear{k}.{j}'; rr=names[ic]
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
    for side0,side1 in (([up,a,dd[0]],[up,b,dd[1]]),([up,c,dd[0]],[up,d,dd[1]]), ([up,c,um],[up,d,um])):
        pairs = []
        for face in (side0,side1):
            slots = groups[frozenset(face)]
            pairs.append({banks[i]:(i,f) for i,f in slots})
            tri.tetrahedron(slots[0][0]).unjoin(slots[0][1])
        for sign in (1,-1):
            join_named(tri,corners,pairs[0][sign],pairs[1][sign],{a:b,c:d,dd[0]:dd[1]})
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
    ears=[]
    for e in tri.edges():
        em=e.embedding(0);i=em.simplex().index();ns=rr[i]
        ends={ns[em.vertices()[a]] for a in (0,1)}
        if 'V+' in ends and set(ls)&ends:
            deg=[physical_edge(tri,rr,em.simplex().index(),'A','C').degree() for em in e.embeddings()]
            ears.append((deg,e.index(),[em.simplex().index() for em in e.embeddings()]))
    print('bank AC degrees',ears)
    degree,ind,removed=max(ears)
    assert min(degree)>3 and tri.twoZeroMove(tri.edge(ind)) and tri.isSphere()
    rr=[r for i,r in enumerate(rr) if i not in removed]
    arcs={}
    for i,row in enumerate(rr):
        if {'A','C'}<=set(row) and set(ls)&set(row):
            e=physical_edge(tri,rr,i,'A','C')
            arcs[e.index()]=[rr[em.simplex().index()][em.vertices()[2]] for em in e.embeddings()]
    print('flattened ears',arcs)
