"""Track an opposite-class quadrangular page after a chain of actual refined C5 mergers."""
from collections import defaultdict
from itertools import combinations, product

from verify_doubled_fan_pair_merger import join_named, replace_patch
from verify_open_pair_bridge import initial, occurrence, disk_inflate, switch, physical_edge
from verify_refined_passive_bridge import install_pages, refined_pillow


def class_zero(widths, *, reduce=False, prepared=None):
    if prepared is None:
        tri, names, paths = initial(widths)
        tri, names = install_pages(tri, names, paths)
    else:
        tri, names, paths = prepared
    for k in range(1, len(paths)-1, 2):
        x, y = paths[k][0], paths[k][-1]
        central, _ = refined_pillow(tri, names, x, y)
        for pole, sign in [('A', '+'), ('C', '-')]:
            face = [pole, x, y]
            switch(tri, names, occurrence(tri, names, face, 'U'+sign),
                   central[frozenset(face)][0], pole, x)
        be, bf = 'B'+str(k-1), 'B'+str(k+1)
        aperture = disk_inflate(tri, names, [be, x, y, bf])
        tri.tetrahedron(aperture[0]).unjoin(3)
        tri.tetrahedron(aperture[3]).unjoin(3)
        join_named(tri, names, (aperture[0],3), (aperture[2],2), {be:bf})
        join_named(tri, names, (aperture[3],3), (aperture[5],2), {bf:be})
        assert tri.isSphere()
        if reduce:
            corners = [[tri.tetrahedron(i).vertex(j).index() for j in range(4)] for i in range(tri.size())]
            replacement = []
            newnames = []
            for j in (1,4):
                row = corners[aperture[j]]
                for up in ('U+','U-'):
                    replacement.append([row[names[aperture[j]].index(up)],corners[aperture[0]][2],
                                        row[names[aperture[j]].index(x)],row[names[aperture[j]].index(y)]])
                    newnames.append([up,be,x,y])
            tri, _, _ = replace_patch(tri,corners,aperture,replacement)
            names = [r for i,r in enumerate(names) if i not in aperture]+newnames
            assert tri.isSphere()
    return tri, names, paths


def disk_chart(tri, names, paths, k, *, working_source=False):
    ids = [[tri.tetrahedron(i).vertex(j).index() for j in range(4)]
           for i in range(tri.size())]
    def value(i, name):
        return ids[i][names[i].index(name)]
    def face_index(i, pos):
        return tri.tetrahedron(i).triangle(pos).index()
    def source(pole, path, s):
        if working_source:
            hub = 'V+' if pole == 'A' else 'V-'
            i, = [i for i, row in enumerate(names) if set(row) == {pole, hub, *path}]
        else:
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
    front = [(up,a,s),(a,hs,s),(hs,c,s),(a,c,hs),(c,um,s)]
    back = [(up,t,b),(b,t,ht),(ht,t,d),(b,ht,d),(d,t,um)]
    triangles = front + [(up,s,t),(um,t,s)] + back
    occurrences = defaultdict(dict)
    for i,row in enumerate(ids):
        for f in range(4):
            vertices = row[:f]+row[f+1:]
            occurrences[frozenset(vertices)][face_index(i,f)] = (i,f)
    def edges(oface):
        i, f = oface
        import regina
        corners = [j for j in range(4) if j != f]
        return {tuple(sorted((ids[i][p],ids[i][q]))):
                tri.tetrahedron(i).edge(regina.Edge3.edgeNumber[p][q]).index()
                for p, q in combinations(corners, 2)}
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
    return ids, (up,um,a,c,b,d,s,t,hs,ht), triangles, hits[0]




