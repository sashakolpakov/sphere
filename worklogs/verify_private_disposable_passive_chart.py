"""Construct a bounded private passive socket with a transverse source curve."""
from collections import defaultdict
import regina as R
from verify_doubled_fan_pair_merger import join_named
from verify_open_pair_bridge import physical_edge


def face_cells(row,skip):
    return row[:skip]+row[skip+1:]


def chart(paths, refined, *, pillow=False):
    poles=['A','u','b','v','C']
    names=[];tri=R.Triangulation3()
    def piece(cells):
        sides=defaultdict(list)
        for row in cells:
            i=tri.size();tri.newTetrahedron();names.append(row)
            for j in range(4):
                sides[frozenset(face_cells(row,j))].append((i,j))
        rim={}
        for f,g in sides.items():
            if len(g)==2: join_named(tri,names,*g)
            else:
                assert len(g)==1
                rim[f]=g[0]
        return rim
    def attach(left,right,faces):
        for f in faces:join_named(tri,names,left.pop(f),right.pop(f))
    def cone(page,v):
        return [[v]+r for r in page if v not in r]
    def star_triangles(page,face,v):
        return [f for f in page if set(f)!=set(face)]+[[v,face[i],face[(i+1)%3]] for i in range(3)]
    def suspend(path,u,v):
        return [[z,a,b] for z in [u,v] for a,b in zip(path,path[1:])]
    outer_rim=[]
    for j,I in enumerate(paths):
        shell=suspend(I,'A','C')+suspend(poles,I[0],I[-1])
        if not refined:
            rim=piece([[a,b,c,d] for a,b in zip(poles,poles[1:]) for c,d in zip(I,I[1:])])
        else:
            l,g,r=I[1:4];p='L'+str(j)
            aperture=[['A','C',l],['A','C',r]]
            inside=suspend([l,g,r],'A','C')
            remove={frozenset(f) for f in inside}
            cap=star_triangles(aperture,aperture[0],p)
            outside=[f for f in shell if frozenset(f) not in remove]+cap
            out=piece(cone(outside,'u'))
            # The two cells on the inside of the aperture share ACg.
            if pillow:
                pin=p+'.in'; m='m'+str(j)
                inside_cap=[[pin if z==p else z for z in f] for f in cap]
                inner=piece(cone(inside_cap,g))
                shared=star_triangles([['A',l,r],['C',l,r]],['C',l,r],m)
                halves=[]
                for ends,tips,ref in ((out,cap,p),(inner,inside_cap,pin)):
                    cells=[[ref,'A','C',r],[ref,'A',l,r]]+cone(shared[1:],ref)
                    half=piece(cells)
                    attach(ends,half,[frozenset(f) for f in tips])
                    halves.append(half)
                attach(*halves,[frozenset(f) for f in shared])
                assert all(not h for h in halves)
            else:
                inner=piece(cone(cap,g))
                attach(out,inner,[frozenset(v) for v in cap])
            assert not set(out)&set(inner)
            rim=out|inner
            def edges(a,b):
                return {physical_edge(tri,names,i,a,b).index() for i,row in enumerate(names) if {a,b}<=set(row)}
            if pillow:
                assert all(len(edges(a,b))==1 for a,b in zip(('u',p,m,pin),(p,m,pin,g)))
            else:
                assert len(edges('u',p))==len(edges(p,g))==1
        outer_rim.append(rim)
    for j in range(1,len(paths)):
        point=paths[j][0]
        attach(outer_rim[j-1],outer_rim[j],[frozenset((p,q,point)) for p,q in zip(poles,poles[1:])])
    assert tri.isValid() and tri.isOrientable() and tri.isBall()
    bound=[f for page in outer_rim for f in page]
    assert len(bound)==len(set(bound))
    if refined:
        ac={physical_edge(tri,names,i,'A','C').index() for i,row in enumerate(names) if {'A','C'}<=set(row)}
        assert len(ac)==len(paths)*(2 if pillow else 1)
    return tri,names,set(bound)


if __name__=='__main__':
    paths=[['a','l','g','r','b0'],['b0','l1','g1','r1','b1'],['b1','l2','g2','r2','t']]
    old,_,exterior=chart(paths,False)
    new,_,outer=chart(paths,True)
    assert exterior==outer
    filled,_,boundary=chart(paths,True,pillow=True)
    assert exterior==boundary
    print(dict(old=old.size(),sockets=new.size(),passive_pillows=filled.size(),
               private_AC_edges=len(paths),fixed_faces=len(outer)))
