"""Parameter-boundary extraction, oriented bV rewiring, and coned reassembly.

These are combinatorial helpers. A spherical parameter boundary does not certify
that reattaching the unchanged exterior has spherical vertex links.
"""
from collections import defaultdict
import regina as R

def extract(tr,ids,cut):
    out=R.Triangulation3()
    cells={i:out.newTetrahedron() for i in sorted(ids)}
    for i,t in cells.items():
        old=tr.tetrahedron(i)
        for f in range(4):
            adj=old.adjacentTetrahedron(f)
            if adj is None or adj.index() not in ids or (i,f) in cut: continue
            if t.adjacentTetrahedron(f) is None:
                t.join(f,cells[adj.index()],old.adjacentGluing(f))
    return out,cells

def boundary(tr,cells,labels):
    faces=[]; edges=defaultdict(list); ori={0:1}; pending=[tr.tetrahedron(0)]
    while pending:
        t=pending.pop()
        for f in range(4):
            u=t.adjacentTetrahedron(f)
            if u is None:continue
            s=-ori[t.index()]*t.adjacentGluing(f).sign()
            if u.index() in ori:assert ori[u.index()]==s
            else:ori[u.index()]=s;pending.append(u)
    for oldidx,t in cells.items():
        for f in range(4):
            if t.adjacentTetrahedron(f) is not None:continue
            ids=[j for j in range(4) if j!=f];idx=len(faces)
            faces.append((oldidx,f,ids))
            for k in range(3):
                uv=[ids[j] for j in range(3) if j!=k]
                en=R.Edge3.edgeNumber[uv[0]][uv[1]]
                p=t.edgeMapping(en); endpoints=[ids.index(p[j]) for j in range(2)]
                edges[t.edge(en).index()].append((idx,k,endpoints))
    rails=[]
    for e,occ in edges.items():
        assert len(occ)==2
        fi,k,ep=occ[0];oi,f,ids=faces[fi]
        if {labels[oi][ids[j]] for j in ep}!={'b','V'}:continue
        signed=[]
        for fi,k,ep in occ:
            oi,f,ids=faces[fi];c=labels[oi]
            bi=next(j for j in range(3) if c[ids[j]]=='b')
            vi=next(j for j in range(3) if c[ids[j]]=='V')
            missing=next(j for j in range(3) if j not in (bi,vi))
            p=[bi,vi,missing]
            sign=(-1)**sum(p[x]>p[y] for x in range(3) for y in range(x+1,3))
            signed.append((ori[cells[oi].index()]*(-1)**f*sign,(fi,k,[bi,vi])))
        assert {s for s,_ in signed}=={-1,1}
        rails.append((e,dict(signed)[1],dict(signed)[-1]))
    return faces,edges,rails

def sphere_boundary(faces,edges,rails,turn):
    s=R.Triangulation2();ts=[s.newTriangle() for _ in faces]
    changed={e for e,_,_ in rails}
    pairs=[tuple(o) for e,o in edges.items() if e not in changed]
    for i,(e,plus,minus) in enumerate(rails):
        pairs.append((plus,rails[(i+turn)%len(rails)][2]))
    for (i,k,p),(j,l,q) in pairs:
        perm=[None]*3;perm[k]=l
        for x,y in zip(p,q):perm[x]=y
        ts[i].join(k,ts[j],R.Perm3(*perm))
    return s

def reassemble(old,cells,faces,sphere):
    result=R.Triangulation3(); kept={i:result.newTetrahedron() for i in range(old.size()) if i not in cells}
    cones=[result.newTetrahedron() for _ in faces]
    slots={(i,f):j for j,(i,f,_) in enumerate(faces)}
    for i in range(sphere.size()):
        t=sphere.triangle(i)
        for k in range(3):
            if cones[i].adjacentTetrahedron(k+1) is not None:continue
            u=t.adjacentTriangle(k);p=t.adjacentGluing(k)
            cones[i].join(k+1,cones[u.index()],R.Perm4(0,*(p[j]+1 for j in range(3))))
    for i,t in kept.items():
        ot=old.tetrahedron(i)
        for f in range(4):
            if t.adjacentTetrahedron(f) is not None:continue
            u=ot.adjacentTetrahedron(f);p=ot.adjacentGluing(f);g=p[f]
            if u.index() in kept:t.join(f,kept[u.index()],p)
            else:
                j=slots[u.index(),g];ids=faces[j][2]
                perm=[0 if z==f else ids.index(p[z])+1 for z in range(4)]
                t.join(f,cones[j],R.Perm4(*perm))
    for i,(oi,f,ids) in enumerate(faces):
        if cones[i].adjacentTetrahedron(0) is not None:continue
        ot=old.tetrahedron(oi);u=ot.adjacentTetrahedron(f);p=ot.adjacentGluing(f)
        j=slots[u.index(),p[f]];other=faces[j][2]
        cones[i].join(0,cones[j],R.Perm4(0,*(other.index(p[z])+1 for z in ids)))
    return result,kept,cones