def fold_page(tri, names, paths, k, *, reduce=False, working_source=False):
    from verify_open_pair_bridge import face_sign, mate
    corners, chart, disk, side = disk_chart(tri, names, paths, k, working_source=working_source)
    up,um,a,c,b,d,s,t,hs,ht = chart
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
            [up,hs,a,c], [up,hs,s,a], [up,hs,s,c], [s,up,c,um],
            [up,um,s,t],
            [up,ht,b,d], [up,ht,t,b], [up,ht,t,d], [t,up,d,um]]
        for row in block:
            i = tri.size()
            tri.newTetrahedron()
            corners.append(row)
            # Original names are only used by a later chart extractor.
            old_names = {up:'V+',um:'V-',a:'A',b:'A',c:'C',d:'C',
                         s:paths[k][0],t:paths[k][-1],
                         hs:'H'+paths[k][0],ht:'H'+paths[k][-1]}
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
    for side0,side1 in (([up,a,c],[up,b,d]), ([up,c,um],[up,d,um])):
        pairs = []
        for face in (side0,side1):
            slots = groups[frozenset(face)]
            pairs.append({banks[i]:(i,f) for i,f in slots})
            tri.tetrahedron(slots[0][0]).unjoin(slots[0][1])
        for sign in (1,-1):
            join_named(tri,corners,pairs[0][sign],pairs[1][sign],{a:b,c:d})
    assert tri.isValid() and tri.isOrientable() and tri.isClosed() and tri.isSphere()
    def image(vertex):
        return {tri.tetrahedron(i).vertex(j).index() for i,row in enumerate(corners)
                for j,z in enumerate(row) if z==vertex}
    for first,second in ((a,b),(c,d)):
        assert len(image(first))==1 and image(first)==image(second)
    for vertex in (s,t,hs,ht):
        assert len(image(vertex))==2
    rails = []
    for s0,s1 in (((up,a),(up,b)), ((a,c),(b,d)), ((c,um),(d,um))):
        pair = []
        for z in (s0,s1):
            hits = {physical_edge(tri,corners,i,*z).index() for i in banks
                    if set(z)<=set(corners[i])}
            assert len(hits)==1
            pair.append(hits.pop())
        assert pair[0]==pair[1]
        rails.append(pair[0])
    assert len(set(rails))==3
    result = dict(gap=k, inserted_cells=len(banks), disk_faces=len(disk))
    if reduce:
        current = [[tri.tetrahedron(i).vertex(j).index() for j in range(4)] for i in range(tri.size())]
        replacement = []
        newnames = []
        for sign in (1,-1):
            chart_images = {}
            for i,value in banks.items():
                if value==sign:
                    for corner,target in zip(corners[i],current[i]):
                        assert chart_images.setdefault(corner,target)==target
            for row in ((up,a,s,t),(um,c,s,t),(hs,a,s,t),(hs,c,s,t),
                        (hs,ht,a,c),(hs,ht,a,t),(hs,ht,c,t)):
                replacement.append([chart_images[z] for z in row])
                newnames.append([old_names[z] for z in row])
        tri, _, _ = replace_patch(tri,current,banks,replacement)
        names = [row for i,row in enumerate(names) if i not in banks]+newnames
        assert tri.isSphere()
    return tri,names,result


def audit_registers(tri,names,paths, *, charts=None, supports=None):
    actual = [[tri.tetrahedron(i).vertex(j).index() for j in range(4)] for i in range(tri.size())]
    by_cell = defaultdict(list)
    for i,row in enumerate(actual):
        by_cell[frozenset(row)].append(i)
    def val(i,z):
        return actual[i][names[i].index(z)]
    def one(*vertices):
        group = by_cell[frozenset(vertices)]
        assert len(group)==1, (vertices,group)
        return group[0]
    reports = []
    for parity,tag in enumerate(('U','V')):
        arms = []
        support = set()
        poles = set()
        trunk = set()
        gates = 0
        for n in range(parity,len(paths),2):
            arm = []
            for u,v in zip(paths[n],paths[n][1:]):
                flanks = []
                for apex,time in (('A',tag+'+'),('B' if parity else 'B'+str(n),tag+'+'),
                                  ('C',tag+'-')):
                    i, = [i for i,row in enumerate(names) if set(row)=={apex,time,u,v}]
                    flanks.append(i)
                i,j,k = flanks
                poles.add((val(i,'A'),val(i,tag+'+'),val(j,'B' if parity else 'B'+str(n)),val(k,tag+'-'),val(k,'C')))
                assert all((val(q,u),val(q,v))==(val(i,u),val(i,v)) for q in flanks)
                if arm:
                    assert arm[-1]==val(i,u)
                else:
                    arm.append(val(i,u))
                arm.append(val(i,v))
            arms.append(arm)
            if supports is not None:
                start = sum(len(path)-1 for path in paths[:n])
                source = {'D'+str(i) for i in range(start,start+len(arm)-1)}
                support.update(i for i,row in enumerate(names) if source.intersection(row))
            for z,station in zip(arm[1:-1],paths[n][1:-1]):
                hname = 'H'+station
                pages = [i for i,row in enumerate(names) if hname in row and 'A' in row and 'C' in row
                         and any(q.startswith('D') for q in row)]
                assert len(pages)==2
                for i in pages:
                    trunk.add(physical_edge(tri,names,i,'A','C').index())
                for apex,time in (('A',tag+'+'),('C',tag+'-')):
                    for i in pages:
                        owner = next(q for q in names[i] if q.startswith('D'))
                        f, = [j for j,row in enumerate(names) if set(row)=={apex,hname,owner,station}]
                        src = next(j for j,row in enumerate(names) if station in row and apex in row and time in row)
                        assert physical_edge(tri,names,f,apex,station).index()==physical_edge(tri,names,src,apex,station).index()
                gates+=1
        assert len(poles)==1
        a,up,b,um,c = poles.pop()
        rim = [z for arm in arms for z in arm]
        active = []
        for u,v in ((a,up),(up,b),(b,um),(um,c)):
            rails = {physical_edge(tri,actual,one(u,v,l,r),u,v).index() for l,r in zip(rim,rim[1:])}
            assert len(rails)==1
            active.extend(rails)
            if supports is not None:
                support.update(one(u,v,l,r) for l,r in zip(rim,rim[1:]))
        for left,right in zip(arms,arms[1:]):
            l,r = left[-1],right[0]
            candidates = [i for i,row in enumerate(actual) if set((l,r,a))<=set(row) and
                          any(z.startswith('H') for z in names[i])]
            i, = candidates
            h = next(z for z in actual[i] if z not in (l,r,a))
            j, = [j for j,row in enumerate(actual) if {h,a,r}<=set(row) and j!=i
                  and any(n.startswith('H') and n!=names[i][actual[i].index(h)] for n in names[j])]
            k = next(z for z in actual[j] if z not in (h,a,r))
            for u,time in ((a,up),(c,um)):
                i=one(h,u,l,r)
                assert tri.tetrahedron(i).adjacentTetrahedron(actual[i].index(h)).index()==one(time,u,l,r)
                assert tri.tetrahedron(i).adjacentTetrahedron(actual[i].index(l)).index()==one(h,k,u,r)
            trunk.add(physical_edge(tri,actual,one(h,k,a,c),a,c).index())
            if supports is not None:
                support.update((one(h,a,l,r),one(h,c,l,r),one(h,k,a,c),one(h,k,a,r),one(h,k,c,r)))
        assert len(trunk)==1
        if supports is not None:
            supports.append(support)
        if charts is not None:
            assert len(rim) == len(set(rim))
            charts.append(((a,up,b,um,c),arms))
        reports.append(dict(class_index=parity,active_rail_ids=active,passive_trunk=next(iter(trunk)),
                            joined_edges=len(rim)-1,interior_gates=gates))
    return reports


