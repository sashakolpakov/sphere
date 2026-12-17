"""Recover the two coprime characteristic cycle sets from u, x and y alone."""

from math import gcd
from regina import engine as regina

from verify_klein_tetrahedral_amalgam import cube_table
from verify_full_wreath_native_doubling import compose, cycles
from verify_removed_exceptional_cycle import orbit_sets


def insert_stars(source, lengths):
    cells = [{(0,1,2,3)} for _ in range(source.size())]
    region = cells[0]
    fresh = 4
    def split(tet):
        nonlocal fresh
        tip = fresh
        fresh += 1
        region.remove(tet)
        parts = [tuple(sorted({tip}|(set(tet)-{i}))) for i in tet]
        region.update(parts)
        return tip,parts
    _,heads = split((0,1,2,3))
    for head,degree in zip(heads[:2],lengths):
        a,children = split(head)
        b,children = split(children[0])
        tet = next(t for t in children if a in t)
        h0,h1 = sorted(set(tet)-{a,b})
        for _ in range(degree-3):
            tip,_ = split(tet)
            h0,h1 = h1,tip
            tet = tuple(sorted((a,b,h0,h1)))
    result = regina.Triangulation3()
    pieces = {(j,t):result.newTetrahedron() for j,c in enumerate(cells) for t in sorted(c)}
    faces = {}
    for (j,t),tet in pieces.items():
        for i in range(4):
            face = t[:i]+t[i+1:]
            faces.setdefault((j,face),[]).append((t,i,tet))
    for (j,face),parts in faces.items():
        t,i,tet = parts[0]
        if tet.adjacentTetrahedron(i) is not None:
            continue
        if len(parts) == 2:
            other,ti,target = parts[1]
            image = dict(zip(face,face))
        else:
            missing, = set(range(4))-set(face)
            root = source.tetrahedron(j)
            g = root.adjacentGluing(missing)
            image = {s:g[s] for s in face}
            dest = root.adjacentTetrahedron(missing).index(),tuple(sorted(image.values()))
            (other,ti,target), = faces[dest]
        gluing = [ti if k==i else other.index(image[s]) for k,s in enumerate(t)]
        tet.join(i,target,regina.Perm4(*gluing))
    return result


def check(source, p, q):
    refined = insert_stars(source,(p,q))
    u,v,x = cube_table(refined)
    y = compose(v,compose(x,v))
    assert len(orbit_sets((u,x,y)))==1 and gcd(p,q)==1
    sizes = {i:len(component) for component in orbit_sets((x,y)) for i in component}
    circuits = list(cycles(compose(y,x)))
    for h in (p,q):
        found = [c for c in circuits if len(c)==h]
        assert len(found)==2
        orders = [sizes[c[0]] for c in found]
        assert orders[0]!=orders[1] and abs(orders[0]-orders[1])==6
    print(f"{source.isoSig()} -> {refined.size()} tetrahedra, "
          f"{len(u)} ordinary sheets, unique sets of sizes {p} and {q}", flush=True)


if __name__=='__main__':
    for src in (regina.Example3.threeSphere(),regina.Example3.lens(5,2),
                regina.Example3.s2xs1()):
        check(src,13,15)
