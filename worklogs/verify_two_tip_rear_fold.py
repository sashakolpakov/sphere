from itertools import combinations,product
from collections import defaultdict
from verify_doubled_fan_pair_merger import replace_patch,join_named
from verify_open_pair_bridge import physical_edge,face_sign,mate
from verify_forced_switch_port_order import actual,exact,switch_at
from verify_inherited_paired_toggles import temporal_chart
def disk_chart(tri, names, paths, k, tags):
    ids = [[tri.tetrahedron(i).vertex(j).index() for j in range(4)]
           for i in range(tri.size())]
    def value(i, name):
        return ids[i][names[i].index(name)]
    def face_index(i, pos):
        return tri.tetrahedron(i).triangle(pos).index()
    def source(pole, path, s):
        i, = [i for i, row in enumerate(names) if {pole, *path} <= set(row)
              and any(name.startswith('D') for name in row)]
        return value(i, pole), value(i, s)
    def end(ids_in, s):
        a, v = source('A', ids_in, s)
        c, v2 = source('C', ids_in, s)
        assert v == v2
        hids = {value(i, 'H'+s) for i, row in enumerate(names)
                if {s, 'H'+s} <= set(row) and value(i,s)==v}
        h, = hids
        return a, c, v, h
    first, second = paths[k][0], paths[k][-1]
    a, c, s, hs = end(paths[k-1][-2:], first)
    b, d, t, ht = end(paths[k+1][:2], second)
    def single_id(z):
        out, = {value(i,z) for i, row in enumerate(names) if z in row}
        return out
    up, um = single_id('V+'), single_id('V-')
    assert len({a,b,c,d,s,t,hs,ht,up,um}) == 10
    # The two three-way refinements turn eight parameter faces into twelve.
    def tip(z):
        return single_id(z)
    (zl,yl),(zr,yr)=[tuple(tip(z) for z in ss) for ss in tags]
    front=[(up,a,s),(a,hs,s),(hs,c,s),(a,zl,hs),(zl,yl,hs),(yl,c,hs),(c,um,s)]
    back=[(up,t,b),(b,t,ht),(ht,t,d),(b,ht,zr),(zr,ht,yr),(yr,ht,d),(d,t,um)]
    triangles = front + [(up,s,t),(um,t,s)] + back
    occurrences = defaultdict(dict)
    for i,row in enumerate(ids):
        for f in range(4):
            vertices = row[:f]+row[f+1:]
            occurrences[frozenset(vertices)][face_index(i,f)] = (i,f)
    def edges(oface):
        i, f = oface
        return {tuple(sorted((p,q))):physical_edge(tri,ids,i,p,q).index()
                for p,q in combinations(ids[i][:f]+ids[i][f+1:],2)}
    choices = [list(occurrences[frozenset(face)].values()) for face in triangles]
    hits = []
    for attempt in product(*choices):
        by_side = defaultdict(set)
        for item in attempt:
            for key, index in edges(item).items():
                by_side[key].add(index)
        if all(len(sides)==1 for sides in by_side.values()):
            hits.append(attempt)
    assert len(hits)==1, (k, [len(z) for z in choices], len(hits))
    return ids, (up,um,a,c,b,d,s,t,hs,ht,zl,yl,zr,yr), triangles, hits[0]




