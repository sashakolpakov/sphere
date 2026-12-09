"""Check the outside disk and retained midpoint for three disposable pockets."""
from verify_open_pair_bridge import initial, physical_edge, switch, occurrence, disk_inflate, face_sign, mate
from verify_refined_passive_bridge import install_pages, refined_pillow
from verify_forced_switch_port_order import actual,exact
from verify_stellar_marked_page_fold import marked_fold
from verify_doubled_fan_pair_merger import join_named, replace_patch
import regina as R


def gates(tri,rows,paths,j):
    l,r=paths[j][0],paths[j][-1]
    central,_=refined_pillow(tri,rows,l,r)
    for pole,sign in (('A','+'),('C','-')):
        face=[pole,l,r]
        switch(tri,rows,occurrence(tri,rows,face,'U'+sign),central[frozenset(face)][0],pole,l)
    return l,r


def star_edge(tri,rows,e):
    num=actual(tri); ab=[e.vertex(i).index() for i in (0,1)]
    removed=[em.simplex().index() for em in e.embeddings()]
    # Distinguish repeated link stations by their parameter occurrence, including the two ends of every radial sector.
    assert len(removed)==len(set(removed))
    old_size=tri.size()
    # Relative local binning by true names is insufficient on a repeated tip. Build explicit interval/circle joins.
    import regina
    out=regina.Triangulation3(); keep={}
    for i in range(tri.size()):
        if i not in removed:keep[i]=out.size();out.newTetrahedron()
    newrows=[rows[t] for t in keep]
    children={}
    for i in removed:
        a,b=[num[i].index(v) for v in ab]
        for missing in (a,b):
            children[i,missing]=out.size();out.newTetrahedron()
            row=rows[i].copy();row[missing]='green';newrows.append(row)
    for old,idx in keep.items():
        tet=tri.tetrahedron(old)
        for f in range(4):
            nbr=tet.adjacentTetrahedron(f).index()
            if nbr in keep and out.tetrahedron(idx).adjacentTetrahedron(f) is None:
                out.tetrahedron(idx).join(f,out.tetrahedron(keep[nbr]),tet.adjacentGluing(f))
    for (old,missing),idx in children.items():
        tet=tri.tetrahedron(old);nrow=num[old]
        a,b=[nrow.index(v) for v in ab];other=b if missing==a else a
        for f in range(4):
            if out.tetrahedron(idx).adjacentTetrahedron(f) is not None:continue
            if f==other:
                pi=list(range(4));pi[f],pi[missing]=pi[missing],pi[f]
                out.tetrahedron(idx).join(f,out.tetrahedron(children[old,other]),R.Perm4(*pi))
            else:
                nbr=tet.adjacentTetrahedron(f).index();p=tet.adjacentGluing(f)
                partner=keep[nbr] if nbr in keep else children[nbr,p[missing]]
                out.tetrahedron(idx).join(f,out.tetrahedron(partner),p)
    assert out.isSphere() and out.size()==old_size+len(removed)
    return out,newrows


