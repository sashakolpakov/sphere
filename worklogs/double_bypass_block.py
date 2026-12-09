"""Compare labelled three-ball boundaries for d consecutive double successor transfers."""
from collections import defaultdict
import regina as R


def complex_from_cells(cells):
    tri = R.Triangulation3()
    tets=[tri.newTetrahedron() for _ in cells]
    copies=defaultdict(list)
    for index,names in enumerate(cells):
        assert len(set(names)) == 4
        for f in range(4):
            face=tuple(sorted(name for j,name in enumerate(names) if j!=f))
            copies[face].append((index,f))
    border={}
    for face,sides in copies.items():
        assert len(sides) <= 2
        if len(sides)==1:
            border[face]=sides[0]
            continue
        (a,f),(b,g)=sides
        p=[g if i==f else cells[b].index(cells[a][i]) for i in range(4)]
        tets[a].join(f,tets[b],R.Perm4(*p))
    assert tri.isValid() and tri.isBall()
    # Labels must distinguish all actual boundary vertex and edge occurrences.
    vertices,edges={},{}
    for face,(idx,f) in border.items():
        t=tets[idx]
        for i in range(4):
            if i==f: continue
            x=cells[idx][i]
            assert vertices.setdefault(x,t.vertex(i).index())==t.vertex(i).index()
            for j in range(i+1,4):
                if j==f: continue
                y=cells[idx][j]
                edge=t.edge(R.Edge3.edgeNumber[i][j]).index()
                assert edges.setdefault(tuple(sorted([x,y])),edge)==edge
    assert len(set(vertices.values()))==len(vertices)
    assert len(set(edges.values()))==len(edges)
    return tri,set(border),set(vertices),set(edges)


def check(d):
    assert d>=1
    old=[]
    rim=['p','v0']
    for i in range(1,d+1):
        u='b'+str(i)
        lo,hi='v'+str(i-1),'v'+str(i)
        square=['a',lo,'q',hi]
        for j in range(4):
            old.append(['p',u,square[j],square[(j+1)%4]])
        rim.extend([u,hi])
    new=[['a','q',x,rim[(i+1)%len(rim)]] for i,x in enumerate(rim)]
    a,af,av,ae=complex_from_cells(old)
    b,bf,bv,be=complex_from_cells(new)
    expected={tuple(sorted([z,x,rim[(i+1)%len(rim)]]))
              for z in ('a','q') for i,x in enumerate(rim)}
    assert af==bf==expected and av==bv and ae==be
    return dict(children=d,input=a.size(),output=b.size(),boundary=len(af))


if __name__=='__main__':
    for d in (1,2,5): print(check(d))