def split_child_trunks(tri,names,paths):
    """Isolate each live path and its short archived interstice at the three actual AC pages."""
    def page(station,owner):
        h = 'H'+station
        i, = [i for i,row in enumerate(names) if set(row)=={'A','C',h,owner}]
        return i, names[i].index(owner)
    def pillow(first,second):
        i,f = first
        rail = physical_edge(tri,names,i,'A','C')
        ports = []
        vertex_names = {}
        for i,f in (first,second):
            tet = tri.tetrahedron(i)
            assert physical_edge(tri,names,i,'A','C')==rail
            for pos,z in enumerate(names[i]):
                if pos!=f:
                    vertex_names[z] = (i,pos)
            face = tet.triangle(f)
            j, = [j for j,e in enumerate(rail.embeddings())
                  if e.simplex().triangle(e.vertices()[3])==face]
            ports.append(j)
        before = tri.size()
        assert tri.zeroTwoMove(rail,*ports) and tri.isSphere()
        current = {tri.tetrahedron(i).vertex(pos).index():z for z,(i,pos) in vertex_names.items()}
        assert len(current)==4
        for j in range(before,tri.size()):
            names.append([current[tri.tetrahedron(j).vertex(k).index()] for k in range(4)])
    total = sum(len(p)-1 for p in paths)
    # The initial common end has one gate. Its odd and even banks can be
    # selected separately after the first split.
    odd_end = page(paths[1][0],'D'+str(len(paths[0])-1))
    even_end = page(paths[-1][0],'D'+str(total-len(paths[-1])))
    pillow(page(paths[0][0],'D'+str(total-1)),odd_end)
    pillow(page(paths[0][0],'D0'),even_end)
    result = audit_registers(tri,names,paths)
    live = {info['passive_trunk'] for info in result}
    assert len(live)==2
    rails = {physical_edge(tri,names,i,'A','C').index() for i,row in enumerate(names)
             if 'A' in row and 'C' in row}
    private, = rails-live
    core = tri.edge(private)
    word = [names[e.simplex().index()][e.vertices()[2]] for e in core.embeddings()]
    assert all(z.startswith('Hx') for z in word)
    assert len(word)==len(paths) and len(set(word))==len(word)
    for embedding in core.embeddings():
        tet = embedding.simplex()
        pos = embedding.vertices()[2]
        label = names[tet.index()][pos]
        station = label[1:]
        witness = tet.vertex(pos).index()
        def which(i,z):
            return tri.tetrahedron(i).vertex(names[i].index(z)).index()
        recorded = {which(i,station) for i,row in enumerate(names)
                    if station in row and label in row and which(i,label)==witness}
        historical = {which(i,station) for i,row in enumerate(names)
                      if station in row and ('T+' in row or 'T-' in row)}
        assert len(recorded)==1 and recorded==historical
    ranks = [int(z[2:]) for z in word]
    steps = {(b-a)%len(paths) for a,b in zip(ranks,ranks[1:]+ranks[:1])}
    assert steps in ({1},{len(paths)-1})
    return dict(live_rails=sorted(live),archive_rail=private,
                archived_seam_order=word,tetrahedra=tri.size())


if __name__ == '__main__':
    tri, names, paths = class_zero([3,7,4,5,11,8,5,9],reduce=True)
    for k in range(2,len(paths),2):
        tri,names,result = fold_page(tri,names,paths,k,reduce=True)
        print(result,tri.size())
    print(audit_registers(tri,names,paths))
    print(split_child_trunks(tri,names,paths))
