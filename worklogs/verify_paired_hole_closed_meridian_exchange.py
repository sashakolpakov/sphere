"""Trace two exterior slits on a trunk-and-branch red tree of a twice-punctured disk."""

from verify_closed_double_sided_meridian_exchange import cap_exterior,old_chart,refill_closed
from verify_folded_rear_meridian_seam import triangulation
from verify_local_meridian_fan_edits import R,join
from verify_short_middle_meridian_pillow import short_middle
from verify_sparse_fan_towers import sparse_tower,split

TOTAL=32
PAIRS=((1,20),(8,14))
CUFFS=((*range(2,8),*range(15,20)),tuple(range(9,14)))

SLITS=((5,26),(11,23))

def two_holes(h,*,with_slits=True,archive_branch=True,total=TOTAL,pairs=PAIRS,cuffs=CUFFS,slits=SLITS):
    rim=range(total)
    pole=[('pole',j) for j in range(h+1)]
    cells=sparse_tower([h]*total,pole)
    if with_slits:
        (a,b),(c,d)=slits
        between=split(cells,pole,a,b,a+1,'outer')
        split(cells,between,c,d,c+1,'inner')
    swept={v for pair in pairs for v in pair}
    for a in rim:
        b=(a+1)%total
        cells.append(['mount',pole[-1],a,b])
        if a in swept:
            s='sweep',a
            cells.extend((['mount',s,a,b],['mount',s,a,'bottom'],['mount',s,b,'bottom']))
        else:cells.append(['mount',a,b,'bottom'])
    tri,ports=triangulation(cells)
    for i,c in enumerate(cells):
        sv=[v for v in c if isinstance(v,tuple) and v[0]=='sweep']
        if sv:
            start=sv[0][1]
            tip=next(k for k in (start,start+1) if k in c)
            tri.tetrahedron(i).setDescription(f'lower-branch {start} {c.index(sv[0])} {c.index(tip)}')
        for a in rim:
            b=(a+1)%total
            if 'mount' in c and pole[-1] in c and a in c and b in c:
                roles=tuple(c.index(k) for k in (pole[-1],a,b,'mount'))
                tri.tetrahedron(i).setDescription('material '+' '.join(map(str,(a,*roles))))
            if not ('mount' in c or 'bottom' in c) and a in c and b in c:
                ff=[j for j,v in enumerate(c) if isinstance(v,tuple) and v[-1]==0]
                if len(ff)==1:
                    tri.tetrahedron(i).setDescription(f'front {a} {ff[0]}')
    assert tri.isBall()
    refs=[]
    for a,b in pairs:
        left=ports[frozenset((a,a+1,('sweep',a)))];right=ports[frozenset((b,b+1,('sweep',b)))]
        renamed=[b+1 if k==a else b if k==a+1 else ('sweep',b) if k==('sweep',a) else k for k in left[1]]
        join((left[0],renamed,left[2]),right)
        refs.append((left[0],left[1].index(a),left[1].index(a+1)))
    assert tri.recogniseHandlebody()==len(pairs)
    if not with_slits:return cap_exterior(tri,edge_ref(refs[0]),cuffs)[0]
    upper=[]
    for k,ref in enumerate(refs[:2]):
        edge=short_middle(tri,edge_ref(ref),h+1,genus=len(pairs)) if k==0 or archive_branch else edge_ref(ref)
        em=edge.embedding(0);v=em.vertices()
        upper.append((em.tetrahedron(),v[0],v[1]))
    te,a,b=upper[1];te.setDescription(f'branch-bank {a} {b}')
    return cap_exterior(tri,edge_ref(upper[0]),cuffs)

def edge_ref(record):
    te,a,b=record
    return te.edge(R.Edge3.edgeNumber[a][b])

def exterior_rows(mesh):
    result={}
    for te in mesh.tetrahedra():
        fields=te.description().split()
        if 'on' not in fields:continue
        i=fields.index('on')
        if fields[i+1:i+2]!=['front']:continue
        row,fi=map(int,fields[i+2:])
        # Original outer cone was glued to the front bank by its face opposite 3.
        gl=te.adjacentGluing(3)
        local=next(v for v in range(3) if gl[v]==fi)
        result[row]=(te,local,3)
    return result

def tracks(mesh):
    return {j:edge_ref(row).index() for j,row in exterior_rows(mesh).items()}

def branch_ref(mesh):
    te,=[te for te in mesh.tetrahedra() if 'branch-bank' in te.description().split() and 'on' not in te.description().split()]
    a,b=map(int,te.description().split()[-2:])
    return te,a,b

def check(h,*,return_mesh=False,total=TOTAL,pairs=PAIRS,cuffs=CUFFS,slits=SLITS):
    layout=dict(total=total,pairs=pairs,cuffs=cuffs,slits=slits)
    orig=two_holes(h,with_slits=False,**layout)
    tri,trunk,X=two_holes(h,**layout)
    # All original front rows outside the two paired copies of P and J.
    old_banks={row for pair in pairs for row in pair}
    (a,b),(c,d)=slits
    groups=(set(range(a))|set(range(b,total)),set(range(a,c))|set(range(d,b)),set(range(c,d)))
    groups=tuple(group-old_banks for group in groups)
    assert set.union(*groups)==set(range(total))-old_banks
    def partition(mesh):
        hit=tracks(mesh)
        ids=[]
        for group in groups:
            vals={hit[j] for j in group};assert len(vals)==1
            ids.append(vals.pop())
        return ids
    initial=partition(tri);assert len(set(initial))==3
    mesh,_=refill_closed(tri,trunk,X,h,return_mesh=True)
    outer,middle,other=partition(mesh)
    assert outer==other and middle!=outer
    rows=exterior_rows(mesh)
    _,_,ix=rows[0]
    X=rows[0][0].vertex(ix).index()
    branch=edge_ref(branch_ref(mesh)); chart,names=old_chart(branch,X)
    xt=next(te for te in mesh.tetrahedra() if te.index() in chart
            and any(te.edge(i).index()==middle for i in range(6)))
    anchor=next(em for em in branch.embeddings() if em.tetrahedron()!=xt)
    bank=anchor.tetrahedron(),anchor.vertices()[0],anchor.vertices()[1]
    xr=rows[0][0]
    assert mesh.pachner(xt)
    newcells={te.index() for te in list(mesh.tetrahedra())[-4:]}
    bead,=[v.index() for v in mesh.vertices() if {e.tetrahedron().index() for e in v.embeddings()}==newcells]
    final,_=refill_closed(mesh,edge_ref(bank),xr.vertex(ix).index(),h,auxiliary=bead,return_mesh=True)
    l,m,r=partition(final)
    assert l==r and l!=m
    assert final.size()-orig.size()==16
    if return_mesh:return final
    return orig.size(),tri.size(),final.size(),final.edge(l).degree(),final.edge(m).degree()

if __name__=='__main__':
    for h in (1,2,3,5):
        print(h,*check(h))
