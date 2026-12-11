"""Calibrate the signed later-meridian correction and the two physical probe shores."""

from itertools import pairwise

from verify_sparse_rear_hub_reset import R,access_chart,contract,grow,mark_vertices
from verify_released_disk_marked_bypass import bypass


def sign_test():
    base,=access_chart(16,10,finish=lambda mesh,_:(mesh,))
    groups=base.markedHomology()
    rows={te.description():te for te in base.tetrahedra()}
    def class_of(word):
        vector=R.VectorInt(base.countEdges())
        for name,a,b in word:
            te=rows[name]
            j=R.Edge3.edgeNumber[a][b]
            edge=te.edge(j).index()
            sign=1 if te.edgeMapping(j)[0]==a else -1
            vector[edge]=vector[edge].longValue()+sign
        return groups.snfRep(vector)[0].longValue()
    clockwise=class_of([(f'mount {i}',2,3) for i in range(2,6)])
    assert abs(clockwise)==1
    for red,green,expected in ((8,9,0),(8,12,1),(12,14,0),(12,8,-1)):
        outer=([(f'mount {i}',2,3) for i in range(red,green)] if red<green else
               [(f'mount {i}',3,2) for i in range(red-1,green-1,-1)])
        for r,rz in (('front',1),('rear',0)):
            for g,gz in (('front',1),('rear',0)):
                cycle=[(f'{g} {green}',2,gz),(f'{r} {red}',rz,2),*outer]
                assert class_of(cycle)==-expected*clockwise


def next_shores():
    n,old_green=48,25
    old,disk,fixed,arms=access_chart(n,old_green)
    mesh,support,path,kept=bypass(old,disk,fixed,arms,rear_pillow=False,exit_index=0)
    table={te.description():mesh.tetrahedron(kept[te.index()])
           for te in old.tetrahedra() if te.description() and te.index() in kept}
    def ends(e):
        return {e.vertex(k).index() for k in (0,1)}
    z,w=(table['rear 8'].vertex(k).index() for k in (0,1))
    t,=ends(support)-{z}
    wt,=[e for e in mesh.edges() if ends(e)=={w,t}]
    mark,table=contract(mesh,wt,[mesh.edge(i) for i in path],table)
    z,w=(table['rear 8'].vertex(k).index() for k in (0,1))
    rear={table[f'rear {i}'].edge(0).index() for i in (8,old_green+1)}
    opposite=[{em.tetrahedron().vertex(em.vertices()[k]).index()
               for em in mesh.edge(e).embeddings() for k in (2,3)} for e in rear]
    allowed=set.intersection(*opposite)&set(mark_vertices(mark))
    pw,=[e for e in mesh.edges() if w in ends(e) and ends(e)&allowed and e.degree()==4]
    mark,table=contract(mesh,pw,mark,table)
    vertices=set(mark_vertices(mark))
    # The archived red, short private cuff arc, new green and outer material
    # arc are all physically present. Only the private green join has opened.
    red=next(k for k in table if k.startswith('archived red'))
    d,c=map(int,red.split()[-2:])
    pieces=[(red,d,c),('mount 5',3,2),('green final bank',1,0),
            *[(f'mount {i}',3,2) for i in range(old_green-1,6,-1)]]
    arcs=[(table[name].vertex(a).index(),table[name].vertex(b).index()) for name,a,b in pieces]
    assert [i for i,(a,b) in enumerate(pairwise(arcs+[arcs[0]])) if a[1]!=b[0]]==[1]
    assert not {v for pair in arcs for v in pair}&vertices
    z=table['rear 8'].vertex(0).index()
    assert z not in vertices
    def direction(name,p,v):
        return table[name].edge(R.Edge3.edgeNumber[p][v])
    br=direction('rear 5',0,2)
    bf=direction('front 4',1,3)
    bc=direction('rear 5',0,3)
    dr=direction('front 0',1,3)
    dg=direction(f'front {old_green}',1,2)
    def common_triangle(a,b):
        return any(a==face.edge(i) and b==face.edge(j)
                   for em in a.embeddings() for k in (2,3) for face in [em.tetrahedron().triangle(em.vertices()[k])]
                   for i in range(3) for j in range(3))
    assert common_triangle(br,bc) and common_triangle(bc,dr) and common_triangle(bf,dg)

    for left,new_green in ((8,20),(8,30),(30,12),(30,40),(38,18),(38,28)):
        tri=R.Triangulation3(mesh)
        rows={name:tri.tetrahedron(te.index()) for name,te in table.items()}
        mid=left+3
        shape=[('w',mid),('w',new_green),(mid,mid-1),(mid-1,mid-2),(mid-2,left),
               (mid,mid+1),(mid+1,mid+2),(mid+2,mid+3)]
        frozen={}
        for a,b in shape:
            k=b if a=='w' else min(a,b)
            ai=1 if a=='w' else 2+(a!=k)
            bi=2+(b!=k)
            frozen[a,b]=rows[f'rear {k}'],0,ai,bi,6-ai-bi
        terminal=grow(tri,shape,frozen).vertex(3).index()
        zp=rows['rear 8'].vertex(0)
        chosen=set()
        for tip in (new_green,left+4):
            f=rows[f'front {tip}']
            zv=f.edge(R.Edge3.edgeNumber[1][2])
            chosen.add(f.triangle(3).index())
            need={terminal,zp.index(),f.vertex(2).index()}
            chosen.update(face.index() for em in zv.embeddings() for k in (2,3)
                          for face in [em.tetrahedron().triangle(em.vertices()[k])]
                          if {face.vertex(j).index() for j in range(3)}==need)
        assert len(chosen)==4
        surf=zp.buildLink(); inc=zp.buildLinkInclusion()
        wall=set(); directions={}
        for f in surf.triangles():
            te=tri.tetrahedron(inc.tetImage(f.index()));p=inc.facetPerm(f.index())
            for j in range(3):
                if te.triangle(p[j]).index() in chosen:wall.add(f.edge(j).index())
                directions[te.edge(R.Edge3.edgeNumber[p[3]][p[j]]).index()]=f.vertex(j).index()
        assert len(wall)==4
        unseen={f.index() for f in surf.triangles()};sides=[]
        while unseen:
            queue=[next(iter(unseen))];side=set()
            while queue:
                i=queue.pop()
                if i not in unseen:continue
                unseen.remove(i);f=surf.triangle(i)
                side.update(f.vertex(j).index() for j in range(3))
                queue.extend(f.adjacentTriangle(j).index() for j in range(3) if f.edge(j).index() not in wall)
            sides.append(side)
        assert len(sides)==2
        def shore(name,p,v):
            f=rows[name]; eid=f.edge(R.Edge3.edgeNumber[p][v]).index()
            flags=[j for j,side in enumerate(sides) if directions[eid] in side]
            assert len(flags)==1
            return flags[0]
        sr=shore('rear 5',0,2);sg=shore('front 4',1,3)
        assert sr==shore('front 0',1,3) and sg==shore(f'front {old_green}',1,2)
        assert (sr!=sg)==(min(mid,new_green)<old_green<max(mid,new_green))


if __name__=='__main__':
    sign_test()
    next_shores()
    print('16 oriented meridian evaluations and 6 true subsequent slit partitions verified')
