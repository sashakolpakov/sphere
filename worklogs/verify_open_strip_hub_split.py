"""Boundary-exact check of the open alternating strip with retained W end frames."""
from collections import defaultdict
import regina as R
from verify_alternating_edge_path_split import sector
from verify_doubled_fan_pair_merger import join_named


def build(lengths, new, *, classes=None):
    q=len(lengths)
    assert q>=1 and min(lengths)>=1
    classes=list(classes) if classes is not None else [i%2 for i in range(q)]
    assert len(classes)==q and all(c in (0,1) for c in classes)
    paths=[[f'v{i}']+[f'x{i}.{j}' for j in range(1,size)]+[f'v{i+1}']
           for i,size in enumerate(lengths)]
    tri=R.Triangulation3(); names=[]
    def piece(cells):
        groups=defaultdict(list)
        for cell in cells:
            i=tri.size();tri.newTetrahedron();names.append(cell)
            for f in range(4):
                groups[tuple(sorted(cell[:f]+cell[f+1:]))].append((i,f))
        out={}
        for face,occ in groups.items():
            assert len(occ) in (1,2)
            if len(occ)==2:join_named(tri,names,*occ)
            else:out[face]=occ[0]
        return out
    portions=[piece(sector(path,new,classes[i]==0)) for i,path in enumerate(paths)]
    radial=['P','W0','T','W1','M'] if new else ['P','W','M']
    for i in range(1,q):
        for a,b in zip(radial,radial[1:]):
            face=tuple(sorted([a,b,f'v{i}']))
            join_named(tri,names,portions[i-1].pop(face),portions[i].pop(face))
    if new:
        cap=piece([['W',a,b,end] for end in ('v0',f'v{q}')
                   for a,b in zip(radial,radial[1:])])
        for part,end in ((portions[0],'v0'),(portions[-1],f'v{q}')):
            for a,b in zip(radial,radial[1:]):
                face=tuple(sorted([a,b,end]))
                join_named(tri,names,part.pop(face),cap.pop(face))
        portions.append(cap)
    boundary={}
    for part in portions:
        for key,occ in part.items():
            assert key not in boundary
            boundary[key]=occ
    assert tri.isValid() and tri.isOrientable() and tri.isBall()
    by_name={};inverse={};physical_boundary={}
    for i,row in enumerate(names):
        tet=tri.tetrahedron(i)
        for v,label in enumerate(row):
            true=tet.vertex(v).index()
            assert by_name.setdefault(label,true)==true
            assert inverse.setdefault(true,label)==label
    for face,(i,f) in boundary.items():
        tet=tri.tetrahedron(i)
        assert tet.adjacentTetrahedron(f) is None
        for a in face:
            for b in face:
                if a>=b:continue
                edge=tet.edge(R.Edge3.edgeNumber[names[i].index(a)][names[i].index(b)]).index()
                assert physical_boundary.setdefault((a,b),edge)==edge
    assert len(set(physical_boundary.values()))==len(physical_boundary)
    return tri,names,boundary,paths


def check(lengths, *, classes=None):
    classes=list(classes) if classes is not None else [i%2 for i in range(len(lengths))]
    old,_,old_boundary,_=build(lengths,False)
    new,names,new_boundary,paths=build(lengths,True,classes=classes)
    assert set(old_boundary)==set(new_boundary)
    assert new.size()-old.size()==4*len(lengths)+8
    def neighbours(label):
        return {v for row in names if label in row for v in row if v!=label}
    all_sites={v for path in paths for v in path}
    coarse={path[0] for path in paths}|{paths[-1][-1]}
    assert neighbours('T') & all_sites==coarse
    assert neighbours('W') & all_sites=={'v0',f'v{len(lengths)}'}
    for i,path in enumerate(paths):
        for v in path[1:-1]:
            seen=neighbours(v)
            assert ('W0' if classes[i]==0 else 'W1') in seen
            assert not seen & {'W','T',('W1' if classes[i]==0 else 'W0')}
    return dict(coarse_edges=len(lengths),fine_edges=sum(lengths),old=old.size(),
                new=new.size(),surplus=new.size()-old.size(),boundary_faces=len(new_boundary))


if __name__=='__main__':
    for lengths in ([1],[5],[1,7],[3,2,9],[2,11,4,37,3,8]):
        print(check(lengths))
    import sys
    if '--all-classes' in sys.argv:
        from itertools import product
        checked=0
        for q in range(1,6):
            for classes in product((0,1),repeat=q):
                check([2,5,3,7,4][:q],classes=classes)
                checked+=1
        print(dict(arbitrary_class_words_checked=checked))
