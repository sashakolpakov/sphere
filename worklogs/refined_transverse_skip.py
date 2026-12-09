"""Insert two opposite cone fronts across a pair of subdivided transverse frames."""
from collections import defaultdict
from verify_forced_switch_port_order import actual, exact
from verify_open_pair_bridge import physical_edge, face_sign, mate
from verify_doubled_fan_pair_merger import join_named


def insert(tri,names,a,b,left,right):
    num=actual(tri)
    def image(i,z):return num[i][names[i].index(z)]
    def corner(site,pair):
        i=exact(names,('A','U+',*pair));j=exact(names,('C','U-',*pair))
        s=image(i,site);A=image(i,'A');C=image(j,'C')
        h,={image(t,'H'+site) for t,row in enumerate(names)
            if {'H'+site,'A',site}<=set(row) and image(t,site)==s and image(t,'A')==A}
        return s,h,(image(i,'U+'),A,C,image(j,'U-'))
    va,ha,p=corner(a,left);vb,hb,p2=corner(b,right);assert p==p2
    up,A,C,um=p
    facets=[]
    for s,h,n in ((va,ha,1),(vb,hb,-1)):
        faces=[(up,A,s),(A,C,h),(A,h,s),(h,C,s),(C,um,s)]
        for face in faces:
            slots=[(i,next(j for j,v in enumerate(row) if v not in face)) for i,row in enumerate(num)
                   if set(face)<=set(row)]
            physical={tri.tetrahedron(i).triangle(f).index() for i,f in slots}
            assert len(physical)==1 and len(slots)==2,(face,physical)
            oriented=face if n==1 else tuple(reversed(face))
            sides={face_sign(tri,num,q,oriented):q for q in slots}
            assert set(sides)=={-1,1}
            facets.append((face,sides))
    for face,sides in facets:
        i,f=sides[1];tri.tetrahedron(i).unjoin(f)
    assert tri.isBall()
    rows0=[[up,A,va,vb],[ha,A,va,vb],[ha,C,va,vb],[ha,hb,A,C],
           [ha,hb,A,vb],[ha,hb,C,vb],[C,um,va,vb]]
    translation={up:'U+',um:'U-',A:'A',C:'C',va:a,vb:b,ha:'H'+a,hb:'H'+b}
    endcaps=defaultdict(list)
    for sign in (1,-1):
        remaining={frozenset(face):sides[sign] for face,sides in facets}
        groups=defaultdict(list)
        for row in rows0:
            t=tri.size();tri.newTetrahedron();num.append(row);names.append([translation[v] for v in row])
            for f in range(4):groups[frozenset(row[:f]+row[f+1:])].append((t,f))
        for face,occs in groups.items():
            if len(occs)==2:join_named(tri,num,*occs)
            elif face in remaining:join_named(tri,num,occs[0],remaining.pop(face))
            else:endcaps[face]+=occs
        assert not remaining
    assert set(endcaps)=={frozenset((u,va,vb)) for u in (up,um)}
    for occs in endcaps.values():
        assert len(occs)==2;join_named(tri,num,*occs)
    assert tri.isSphere()
