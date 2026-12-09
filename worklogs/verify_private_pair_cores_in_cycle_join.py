"""A disjoint degree-four edge star for each pair of original column vertices."""
from verify_doubled_fan_pair_merger import from_cells, replace_patch, edge_inventory


def matching_cores(pairs):
    m=len(pairs)
    t=2*m
    assert m>=2 and sorted(z for pair in pairs for z in pair)==list(range(t))
    D=lambda i:f'd{i%m}'
    A=lambda i:f'r{i}.a'
    B=lambda i:f'r{i}.b'
    U=lambda j:f'u{j%t}'
    cells=[[D(i), A(i), U(j), U(j+1)] for i in range(m) for j in range(t)]
    cells += [[A(i), D(i+1), U(j), U(j+1)] for i in range(m) for j in range(t)]
    tri=from_cells(cells)
    assert tri.isSphere()
    roles=[]
    for i,(x,y) in enumerate(pairs):
        d,a,b,e=D(i),A(i),B(i),D(i+1)
        stop=(y-x)%t
        path=[U(x+j) for j in range(stop+1)]
        old={frozenset([tip,a,u,v]) for tip in (d,e) for u,v in zip(path,path[1:])}
        indices=[k for k,c in enumerate(cells) if frozenset(c) in old]
        assert len(indices)==2*stop
        fresh=[[tip,b,u,v] for tip in (d,e) for u,v in zip(path,path[1:])]
        ring=[d,U(x),e,U(y)]
        fresh += [[a,b,f,h] for f,h in zip(ring,ring[1:]+ring[:1])]
        tri,cells,_=replace_patch(tri,cells,indices,fresh)
        roles.append((d,a,b,e,U(x),U(y)))
    for d,a,b,e,x,y in roles:
        inventory=edge_inventory(tri,cells,a,b)
        assert len(inventory)==1 and list(inventory.values())==[4]
        ring=[d,x,e,y]
        assert {frozenset(c) for c in cells if a in c and b in c}=={
            frozenset([a,b,f,h]) for f,h in zip(ring,ring[1:]+ring[:1])}
    assert tri.size()==2*m*t+4*m and tri.isSphere()
    return tri,cells,roles


if __name__=='__main__':
    tri,cells,roles=matching_cores([(0,5),(1,7),(2,4),(3,6)])
    print(tri.size(),roles)
