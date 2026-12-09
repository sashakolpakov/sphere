"""Trace pending large-bank markers through a spatial chain and the next temporal cut."""
from verify_refined_passive_bridge import install_pages, refined_pillow
from verify_open_pair_bridge import initial, occurrence, physical_edge, switch, disk_inflate, mate
from verify_doubled_fan_pair_merger import join_named, replace_patch
from verify_buffered_ear_front import add_front
from verify_open_strip_hub_split import build
from verify_second_open_strip_split import graft


def actual(tri):
    return [[tet.vertex(k).index() for k in range(4)] for tet in tri.tetrahedra()]


def exact(rows,terms):
    i, = [i for i,row in enumerate(rows) if set(row)==set(terms)]
    return i


def switch_at(tri,names,paths,j,*,marked=False,guard_at_right=False):
    x,y = paths[j][0],paths[j][-1]
    b0,b1 = 'B'+str(j-1),'B'+str(j+1)
    q0,q1 = 'Qa'+str(j),'Qb'+str(j)
    mid,_ = refined_pillow(tri,names,x,y)
    for pole,sign in (('A','+'),('C','-')):
        face = [pole,x,y]
        switch(tri,names,occurrence(tri,names,face,'U'+sign),mid[frozenset(face)][0],pole,x)
    axis = disk_inflate(tri,names,[b0,x,y,b1])
    num = actual(tri)
    def val(i,z):
        return num[i][names[i].index(z)]
    ext = exact(names,('A','U+',*paths[j-1][-2:]))
    live_x = val(ext,x)
    if marked:
        from verify_stellar_marked_page_fold import marked_fold
        prefix=f'event{j}.'
        q0=prefix+'Q0'
        tri,names,marked_info=marked_fold(tri,names,axis,x,y,b0,b1,live_x,prefix=prefix)
        # UBL and UBQ are the two marked triangles using each original UB corner.
        pages=[[page[1],page[3]] for page in marked_info['page_sides']]
        q=marked_info['Q']
    else:
        near = [axis[0],axis[2]] if val(axis[0],x)==live_x else [axis[5],axis[3]]
        stars = [[q]+names[i][:f]+names[i][f+1:] for i,q in zip(near,(q0,q1)) for f in range(4)]
        tri,names,_ = replace_patch(tri,names,near,stars)
        pages=[]
        for b,q in ((b0,q0),(b1,q1)):
            i=exact(names,('U+','U-',b,q))
            tiny=[(i,names[i].index(other)) for other in (q,'U-')]
            pages.append([(slot,mate(tri,slot)) for slot in tiny])
        for page in pages:
            for (i,f),_ in page:
                tri.tetrahedron(i).unjoin(f)
        assert tri.isBall()
        for a,b in zip(*pages):
            for side in (0,1):
                join_named(tri,names,a[side],b[side],{b0:b1,q0:q1})
        assert tri.isSphere()
        q=tri.tetrahedron(pages[0][0][0][0]).vertex(names[pages[0][0][0][0]].index(q0)).index()
    num = actual(tri)
    l2,l=paths[j-1][-3:-1]
    r,r2=paths[j+1][1:3]
    i=exact(names,('A','U+',l2,l))
    k=exact(names,('C','U-',l2,l))
    bi=exact(names,(b0,'U+',l2,l))
    v=exact(names,('A','U+',r,r2))
    spine=[val(i,'A'),val(i,'U+'),val(bi,b0),val(k,'U-'),val(k,'C')]
    ends=(val(i,l),val(v,r))
    rims=add_front(tri,num,spine,ends,(val(i,l2),val(v,r2)),q,pages,
                   source_names=names,return_cells=True)
    blue=['A','U+',b0,'U-','C']
    for strip in rims:
        for h,ind in enumerate(strip):
            assert ind==len(names)
            names.append([blue[h],blue[h+1],l,r])
    # Bind the private witness to the new guard on the retired side of K.
    num = actual(tri)
    receipt_pole,receipt_site,guard,ear=(b1,y,r,prefix+'Q1' if marked else q1) if guard_at_right else (b0,x,l,q0)
    qi = exact(names,(ear,'U+',receipt_pole,receipt_site))
    gi = exact(names,(receipt_pole,'U+',guard,receipt_site))
    qface = tri.tetrahedron(qi).triangle(names[qi].index('U+'))
    gface = tri.tetrahedron(gi).triangle(names[gi].index('U+'))
    rail = physical_edge(tri,names,qi,receipt_pole,receipt_site)
    assert rail==physical_edge(tri,names,gi,receipt_pole,receipt_site)
    ports=[]
    for face in (qface,gface):
        i, = [i for i,e in enumerate(rail.embeddings()) if e.simplex().triangle(e.vertices()[3])==face]
        ports.append(i)
    before = tri.size()
    assert tri.zeroTwoMove(rail,*ports) and tri.isSphere()
    current=lambda i,z: tri.tetrahedron(i).vertex(names[i].index(z)).index()
    chart = {current(i,z):z for i,z in ((qi,receipt_pole),(qi,receipt_site),(qi,ear),(gi,guard))}
    for i in range(before,tri.size()):
        tet=tri.tetrahedron(i)
        names.append([chart[tet.vertex(pos).index()] for pos in range(4)])
    large=pages[0][0][1]
    if marked:
        assert {'U+',b0,prefix+'L0'}<=set(names[large[0]])
    else:
        assert set(names[large[0]])=={'U+','U-',b0,x}
    return tri,names


