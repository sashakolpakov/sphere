"""Trace source ports through both polarities of a stellar marked C5 fold."""
from verify_doubled_fan_pair_merger import replace_patch
from verify_open_pair_bridge import initial, occurrence, physical_edge, switch, disk_inflate
from verify_refined_passive_bridge import install_pages, refined_pillow
from verify_refined_opposite_page import fold_page
from verify_stellar_marked_page_fold import marked_fold


def class_zero(widths, *, shield=False):
    tri,rows,paths=initial(widths)
    tri,rows=install_pages(tri,rows,paths)
    for k in range(1,len(paths)-1,2):
        if shield:
            from verify_forced_switch_port_order import switch_at
            tri,rows=switch_at(tri,rows,paths,k,marked=True)
            continue
        x,y=paths[k][0],paths[k][-1]
        cen,_=refined_pillow(tri,rows,x,y)
        for p,sgn in (('A','+'),('C','-')):
            f=[p,x,y]
            switch(tri,rows,occurrence(tri,rows,f,'U'+sgn),cen[frozenset(f)][0],p,x)
        be,bf='B'+str(k-1),'B'+str(k+1)
        axis=disk_inflate(tri,rows,[be,x,y,bf])
        i,=[i for i,r in enumerate(rows) if set(r)=={'A','U+',*paths[k-1][-2:]}]
        live=tri.tetrahedron(i).vertex(rows[i].index(x)).index()
        tri,rows,info=marked_fold(tri,rows,axis,x,y,be,bf,live,prefix=f'f{k}.')
    return tri,rows,paths


