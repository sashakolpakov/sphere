"""Whole-sphere audit of the slit reset with the selected owners identified.

The desired rail merger creates a torus ideal vertex, not a sphere. This checker
records that distinction, including the unchanged reference-owner incidences.
"""
from collections import defaultdict
from itertools import combinations
import regina as R
from verify_closed_seed_pair_cleanup import build_clean_pair, named_edge
from verify_owner_pair_compression import compress_owner_path
from slit_boundary_tools import extract, boundary, sphere_boundary

def rebuild(old,cells,faces,sphere,rank):
    result=R.Triangulation3();kept={i:result.newTetrahedron() for i in range(old.size()) if i not in cells and i!=rank.index()}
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
        if u==rank:
            assert p[f] in (0,1)
            otherf=1-p[f]
            p=rank.adjacentGluing(otherf)*R.Perm4(0,1)*p
            u=rank.adjacentTetrahedron(otherf)
        j=slots[u.index(),p[f]];other=faces[j][2]
        cones[i].join(0,cones[j],R.Perm4(0,*(other.index(p[z])+1 for z in ids)))
    return result,kept,cones

def reset_existing(tr, rank, target_name, labels, turn=-1, slit_side=0):
    """Use the six E-flanks and one complete ordinary target star of the current carrier."""
    e=rank.edge(R.Edge3.edgeNumber[2][3])
    ids={x.simplex().index() for x in e.embeddings() if x.simplex()!=rank}
    ids.update(t.index() for t in tr.tetrahedra() if target_name in labels[t.index()])
    choices=[]
    for i in sorted(ids):
        t=tr.tetrahedron(i);c=labels[i]
        if sorted(c)!=['V','V','b',target_name]:continue
        for f in range(4):
            if c[f]=='V':
                u=t.adjacentTetrahedron(f);p=t.adjacentGluing(f)
                choices.append({(i,f),(u.index(),p[f])})
    cut=choices[slit_side]
    block,cells=extract(tr,ids,cut)
    assert block.size()==14 and block.isBall()
    faces,edges,rails=boundary(block,cells,labels)
    assert len(faces)==20 and len(rails)==3
    surface=sphere_boundary(faces,edges,rails,turn)
    assert surface.isValid() and surface.isOrientable()
    out,kept,cones=rebuild(tr,cells,faces,surface,rank)
    return dict(tri=out,kept=kept,cones=cones,faces=faces,boundary=surface,support_size=block.size())


def build_reset(count, left, right, turn=-1, slit_side=0):
    tr,data,native,cycle=build_clean_pair(count,left,right)
    rank=compress_owner_path(tr,data[left],data[right])
    names={t.vertex(k).index():v for t,n in native.values() for k,v in enumerate(n)}
    for i,d in enumerate(data):
        if i not in (left,right):names[d[0]['R'].vertex(1).index()]='X'+str(i)
    labels={t.index():[names[t.vertex(j).index()] for j in range(4)] for t in tr.tetrahedra()}
    result=reset_existing(tr,rank,'w'+str(left),labels,turn,slit_side)
    out,kept,cones=result['tri'],result['kept'],result['cones']
    hits=[]
    for i in range(count):
        if i in (left,right):continue
        oldid=data[i][0]['S1'].index();t=kept[oldid]
        hits.append((i,t.edge(R.Edge3.edgeNumber[0][1]).index()))
        rt = kept[data[i][0]['R'].index()]
        assert rt.edge(R.Edge3.edgeNumber[0][1]).degree() == 1
        other = kept[data[i][0]['S2'].index()]
        assert other.edge(R.Edge3.edgeNumber[0][1]) == t.edge(R.Edge3.edgeNumber[0][1])
    owners=[]
    for i in range(count):
        ot,n=native['a','H',cycle.index('g'+str(i))]
        owners.append(kept[ot.index()].vertex(n.index('g'+str(i))).index())
    b = next(kept[t.index()].vertex(n.index("b")).index() for t,n in native.values() if "b" in n and t.index() in kept)
    live_seeds = {i: ({k: kept[t.index()] for k,t in seed[0].items()}, seed[1])
                  for i, seed in enumerate(data) if i not in (left, right)}
    return dict(result, live_seeds=live_seeds, labels=labels, owners=owners, b=b, unused_rails=hits)


def check_reset(count, left, right, turn=-1, slit_side=0):
    data = build_reset(count, left, right, turn, slit_side)
    tri, owners = data['tri'], data['owners']
    assert data['support_size'] == 14
    assert tri.isValid() and tri.isOrientable()
    assert owners[left] == owners[right]
    assert len(set(owners)) == count - 1
    assert all(owners[i] != owners[left] for i in range(count) if i not in (left, right))
    if turn == -1:
        assert tri.countComponents() == 2 and tri.eulerCharTri() == 1
        assert len({edge for _, edge in data['unused_rails']}) <= 1
        ideal = [v for v in tri.vertices() if v.isIdeal()]
        assert len(ideal) == 1 and ideal[0].linkType() == R.Vertex3.Link.Torus
        pieces = tri.triangulateComponents()
        compact, bubble = sorted(pieces, key=lambda t: t.size(), reverse=True)
        assert bubble.isSphere()
        assert compact.isSolidTorus()
    else:
        assert tri.isClosed() and tri.isSphere()
    return data

if __name__ == '__main__':
    for left, right in combinations(range(5), 2):
        for slit_side in (0, 1):
            check_reset(5, left, right, -1, slit_side)
            check_reset(5, left, right, 1, slit_side)
    check_reset(20, 0, 13)
    print('Verified 40 five-seed reset variants and a separated pair in a 20-seed bank.')
    print('Desired rail merger: solid-torus interior plus disposable sphere; owner equality retained.')
