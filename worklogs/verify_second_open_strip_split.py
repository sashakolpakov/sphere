"""Graft two real second-generation strip fills, protecting sibling and archive links."""
from collections import defaultdict
import regina as R

from verify_doubled_fan_pair_merger import join_named
from verify_open_strip_hub_split import build
from verify_refined_opposite_page import class_zero, fold_page, audit_registers, split_child_trunks


def graft(tri,rows,removed,template,new_rows):
    keep = {old:i for i,old in enumerate(i for i in range(tri.size()) if i not in removed)}
    offset = len(keep)
    out = R.Triangulation3()
    for _ in range(offset):
        out.newTetrahedron()
    out.insertTriangulation(template)
    names = [rows[old] for old in keep]+new_rows
    outer = {}
    for old,i in keep.items():
        tet = tri.tetrahedron(old)
        for f in range(4):
            neighbour = tet.adjacentTetrahedron(f).index()
            if neighbour in removed:
                key = frozenset(rows[old][:f]+rows[old][f+1:])
                assert key not in outer
                outer[key] = (i,f)
            elif out.tetrahedron(i).adjacentTetrahedron(f) is None:
                out.tetrahedron(i).join(f,out.tetrahedron(keep[neighbour]),tet.adjacentGluing(f))
    for i,row in enumerate(new_rows):
        for f in range(4):
            if template.tetrahedron(i).adjacentTetrahedron(f) is None:
                key = frozenset(row[:f]+row[f+1:])
                join_named(out,names,(offset+i,f),outer.pop(key))
    assert not outer and out.isValid() and out.isOrientable() and out.isClosed() and out.isSphere()
    return out,names,keep


def link_signature(tri,rows,index,label):
    tet = tri.tetrahedron(index)
    i,j = [rows[index].index(x) for x in label]
    edge = tet.edge(R.Edge3.edgeNumber[i][j])
    word = [rows[e.simplex().index()][e.vertices()[2]] for e in edge.embeddings()]
    return min(tuple(w[k:]+w[:k]) for w in (word,word[::-1]) for k in range(len(w)))


def archive_boundary(tri,names,support):
    local=R.Triangulation3()
    ids={old:new for new,old in enumerate(sorted(support))}
    for _ in ids:
        local.newTetrahedron()
    boundary=[]
    for i,j in ids.items():
        old=tri.tetrahedron(i)
        for f in range(4):
            neighbour=old.adjacentTetrahedron(f).index()
            if neighbour in support:
                if local.tetrahedron(j).adjacentTetrahedron(f) is None:
                    local.tetrahedron(j).join(f,local.tetrahedron(ids[neighbour]),old.adjacentGluing(f))
            else:
                boundary.append(names[i][:f]+names[i][f+1:])
    assert local.isValid() and local.isBall() and len(boundary)==14
    return boundary


def check(widths,selected):
    tri,names,paths = class_zero(widths,reduce=True)
    for k in range(2,len(paths),2):
        tri,names,_ = fold_page(tri,names,paths,k,reduce=True)
    split = split_child_trunks(tri,names,paths)
    charts = []
    supports = []
    sides = audit_registers(tri,names,paths,charts=charts,supports=supports)
    assert supports[0].isdisjoint(supports[1])
    for support in supports:
        archive_boundary(tri,names,support)
    cells = [[tri.tetrahedron(i).vertex(j).index() for j in range(4)] for i in range(tri.size())]
    original = tri.size()
    by_set = defaultdict(list)
    for i,row in enumerate(cells):
        by_set[frozenset(row)].append(i)
    def sheet(p,w,b,rim):
        indices = []
        for l,r in zip(rim,rim[1:]):
            for z in (p,b):
                i, = by_set[frozenset((z,w,l,r))]
                indices.append(i)
        return set(indices)
    protected = []
    other = 1-selected
    poles,arms = charts[other]
    rim = [v for arm in arms for v in arm]
    a,up,b,um,c = poles
    sibling = sheet(a,up,b,rim) | sheet(c,um,b,rim)
    for rail in sides[other]['active_rail_ids']+[sides[other]['passive_trunk'],split['archive_rail']]:
        emb = tri.edge(rail).embedding(0)
        i = emb.simplex().index()
        u,v = [cells[i][emb.vertices()[pos]] for pos in (0,1)]
        protected.append((i,(u,v),link_signature(tri,cells,i,(u,v))))
    poles,arms = charts[selected]
    a,up,b,um,c = poles
    rim = [v for arm in arms for v in arm]
    first = sheet(a,up,b,rim)
    second = sheet(c,um,b,rim)
    assert first.isdisjoint(second) and sibling.isdisjoint(first|second)
    for l,r in zip(rim,rim[1:]):
        i, = by_set[frozenset((up,b,l,r))]
        j, = by_set[frozenset((um,b,l,r))]
        assert tri.tetrahedron(i).adjacentTetrahedron(cells[i].index(up)).index()==j
    ends = [0]+[rim.index(arm[len(arm)//2]) for arm in arms]+[len(rim)-1]
    lengths = [j-i for i,j in zip(ends,ends[1:])]
    template,new_names,_,pieces = build(lengths,True)
    fresh = 1+max(v for row in cells for v in row)
    for p,w,indices in ((a,up,first),(c,um,second)):
        if p==c:
            indices = {keep[i] for i in indices}
        translate = dict(P=p,M=b,W=w,W0=fresh,W1=fresh+1,T=fresh+2)
        fresh+=3
        for i,part in enumerate(pieces):
            translate.update(zip(part,rim[ends[i]:ends[i+1]+1]))
        rows = [[translate[z] for z in row] for row in new_names]
        tri,cells,keep = graft(tri,cells,indices,template,rows)
        protected = [(keep[i],uv,word) for i,uv,word in protected]
        sibling = {keep[i] for i in sibling}
        for i,uv,word in protected:
            assert link_signature(tri,cells,i,uv)==word
    assert tri.size()-original==2*(4*len(lengths)+8)
    return dict(selected=selected,before=original,after=tri.size(),coarse_lengths=lengths,
                untouched_sibling_cells=len(sibling),checked_complete_rail_links=len(protected))


if __name__=='__main__':
    print(check([3,7,4,5,11,8,5,9],0))