def mark_opposite(tri,names,paths,k,*,shield=False,guard_at_right=False):
    before=tri.size()
    if shield:
        # A preceding shield splits the true old V poles. Keep the V name on
        # the actual live fine arm used by the next disk_chart extraction.
        for hub,p in (('V+','A'),('V-','C')):
            arm=paths[k-1][-2:]
            i,=[i for i,row in enumerate(names) if set(row)=={p,hub,*arm}]
            live=tri.tetrahedron(i).vertex(names[i].index(hub)).index()
            for j,row in enumerate(names):
                if hub in row:
                    pos=row.index(hub)
                    v=tri.tetrahedron(j).vertex(pos).index()
                    if v!=live:
                        row[pos]=f'park{k}.{hub}.{v}'
    tri,names,_=fold_page(tri,names,paths,k)
    source=[[tri.tetrahedron(i).vertex(j).index() for j in range(4)] for i in range(tri.size())]
    def named(i,z):
        return source[i][names[i].index(z)]
    a,b=paths[k][0],paths[k][-1]
    fresh=max(max(r) for r in source)+1
    removed=[]; cells=[]; new_labels=[]
    for bank in (0,1):
        i=before+9*bank+3
        assert set(names[i])=={'V+','V-','C',a}
        f=names[i].index(a)
        m=tri.tetrahedron(i).adjacentTetrahedron(f).index()
        assert set(names[m])=={'V+','V-','C',b}
        h=fresh+bank
        for t in (i,m):
            removed.append(t)
            for j,z in enumerate(names[t]):
                if z in ('V+','V-','C'):
                    cells.append([h]+source[t][:j]+source[t][j+1:])
                    new_labels.append([f'o{k}.L{bank}']+names[t][:j]+names[t][j+1:])
    tri,_,_=replace_patch(tri,source,removed,cells)
    assert tri.isSphere() and tri.size()==before+26
    names=[r for i,r in enumerate(names) if i not in removed]+new_labels
    actual=[[tri.tetrahedron(i).vertex(j).index() for j in range(4)] for i in range(tri.size())]
    def ids(label):
        return {r[p.index(label)] for p,r in zip(names,actual) if label in p}
    def lookup(condition,label):
        return {actual[i][r.index(label)] for i,r in enumerate(names) if condition(r) and label in r}
    def rail(i,p,q):
        return physical_edge(tri,actual,i,p,q)
    def edge(p,q):
        e,={rail(i,p,q).index() for i,r in enumerate(actual) if {p,q}<=set(r)}
        return e
    def one(z):
        v,=z
        return v
    new={one(ids(f'o{k}.L{j}')) for j in (0,1)}
    active_tips=[]; central_tips=[]; owners=[]; old_marks=[]; c=None
    for z,arm,prev in ((a,paths[k-1][-2:],k-1),(b,paths[k+1][:2],k+1)):
        live=one(lookup(lambda r:set(r)=={'C','V-',*arm},z))
        mid=one(lookup(lambda r:'T+' in r,z))
        assert mid==one(lookup(lambda r:'T-' in r,z)) and mid!=live
        own,=[i for i,r in enumerate(names) if {'C',*arm}<=set(r) and any(q.startswith('D') for q in r)]
        d=next(v for v in names[own] if v.startswith('D'))
        h='H'+z
        owner=actual[own][names[own].index(d)]
        i,=[i for i,r in enumerate(names) if set(r)=={d,h,z,'C'} and actual[i][r.index(z)]==live]
        h_live=actual[i][names[i].index(h)]
        edge(owner,h_live);edge(h_live,live)
        old_l=ids(f'f{prev}.L0') | ids(f'event{prev}.L0')
        near=[u for u in old_l if any({u,mid}<=set(r) for r in actual)]
        if old_l:
            old=one(near)
        else:
            # Open end of the first spatial chain. No earlier cap was made
            # here. The second side must still carry its original base half.
            assert prev==len(paths)-1
            cand={actual[j][r.index(h)] for j,r in enumerate(names) if h in r and z in r
                  and any(n.startswith('D') for n in r) and actual[j][r.index(z)]==mid}
            old=one(cand)
        edge(old,mid)
        assert not any({old,live}<=set(r) for r in actual)
        active_tips.append(live);central_tips.append(mid)
        owners.append((owner,h_live));old_marks.append(old)
        c0=one(lookup(lambda r:set(r)=={'C','V-',*arm},'C'))
        assert c is None or c0==c
        c=c0
    caps=[]
    for pts in (active_tips,central_tips):
        cap,=[u for u in new if all(any({u,p}<=set(r) for r in actual) for p in pts)]
        for p in pts: edge(p,cap)
        caps.append(cap)
    assert len(set(caps))==2
    # All material reference portions in this second correction: the two
    # outward arms meet their original D, and the two other arms meet the
    # two old first-fold cap arcs at the actual station carrying T.
    for (d,h),l,u,m in zip(owners,active_tips,central_tips,old_marks):
        assert len({d,h,l,caps[0],u,m,caps[1]})==7
    left=active_tips[int(guard_at_right)]
    site=b if guard_at_right else a
    guardname=paths[k+1][1] if guard_at_right else paths[k-1][-2]
    guard=one(lookup(lambda r:set(r)=={'C','V-',guardname,site},guardname))
    rail_id=edge(c,left)
    triangles=[]
    for tip in (caps[0],guard):
        choices={tri.tetrahedron(i).triangle(next(j for j,z in enumerate(r) if z not in (c,left,tip))).index()
                 for i,r in enumerate(actual) if {c,left,tip}<=set(r) and rail(i,c,left).index()==rail_id}
        triangles.append(one(choices))
    eg=tri.edge(rail_id)
    ports=[]
    for face in triangles:
        pos,=[j for j,em in enumerate(eg.embeddings()) if em.simplex().triangle(em.vertices()[3]).index()==face]
        ports.append(pos)
    assert tri.zeroTwoMove(eg,*ports) and tri.isSphere()
    # New two sectors have the requested diagonal independent of the old fine-arm width.
    new_names=[]
    target={c:'C',left:site,caps[0]:next(tag for tag in (f'o{k}.L0',f'o{k}.L1') if one(ids(tag))==caps[0]),guard:guardname}
    tracer={actual[i][r.index(tag)]:(i,r.index(tag)) for i,r in enumerate(names)
            for tag in ([z for z in r if z in target.values()]) if actual[i][r.index(tag)] in target}
    after={tri.tetrahedron(i).vertex(j).index():target[v] for v,(i,j) in tracer.items()}
    for i in range(tri.size()-2,tri.size()):
        nr=[after[tri.tetrahedron(i).vertex(j).index()] for j in range(4)]
        new_names.append(nr)
        assert set(nr)==set(target.values())
    names += new_names
    if shield:
        from verify_buffered_ear_front import add_front
        actual=[[tri.tetrahedron(i).vertex(j).index() for j in range(4)] for i in range(tri.size())]
        coloured=['A','V+','B','V-','C']
        lhs,rhs=paths[k-1][-3:-1],paths[k+1][1:3]
        def row(p,w,interval):
            i,=[i for i,ns in enumerate(names) if set(ns)=={p,w,*interval}]
            return {n:actual[i][j] for j,n in enumerate(names[i])}
        rep={**row('A','V+',lhs),**row('B','V+',lhs),**row('C','V-',lhs),
             **row('A','V+',rhs)}
        p=[rep[n] for n in coloured]
        l,r=lhs[1],rhs[0]
        strips=add_front(tri,actual,p,(rep[l],rep[r]),(rep[lhs[0]],rep[rhs[1]]),-1,[[]],return_cells=True)
        for strip in strips:
            for j,i in enumerate(strip):
                assert i==len(names)
                names.append([*coloured[j:j+2],l,r])
    return tri,names,dict(both_D_arms=True,both_old_cap_T_arms=True,
                          second_cap_to_guard_pillow=True,gap=k)


if __name__=='__main__':
    for shield in (False,True):
        tri,rows,paths=class_zero([3,7,4,5,11,8,5,9],shield=shield)
        for k in range(2,len(paths),2):
            tri,rows,info=mark_opposite(tri,rows,paths,k,shield=shield)
            print(shield,info,tri.size())
