"""Occurrence-preserving stellar refinements and open temporal grafts used by the binding tests."""
from itertools import combinations
import regina as R
from verify_doubled_fan_pair_merger import replace_patch
from verify_forced_switch_port_order import actual
from verify_inherited_guard_cleanup import template
from verify_second_open_strip_split import graft

def starface(tri,rs,t,face,labname,newlab):
    face=tri.tetrahedron(t).triangle(next(j for j,x in enumerate(rs[t]) if x not in face))
    cells=[e.simplex().index() for e in face.embeddings()]
    num=actual(tri);code=tri.countVertices()
    new=[];names=[]
    for t in cells:
        for z in labname:
            new.append([code if x==z else num[t][j] for j,x in enumerate(rs[t])])
            names.append([newlab if x==z else x for x in rs[t]])
    tri,_,_=replace_patch(tri,num,cells,new)
    rs=[row for t,row in enumerate(rs) if t not in cells]+names
    assert tri.isSphere()
    return tri,rs
def cutstage(tri,rs,rim,points):
    pos=[0]+[rim.index(x) for x in points]+[len(rim)-1]
    pieces=[rim[a:b+1] for a,b in zip(pos,pos[1:])]
    num=actual(tri);ns={}
    for side,ext in (('+','A'),('-','C')):
        hits=[i for i,row in enumerate(rs) if set(row)=={ext,'U'+side,*rim[:2]}]
        assert len(hits)==1,hits
        i=hits[0]
        ns[ext]=num[i][rs[i].index(ext)];ns['oldU'+side]=num[i][rs[i].index('U'+side)]
    bsite,=[i for i,row in enumerate(rs) if 'U+' in row and set(rim[:2])<=set(row) and any(z.startswith('B') for z in row) and num[i][row.index('U+')]==ns['oldU+']]
    bname,=[z for z in rs[bsite] if z.startswith('B')]
    ns['B']=num[bsite][rs[bsite].index(bname)]
    for k,x in enumerate(rim):
        a,b=rim[min(k,len(rim)-2):min(k,len(rim)-2)+2]
        i,=[i for i,row in enumerate(rs) if set(row)=={'A','U+',a,b} and num[i][row.index('U+')]==ns['oldU+']]
        ns[x]=num[i][rs[i].index(x)]
    support=set()
    for side,ext in (('+','A'),('-','C')):
        for a,b in zip(rim,rim[1:]):
            for zz in (ext,'B'):
                want={ns[zz],ns['oldU'+side],ns[a],ns[b]}
                i,=[i for i,nr in enumerate(num) if set(nr)==want]
                support.add(i)
    tpl,lib=template(pieces);fresh=tri.countVertices()
    for word in sorted({z for row in lib for z in row}-set(ns)):
        ns[word]=fresh;fresh+=1
    tri,_,keep=graft(tri,num,support,tpl,[[ns[z] for z in row] for row in lib])
    def old(x):return 'old'+x if x.startswith(('U','V','B','T','event','old')) else x
    rs=[[old(x) for x in row] for i,row in enumerate(rs) if i in keep]+lib
    return tri,rs,pieces
def edge_star(tr, rows, edge, x, y, new_label):
    patch={em.simplex().index() for em in edge.embeddings()}
    out=R.Triangulation3();slots={}; outrows=[]
    for i,row in enumerate(rows):
        for drop in ((x,y) if i in patch else (None,)):
            slots[i,drop]=out.size();out.newTetrahedron();outrows.append([new_label if z==drop else z for z in row])
    for i,tet in enumerate(tr.tetrahedra()):
        for f in range(4):
            nei=tet.adjacentTetrahedron(f).index();perm=tet.adjacentGluing(f);g=perm[f]
            if (i,f)>(nei,g):continue
            def desc(t,f):
                if t not in patch:return [None]
                return [rows[t][f]] if rows[t][f] in (x,y) else [x,y]
            for a,b in zip(desc(i,f),desc(nei,g),strict=True):
                out.tetrahedron(slots[i,a]).join(f,out.tetrahedron(slots[nei,b]),perm)
    for i in patch:
        a,b=rows[i].index(x),rows[i].index(y)
        out.tetrahedron(slots[i,x]).join(b,out.tetrahedron(slots[i,y]),R.Perm4(a,b))
    assert out.isSphere()
    return out,outrows



def subdivide_face(tri, rows, t, f, tag):
    face=tri.tetrahedron(t).triangle(f)
    sides={em.simplex().index():em.vertices()[3] for em in face.embeddings()}
    assert len(sides)==2
    out=R.Triangulation3(); cells={}; words=[]
    for t,row in enumerate(rows):
        omitted=sides.get(t)
        drops=[k for k in range(4) if k!=omitted] if omitted is not None else [None]
        for k in drops:
            cells[t,k]=out.newTetrahedron()
            words.append([tag if i==k else v for i,v in enumerate(row)])
    for t,tt in enumerate(tri.tetrahedra()):
        for f in range(4):
            s=tt.adjacentTetrahedron(f).index();p=tt.adjacentGluing(f);g=p[f]
            if (t,f)>(s,g):continue
            if sides.get(t)==f:
                assert sides[s]==g
                for j in range(4):
                    if j!=f:cells[t,j].join(f,cells[s,p[j]],p)
            else:
                j=f if t in sides else None;k=g if s in sides else None
                cells[t,j].join(f,cells[s,k],p)
    for t,f in sides.items():
        for i,j in combinations([j for j in range(4) if j!=f],2):
            cells[t,i].join(j,cells[t,j],R.Perm4(i,j))
    assert out.isSphere()
    return out,words
