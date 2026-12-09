"""Check the post-privatization alternating double and successive spatial switches."""
from collections import defaultdict
import regina as R
from verify_doubled_fan_pair_merger import join_named, labels_after_identifications, replace_patch


def doubled(widths):
    n=len(widths)
    assert n>=8 and n%2==0 and min(widths)>=3
    paths=[[f'x{i}']+[f'z{i}.{j}' for j in range(1,w)]+[f'x{(i+1)%n}'] for i,w in enumerate(widths)]
    tri=R.Triangulation3()
    rows,faces=[],defaultdict(list)
    for i,path in enumerate(paths):
        x,y=path[0],path[-1]
        a,b=('A','B') if i%2==0 else ('B','A')
        p=f'p{i}'
        for sign in ('+','-'):
            u,v=('U','V') if i%2==0 else ('V','U')
            u,v,t=u+sign,v+sign,'T'+sign
            table=[(None,[pole,u,z,w]) for z,w in zip(path,path[1:]) for pole in (a,p)]
            table.extend((None,[p,u,t,e]) for e in (x,y))
            table += [('cap',[p,t,x,y]),('cap',[p,v,x,y]),('cap',[t,v,x,y]),
                      ('portal',[b,v,x,y]),('portal',[p,v,x,y])]
            for kind,row in table:
                idx=len(rows)
                tri.newTetrahedron()
                rows.append(row)
                for cut in range(4):
                    f=row[:cut]+row[cut+1:]
                    flag=kind if x in f and y in f else None
                    faces[(tuple(sorted(f)),flag,sign if flag=='cap' else None)].append((idx,cut))
    for face,pair in faces.items():
        assert len(pair)==2,(face,pair)
        join_named(tri,rows,*pair)
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()
    rows,labels=labels_after_identifications(tri,rows)
    assert len(set(labels.values()))==len(labels)
    return tri,rows,labels,[[labels[s] for s in p] for p in paths]


def merge_path(tri,rows,a,poles,tips,paths):
    old_size=tri.size()
    up,um=tips
    path=paths[0][:]
    b=poles[0]
    for other,extension in zip(poles[1:],paths[1:]):
        z,x=path[-2:]
        y,w=extension[:2]
        faces=[[b,z,x],[a,z,x],[a,x,y],[a,y,w],[other,y,w]]
        wanted={frozenset([u,*f]) for u in tips for f in faces}
        remove=[i for i,row in enumerate(rows) if frozenset(row) in wanted]
        assert len(remove)==10
        cycle=[b,z,a,w,other,y,x]
        assert len(set(cycle))==7
        star=[[up,um,l,r] for l,r in zip(cycle,cycle[1:]+cycle[:1])]
        tri,rows,ids=replace_patch(tri,rows,remove,star)
        tri.tetrahedron(ids[0]).unjoin(3)
        tri.tetrahedron(ids[4]).unjoin(3)
        join_named(tri,rows,(ids[0],3),(ids[3],2),{b:other})
        join_named(tri,rows,(ids[4],3),(ids[6],2),{other:b})
        assert tri.isValid() and tri.isOrientable() and tri.isSphere()
        _,actual=labels_after_identifications(tri,rows)
        assert actual[b]==actual[other] and len(set(actual.values()))==len(actual)-1
        rows=[[b if x==other else x for x in row] for row in rows]
        c=max(max(row) for row in rows)+1
        caps=[]
        for guard,rim in ((c,[b,z,a,w]),(c+1,[b,y,x])):
            caps.extend([[u,guard,l,r] for l,r in zip(rim,rim[1:]+rim[:1]) for u in tips])
        tri,rows,_=replace_patch(tri,rows,ids,caps)
        path=path[:-1]+[c]+extension[1:]
    assert tri.size()==old_size+4*(len(poles)-1)
    return tri,rows,(a,b,tips,path)


def audit(tri,rows,g):
    a,b,tips,path=g
    index=defaultdict(list)
    for i,row in enumerate(rows):
        index[frozenset(row)].append(i)
    for p in (a,b):
        for u in tips:
            radials=set()
            for z,w in zip(path,path[1:]):
                ids=index[frozenset([p,u,z,w])]
                assert len(ids)==1
                i=ids[0]
                en=R.Edge3.edgeNumber[rows[i].index(p)][rows[i].index(u)]
                radials.add(tri.tetrahedron(i).edge(en).index())
            assert len(radials)==1


def check(widths):
    tri,rows,labels,paths=doubled(widths)
    old_size=tri.size()
    gs=[]
    for parity in (0,1):
        idx=range(parity,len(widths),2)
        name='U' if parity==0 else 'V'
        tri,rows,g=merge_path(tri,rows,labels['A' if parity==0 else 'B'],[labels[f'p{i}'] for i in idx],
                              [labels[name+s] for s in ('+','-')],[paths[i] for i in idx])
        gs.append(g)
    for g in gs:
        audit(tri,rows,g)
    assert tri.isValid() and tri.isOrientable() and tri.isClosed() and tri.isSphere()
    return dict(widths=widths,old=old_size,new=tri.size(),open_path_lengths=[len(g[-1])-1 for g in gs])


if __name__=='__main__':
    print(check([3,7,4,5,21,8,5,11]))