def check(widths,*,outer_skip=False):
    tri,rows,paths=initial(widths);tri,rows=install_pages(tri,rows,paths)
    l,r=gates(tri,rows,paths,3)
    # The two exterior tetrahedra supply the old transverse strand ends.
    sideface=('U+','B2',l)
    src=occurrence(tri,rows,sideface)
    original=[rows[k].copy() for k,f in (src,mate(tri,src))]
    for n,old_row in enumerate(original):
        k=exact(rows,old_row)
        anchors=[[f'outside{n}']+old_row[:f]+old_row[f+1:] for f in range(4)]
        tri,rows,_=replace_patch(tri,rows,[k],anchors)
    axis=disk_inflate(tri,rows,['B2',l,r,'B4'])
    i=exact(rows,('A','U+',*paths[2][-2:]))
    live=tri.tetrahedron(i).vertex(rows[i].index(l)).index()
    tri,rows,info=marked_fold(tri,rows,axis,l,r,'B2','B4',live,prefix='centre.')
    side_anchors=[]
    for kmark,tip in (('livePort','centre.Q0'),('gapPort','centre.L0')):
        k=exact(rows,(*sideface,tip)); slot=(k,rows[k].index(tip))
        other,f=mate(tri,slot);anchor=rows[other][f]
        assert anchor in ('outside0','outside1')
        side_anchors.append(anchor)
        cells=[[kmark,apex,sideface[h],sideface[(h+1)%3]] for apex in (tip,anchor) for h in range(3)]
        nums=actual(tri); vals={name:value for idx in (k,other) for name,value in zip(rows[idx],nums[idx])}
        vals[kmark]=1+max(max(row) for row in nums)
        tri,_,_=replace_patch(tri,nums,[k,other],[[vals[v] for v in row] for row in cells])
        rows=[row for i,row in enumerate(rows) if i not in (k,other)]+cells
    assert len(set(side_anchors))==2
    rep=exact(rows,('gapPort','centre.L0','U+','B2'))
    edge=physical_edge(tri,rows,rep,'U+','B2');degree=edge.degree()
    vs=actual(tri)
    incident={v for em in edge.embeddings() for v in vs[em.simplex().index()]}
    qi=exact(rows,('livePort','centre.Q0','U+','B2'))
    assert {vs[rep][rows[rep].index('centre.L0')],vs[qi][rows[qi].index('centre.Q0')]}<=incident
    tri,rows=star_edge(tri,rows,edge)
    if outer_skip:
        from refined_transverse_skip import insert
        insert(tri,rows,paths[2][1],paths[4][-2],paths[2][:2],paths[4][-2:])
    for j in (1,5):gates(tri,rows,paths,j)
    num=actual(tri)
    def asnum(i,z):return num[i][rows[i].index(z)]
    def one(z):v,={asnum(i,z) for i,row in enumerate(rows) if z in row};return v
    def end(j,z):
        path=paths[j];k=min(path.index(z),len(path)-2)
        # The B-facet was subdivided but the other A-side fine tetrahedron is untouched.
        return asnum(exact(rows,('A','U+',*path[k:k+2])),z)
    # Each live d0 slot occurrence is obtained from its bordering short fine arm; its other true copy is outside.
    s,t=paths[1][0],paths[5][-1]
    shortL=paths[2][:2] if outer_skip else paths[2]
    shortR=paths[4][-2:] if outer_skip else paths[4]
    J=[one('B0'),end(0,s)]+[end(2,z) for z in shortL]+[end(4,z) for z in shortR]+[end(6,t),one('B6')]
    assert len(set(J))==len(J)
    up,um=one('U+'),one('U-')
    aliases=[['U+' if v==up else 'U-' if v==um else f'v{v}' for v in row] for row in num]
    line=[f'v{z}' for z in J]
    signatures={}
    for j,(a,b) in enumerate(zip(line,line[1:])):
        for u in ('U+','U-'):
            slot=occurrence(tri,aliases,[u,a,b])
            for v,w in ((u,a),(u,b),(a,b)):
                ed=physical_edge(tri,aliases,slot[0],v,w).index()
                assert signatures.setdefault(tuple(sorted([v,w])),ed)==ed
    jlabels=['B0',s,*shortL,*shortR,t,'B6']
    by_alias=dict(zip(line,jlabels));by_alias.update({'U+':'U+','U-':'U-'})
    axis=disk_inflate(tri,aliases,line)
    rows+= [[by_alias[z] for z in aliases[i]] for i in axis]
    m=len(line)-1
    # The two U+U- terminal pages have opposite boundary sites B_X and B_Y.
    faces=[]
    for i,tip in ((0,line[0]),(m-1,line[-1])):
        idx=axis[i];f=next(f for f,z in enumerate(aliases[idx]) if z not in ('U+','U-',tip))
        faces.append(((idx,f),mate(tri,(idx,f))))
    for first,second in faces:tri.tetrahedron(first[0]).unjoin(first[1])
    assert tri.isBall()
    for bank in (0,1):join_named(tri,aliases,faces[0][bank],faces[1][bank],{line[0]:line[-1]})
    assert tri.isSphere()
    def newids(z):
        return {tri.tetrahedron(i).vertex(row.index(z)).index() for i,row in enumerate(rows) if z in row}
    green,=newids('green');q,=newids('centre.Q0');cs=newids('centre.L0')
    final=actual(tri)
    targets={v for row in final if green in row for v in row}
    assert q in targets and len(cs&targets)==1
    la,ra=paths[0],paths[6]
    for side in ('+','-'):
        a=exact(rows,('B0','U'+side,*la[:2]));b=exact(rows,('B6','U'+side,*ra[-2:]))
        assert physical_edge(tri,rows,a,'B0','U'+side)==physical_edge(tri,rows,b,'B6','U'+side)
    from verify_buffered_ear_front import add_front
    left2,left=la[-3:-1];right,right2=ra[1:3]
    ia=exact(rows,('A','U+',left,left2));ic=exact(rows,('C','U-',left,left2))
    ib=exact(rows,('U+','B0',left,left2));ir=exact(rows,('A','U+',right,right2))
    def val(t,z):return final[t][rows[t].index(z)]
    spine=[val(ia,'A'),val(ia,'U+'),val(ib,'B0'),val(ic,'U-'),val(ic,'C')]
    strips=add_front(tri,final,spine,(val(ia,left),val(ir,right)),(val(ia,left2),val(ir,right2)),
                     q,None,return_cells=True)
    spnames=['A','U+','B0','U-','C']
    for strip in strips:
        for k,idx in enumerate(strip):
            assert idx==len(rows)
            rows.append([spnames[k],spnames[k+1],left,right])
    final=actual(tri)
    green,=newids('green');q,=newids('centre.Q0'); caps=newids('centre.L0')
    adj_green={v for row in final if green in row for v in row}
    adj_q={v for row in final if q in row for v in row}
    assert len(caps)==2 and len(caps&adj_q)==len(caps&adj_green)==1 and not caps&adj_q&adj_green
    for h,(p,w) in enumerate(zip(spnames,spnames[1:])):
        rightpair=['B6' if z=='B0' else z for z in (p,w)]
        leftcell=exact(rows,(p,w,*la[:2]));rightcell=exact(rows,(*rightpair,*ra[-2:]))
        rail=physical_edge(tri,rows,leftcell,p,w)
        assert rail==physical_edge(tri,rows,rightcell,*rightpair)
        assert rail==physical_edge(tri,rows,strips[0][h],p,w)
    large,=caps&adj_green
    chain=[next(iter(newids(name))) for name in (side_anchors[0],'livePort','centre.Q0','green')]
    chain.extend([large,next(iter(newids('gapPort'))),next(iter(newids(side_anchors[1])))])
    assert len(set(chain))==len(chain)
    for a,b in zip(chain,chain[1:]):
        edge_ids={physical_edge(tri,final,t,a,b).index() for t,row in enumerate(final) if {a,b}<=set(row)}
        assert len(edge_ids)==1,(a,b,edge_ids)
    # The native D/H references specify the original station on each passive side.
    # A coincident pair of terminal names may still have been split by Dmega.
    port_banks={}
    for n,(site,outer,inner) in enumerate(((paths[3][0],sum(widths[:3])-1,sum(widths[:3])),
                                           (paths[3][-1],sum(widths[:4]),sum(widths[:4])-1))):
        def d_site(d):
            k=exact(rows,(f'D{d}','H'+site,'A',site))
            return final[k][rows[k].index(site)]
        z,=newids('centre.Z'+str(n))
        bridge_ends={final[k][row.index(site)] for k,row in enumerate(rows) if site in row and z in final[k]}
        native_live=d_site(outer);native_gap=d_site(inner)
        large,=caps&adj_green
        gap_ends={final[k][row.index(site)] for k,row in enumerate(rows) if site in row and large in final[k]}
        assert len(bridge_ends)==len(gap_ends)==1
        port_banks[site]=(native_live in bridge_ends,native_gap in gap_ends)
    assert set(port_banks.values())=={(outer_skip,True)}
    # Unspent D/H gates on the two joined real arms and the residual opposite arm.
    # The two end buffers of the outer shield are disposable and are excluded.
    page_counts={}
    passive_trunks=set()
    for j,stations in ((0,la[1:-2]),(6,ra[2:-1]),(7,paths[7][1:-1])):
        time='V' if j==7 else 'U'
        for site in stations:
            pos=paths[j].index(site)
            pair=paths[j][pos-1:pos+1]
            h='H'+site
            pages=[i for i,row in enumerate(rows) if {'A','C',h}<=set(row)
                   and any(z.startswith('D') for z in row)]
            assert len(pages)==2
            for i in pages:
                owner=next(z for z in rows[i] if z.startswith('D'))
                passive_trunks.add(physical_edge(tri,rows,i,'A','C').index())
                for pole,when in (('A',time+'+'),('C',time+'-')):
                    native=exact(rows,(pole,site,owner,h))
                    active=exact(rows,(pole,when,*pair))
                    assert physical_edge(tri,rows,active,pole,site)==physical_edge(tri,rows,native,pole,site)
        page_counts[j]=len(stations)
    assert len(passive_trunks)==1
    return dict(unspent_gate_counts=page_counts,side_anchor_path=len(chain)-1,short_rail_degree=degree,boundary_chain_edges=m,new_disk_faces=2*m,retained_green_connector=True,
                common_outer_four_rails=True,native_source_banks=port_banks,final_sphere=tri.isSphere())


if __name__=='__main__':
    print(check([7,2,2,2,2,2,8,5]))
    print(check([7,2,2,2,2,2,8,5],outer_skip=True))