def order_on_rail(tri,rail,marks):
    wanted={face.index():label for label,face in marks.items()}
    sequence=[]
    for emb in rail.embeddings():
        face=emb.simplex().triangle(emb.vertices()[3]).index()
        if face in wanted:
            sequence.append(wanted[face])
    assert len(sequence)==len(marks) and len(set(sequence))==len(sequence)
    return sequence


def same_cyclic(a,b):
    return any(a==row[k:]+row[:k] for row in (b,b[::-1]) for k in range(len(row)))


def check(widths,*,marked=False,archive_fixture=False):
    assert not archive_fixture or marked
    tri,names,paths = initial(widths)
    tri,names = install_pages(tri,names,paths)
    gaps = list(range(1,len(paths)-1,2))
    for j in gaps:
        tri,names=switch_at(tri,names,paths,j,marked=marked)
    num=actual(tri)
    def val(i,z):
        return num[i][names[i].index(z)]
    z=paths[0][0]
    i=exact(names,('A','U+',*paths[0][:2]))
    bindex=exact(names,('B0','U+',*paths[0][:2]))
    cindex=exact(names,('C','U-',*paths[0][:2]))
    a,up,b,um,c=val(i,'A'),val(i,'U+'),val(bindex,'B0'),val(cindex,'U-'),val(cindex,'C')
    merged_rail=physical_edge(tri,num,bindex,up,b)
    tags={}
    tag_occurrences={}
    red_witnesses={}
    ear_witnesses={}
    guards=[]
    rim=[]
    for k in range(0,len(paths),2):
        path=paths[k]
        arm=path[int(k>0):len(path)-int(k<len(paths)-2)]
        for site in arm:
            edge_index=min(path.index(site),len(path)-2)
            i=exact(names,('A','U+',*path[edge_index:edge_index+2]))
            rim.append(val(i,site))
        if k<len(paths)-2:
            j=k+1
            label = paths[k][-1]
            if marked:
                prefix=f'event{j}.'
                bname='B'+str(k)
                lmark=prefix+'L0'
                candidates=[(i,row.index(next(v for v in row if v not in ('U+',bname,lmark))))
                            for i,row in enumerate(names) if {'U+',bname,lmark}<=set(row)
                            and physical_edge(tri,names,i,'U+',bname)==merged_rail]
                assert len({tri.tetrahedron(i).triangle(f).index() for i,f in candidates})==1
                i,f=candidates[0]
            else:
                i=exact(names,('U+','U-','B'+str(k),label))
                assert physical_edge(tri,names,i,'U+','B'+str(k))==merged_rail
                f=names[i].index(label)
            tags[j]=tri.tetrahedron(i).triangle(f)
            tag_occurrences[j]=(i,f)
            guards.append(rim[-1])
            # The private ear can reach the forceable guard via the retired station.
            qname=prefix+'Q0' if marked else 'Qa'+str(j)
            q, = {val(i,qname) for i,row in enumerate(names) if qname in row}
            retired, = {val(i,label) for i,row in enumerate(names) if qname in row and label in row}
            assert any({guards[-1],retired}<=set(row) for row in num)
            assert any({q,retired}<=set(row) for row in num)
            assert any({q,guards[-1]}<=set(row) for row in num)
            if marked:
                large=val(i,lmark)
                small,={val(t,lmark) for t,row in enumerate(names) if lmark in row}-{large}
                z0,z1=[next(val(t,tag) for t,row in enumerate(names) if tag in row)
                       for tag in (prefix+'Z0',prefix+'Z1')]
                def neighbor(site,vertex):
                    answer,={val(t,site) for t,row in enumerate(names) if site in row and vertex in num[t]}
                    return answer
                x,y=paths[j][0],paths[j][-1]
                routes=((neighbor(x,z0),z0,small,z1,neighbor(y,z1)),
                        (neighbor(x,large),large,neighbor(y,large)))
                assert len({v for route in routes for v in route})==8
                def witness(a,b):
                    ts=[t for t,row in enumerate(num) if {a,b}<=set(row)]
                    indices={physical_edge(tri,num,t,a,b).index() for t in ts}
                    return a,b,indices
                red_witnesses[j]=[witness(a,b) for route in routes for a,b in zip(route,route[1:])]
                assert all(len(e)==1 for a,b,e in red_witnesses[j])
                # Choose one of the two private small-cap-to-ear edges.
                ear_witnesses[j]=[(small,q), (q,guards[-1])]
    prior=order_on_rail(tri,merged_rail,tags)
    assert same_cyclic(prior,gaps)
    before=tri.size()
    cuts=[0]+[rim.index(v) for v in guards]+[len(rim)-1]
    lengths=[b-a for a,b in zip(cuts,cuts[1:])]
    template,library,_,parts=build(lengths,True)
    by_cell={}
    for i,row in enumerate(num):
        by_cell.setdefault(frozenset(row),[]).append(i)
    tops=[]
    for p,w in ((a,up),(c,um)):
        support=set()
        for l,r in zip(rim,rim[1:]):
            for pole in (p,b):
                i, = by_cell[frozenset((pole,w,l,r))]
                support.add(i)
        tops.append(support)
    if marked:
        # Use relative exterior occurrences so subsequent renumbering cannot identify a mark by accident.
        protected={j:[] for j in gaps}
        for j in gaps:
            pairs=[(a,b) for a,b,indices in red_witnesses[j]]+ear_witnesses[j]
            for u,v in pairs:
                t=next(t for t,row in enumerate(num) if {u,v}<=set(row) and all(t not in support for support in tops))
                protected[j].append((t,num[t].index(u),num[t].index(v)))
    fresh=1+max(z for row in num for z in row)
    for n,(p,w) in enumerate(((a,up),(c,um))):
        translate=dict(P=p,W=w,M=b,W0=fresh,W1=fresh+1,T=fresh+2)
        fresh+=3
        for k,chunk in enumerate(parts):
            translate.update(zip(chunk,rim[cuts[k]:cuts[k+1]+1]))
        born=[[translate[z] for z in row] for row in library]
        support=tops[n] if n==0 else {keep[i] for i in tops[n]}
        tri,num,keep=graft(tri,num,support,template,born)
        tag_occurrences={j:(keep[i],f) for j,(i,f) in tag_occurrences.items()}
        if marked:
            protected={j:[(keep[t],p,q) for t,p,q in marks] for j,marks in protected.items()}
            for j,marks in protected.items():
                pairs=[(a,b) for a,b,indices in red_witnesses[j]]+ear_witnesses[j]
                for (t,p,q),(u,v) in zip(marks,pairs):
                    assert (num[t][p],num[t][q])==(u,v)
                assert len({physical_edge(tri,num,t,num[t][p],num[t][q]).index() for t,p,q in marks})==8
        if n==0:
            lead,archive=translate['W0'],translate['T']
        i,f=tag_occurrences[gaps[0]]
        rail=physical_edge(tri,num,i,up,b)
        old={j:tri.tetrahedron(i).triangle(f) for j,(i,f) in tag_occurrences.items()}
        assert same_cyclic(order_on_rail(tri,rail,old),gaps)
    witness_faces={}
    for j,g in zip(gaps,guards):
        candidates=[(i,next(f for f in range(4) if row[f] not in (lead,archive,g)))
                    for i,row in enumerate(num) if {lead,archive,g}<=set(row)]
        physical={tri.tetrahedron(i).triangle(f).index() for i,f in candidates}
        assert len(physical)==1
        i,f=candidates[0]
        witness_faces[j]=tri.tetrahedron(i).triangle(f)
    out=order_on_rail(tri,physical_edge(tri,num,i,lead,archive),witness_faces)
    assert same_cyclic(prior,out)
    flag_order=[]
    if marked:
        selected=[]
        rail=physical_edge(tri,num,i,lead,archive)
        for j,g in zip(gaps,guards):
            occurrences=[e for e in rail.embeddings()
                         if num[e.simplex().index()][e.vertices()[2]]==g]
            assert len(occurrences)==1
            selected.append((occurrences[0].simplex().index(),j,g))
        assert len({t for t,j,g in selected})==len(gaps)
        markers={}
        # Descending removals leave all remaining selected tetrahedron numbers stable.
        for t,j,g in sorted(selected,reverse=True):
            row=num[t]; m=fresh; fresh+=1
            assert {lead,archive,g}<=set(row)
            cells=[[m]+row[:f]+row[f+1:] for f in range(4)]
            tri,num,new=replace_patch(tri,num,[t],cells)
            def kept(k):
                assert k!=t
                return k-(k>t)
            protected={key:[(kept(k),u,v) for k,u,v in marks] for key,marks in protected.items()}
            tag_occurrences={key:(kept(k),f) for key,(k,f) in tag_occurrences.items()}
            assert tri.isSphere()
            markers[j]=m
        fresh_faces={}
        for j,m in markers.items():
            ts=[(t,next(f for f,z in enumerate(row) if z not in (archive,lead,m)))
                for t,row in enumerate(num) if {archive,lead,m}<=set(row)]
            assert len({tri.tetrahedron(t).triangle(f).index() for t,f in ts})==1
            t,f=ts[0];fresh_faces[j]=tri.tetrahedron(t).triangle(f)
            q,g=ear_witnesses[j][1]
            assert len({physical_edge(tri,num,k,g,m).index() for k,row in enumerate(num) if {g,m}<=set(row)})==1
            k,p,s=protected[j][-1]
            assert (num[k][p],num[k][s])==(q,g)
        flag_order=order_on_rail(tri,physical_edge(tri,num,t,archive,lead),fresh_faces)
        assert same_cyclic(prior,flag_order)
        t,f=tag_occurrences[gaps[0]]
        old={j:tri.tetrahedron(k).triangle(f) for j,(k,f) in tag_occurrences.items()}
        assert same_cyclic(order_on_rail(tri,physical_edge(tri,num,t,up,b),old),flag_order)
    if archive_fixture:
        return tri,num,archive,lead,markers,dict(zip(gaps,guards))
    return dict(chain_gaps=gaps,old_cap_order=prior,new_guard_order=out,
                flagged_guard_order=flag_order,protected_red_edges=6*len(gaps) if marked else 0,
                forced_lengths=lengths,before=before,after=tri.size())


if __name__=='__main__':
    import sys
    print(check([4,5,6,5,7,4,6,5,7,4,6,4],marked='--marked' in sys.argv))