def two_tip(tri,names,paths,k,*,swap=(False,False)):
    from verify_open_pair_bridge import face_sign, mate
    tags=[];external=[]
    for j,(arm,site) in enumerate(((paths[k-1][-2:],paths[k][0]),(paths[k+1][:2],paths[k][-1]))):
        h='H'+site;owner=next(z for r in names if {'A',*arm}<=set(r) and any(z.startswith('D') for z in r) for z in r if z.startswith('D'))
        ic=exact(names,('A','C',h,owner))
        partner=tri.tetrahedron(ic).adjacentTetrahedron(names[ic].index(owner)).index()
        zz,yy=f'tip{k}.{j}Z',f'tip{k}.{j}Y';tags.append((zz,yy))
        cells=[]
        for t,tag in ((ic,yy if swap[j] else zz),(partner,zz if swap[j] else yy)):
            row=names[t]
            cells += [[tag]+row[:f]+row[f+1:] for f in range(4)]
        tri,names,_=replace_patch(tri,names,[ic,partner],cells)
        tt=[exact(names,('A','C',h,tag)) for tag in (zz,yy)]
        tri,names,_=replace_patch(tri,names,tt,[[zz,yy,p,q] for p,q in (('A','C'),('A',h),('C',h))])
    corners,chart,disk,side=disk_chart(tri,names,paths,k,tags)
    up,um,a,c,b,d,s,t,hs,ht,zl,yl,zr,yr=chart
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
        labels = {z:(z,sign) for z in (s,t,hs,ht)}
        block = [
            [up,hs,a,zl],[up,hs,zl,yl],[up,hs,yl,c], [up,hs,s,a], [up,hs,s,c], [s,up,c,um],
            [up,um,s,t],
            [up,ht,b,zr],[up,ht,zr,yr],[up,ht,yr,d], [up,ht,t,b], [up,ht,t,d], [t,up,d,um]]
        for row in block:
            i = tri.size()
            tri.newTetrahedron()
            corners.append(row)
            # Original names are only used by a later chart extractor.
            old_names = {up:'V+',um:'V-',a:'A',b:'A',c:'C',d:'C',
                         s:paths[k][0],t:paths[k][-1],
                         hs:'H'+paths[k][0],ht:'H'+paths[k][-1]}
            old_names.update(dict(zip((zl,yl,zr,yr),(*tags[0],*tags[1]))))
            names.append([old_names[v] for v in row])
            banks[i] = sign
            sym = [labels.get(v,v) for v in row]
            for f in range(4):
                groups[frozenset(sym[:f]+sym[f+1:])].append((i,f))
    for occurrences in groups.values():
        if len(occurrences)==2:
            join_named(tri,corners,*occurrences)
        else:
            (i,f), = occurrences
            face = frozenset(corners[i][:f]+corners[i][f+1:])
            join_named(tri,corners,(i,f),exterior.pop((face,banks[i])))
    assert not exterior and tri.isSphere()
    for side0,side1 in (([up,a,zl],[up,b,zr]),([up,zl,yl],[up,zr,yr]),([up,yl,c],[up,yr,d]),([up,c,um],[up,d,um])):
        pairs = []
        for face in (side0,side1):
            slots = groups[frozenset(face)]
            pairs.append({banks[i]:(i,f) for i,f in slots})
            tri.tetrahedron(slots[0][0]).unjoin(slots[0][1])
        for sign in (1,-1):
            join_named(tri,corners,pairs[0][sign],pairs[1][sign],{a:b,c:d,zl:zr,yl:yr})
    assert tri.isValid() and tri.isOrientable() and tri.isClosed() and tri.isSphere()
    def image(vertex):
        return {tri.tetrahedron(i).vertex(j).index() for i,row in enumerate(corners)
                for j,z in enumerate(row) if z==vertex}
    for first,second in ((a,b),(c,d)):
        assert len(image(first))==1 and image(first)==image(second)
    for vertex in (s,t,hs,ht):
        assert len(image(vertex))==2
    return tri,names,banks,tags
def rear(tri,rows,banks,tags):
    nn=actual(tri);pages=[]
    for zz,yy in tags:
        i=exact(rows,(zz,yy,'A','C'));r=rows[i]
        p=[]
        for labels in (('A',zz,'C'),(zz,yy,'C')):
            face=[nn[i][r.index(z)] for z in labels]
            slot=(i,next(f for f,v in enumerate(nn[i]) if v not in face))
            p.append({face_sign(tri,nn,sl,face):sl for sl in (slot,mate(tri,slot))})
        pages.append(p)
    for pp in pages:
        for ps in pp:
            i,f=ps[1];tri.tetrahedron(i).unjoin(f)
    assert tri.isValid() and tri.isBall()
    for p,q in zip(*pages):
        for j in (1,-1):join_named(tri,nn,p[j],q[-j])
    assert tri.isSphere()
    return tri,rows

def audit(swap):
    tri,rows,arms,guards=temporal_chart((True,False,True,False),opposite=True)
    for k in (1,3):tri,rows=switch_at(tri,rows,arms,k,marked=True)
    tri,rows,banks,tags=two_tip(tri,rows,arms,2,swap=swap)
    def check(phase):
        nn=actual(tri)
        def ids(n):return {rr[row.index(n)] for rr,row in zip(nn,rows) if n in row}
        data=[]
        for g in (arms[2][0],arms[2][-1]):
            h='H'+g
            at_time={rr[row.index(g)] for rr,row in zip(nn,rows) if 'T+' in row and g in row}
            hg={rr[row.index(h)] for rr,row in zip(nn,rows) if h in row and set(rr)&at_time}
            remh=ids(h)-hg
            data.append((hg,remh))
        z=ids(tags[0][0])|ids(tags[1][0]);y=ids(tags[0][1])|ids(tags[1][1])
        graph={u:{v for v in z|y if u!=v and any({u,v}<=set(rr) for rr in nn)} for u in z|y}
        ports={u:[] for u in graph}
        for u in graph:
            for a,(hc,hl) in enumerate(data):
                for v,tg in ((hc,'T'),(hl,'live')):
                    if any(u in rr and set(rr)&v for rr in nn):ports[u].append(str(a)+tg)
        long={}
        for arm,site in ((arms[1],arms[2][0]),(arms[3],arms[2][-1])):
            d=next(z for rr in rows if {'A','H'+arm[2],'C'}<=set(rr) for z in rr if z.startswith('D'))
            i=exact(rows,('A','C','H'+arm[2],d));e=physical_edge(tri,rows,i,'A','C')
            long[site]=(e.index(),e.degree())
        print(swap,phase,'roots',graph,'ports',ports,'rails',long,'S3',tri.isSphere(),flush=True)
    check('initial')
    tri,rows=rear(tri,rows,banks,tags)
    check('rear')
if __name__=='__main__':
    for swap in ((False,False),(False,True),(True,True)):
        audit(swap)
