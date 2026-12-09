"""Explicit cyclic fan filling, optionally with a material subdivision of its core.

This primitive validates its literal face/radial-edge input. Callers must verify
nonseparation and the peripheral slope, and audit any required aperture records.
See edge-cycle-cusp-filling.md for the topology and the output size accounting.
"""
import regina as R
from verify_owner_page_fan import orientations

def fill_edge_cycle(tri, ordered_cycle, materialize_hub=False):
    """Fill a simple oriented primal link cycle; keep the old tetrahedra intact.

Each entry is (tetrahedron index, apex corner, source corner, target corner).
Each fan face must contain one actual apex and occur only once. Link vertices,
which are actual radial edges, must be distinct; outer true vertices may repeat.
"""
    cycle=list(ordered_cycle)
    assert len(cycle)>=2
    apex=tri.tetrahedron(cycle[0][0]).vertex(cycle[0][1]).index()
    radial=[];faces=[]
    for t,k,j,l in cycle:
        tet=tri.tetrahedron(t)
        assert tet.vertex(k).index()==apex
        assert tet.vertex(j).index()!=apex and tet.vertex(l).index()!=apex
        radial.append(tet.edge(R.Edge3.edgeNumber[k][j]).index())
        f=next(x for x in range(4) if x not in (k,j,l))
        faces.append(tet.triangle(f).index())
    assert len(set(radial))==len(cycle) and len(set(faces))==len(cycle)
    for i,(t,k,j,l) in enumerate(cycle):
        tet=tri.tetrahedron(t)
        assert tet.edge(R.Edge3.edgeNumber[k][l]).index()==radial[(i+1)%len(cycle)]
    signs=orientations(tri)
    out=R.Triangulation3(tri)
    banks=[]
    for t,k,j,l in cycle:
        tet=out.tetrahedron(t);order=[k,j,l]
        f=next(x for x in range(4) if x not in order)
        mate,p=tet.adjacentTetrahedron(f),tet.adjacentGluing(f)
        bank=[(tet,order,f),(mate,[p[x] for x in order],p[f])]
        if signs[t]*R.Perm4(*order,f).sign()==-1:bank.reverse()
        banks.append(bank)
        tet.unjoin(f)
    caps=[out.newTetrahedron() for _ in cycle]
    for i,cell in enumerate(caps):
        cell.join(2,caps[(i+1)%len(caps)],R.Perm4(0,1,3,2))
    if materialize_hub:
        other_caps=[out.newTetrahedron() for _ in cycle]
        for i,cell in enumerate(other_caps):
            cell.join(2,other_caps[(i+1)%len(caps)],R.Perm4(0,1,3,2))
            caps[i].join(0,cell,R.Perm4(0,1))
    else:
        other_caps=caps
    for i,bank in enumerate(banks):
        for end,(tet,order,f) in enumerate(bank):
            mapping=[None,None,order[1],order[2]]
            mapping[end]=order[0];mapping[1-end]=f
            cell=caps[i] if end==0 else other_caps[i]
            cell.join(1-end,tet,R.Perm4(*mapping))
    return out
