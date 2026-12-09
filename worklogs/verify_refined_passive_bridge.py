"""Carry source-base paths and their subdivided AC gate faces through the C5 slit."""
from collections import defaultdict
from verify_doubled_fan_pair_merger import join_named,replace_patch
from verify_open_pair_bridge import initial,occurrence,mate,physical_edge,sector_component,switch,disk_inflate


def install_pages(tri,rows,paths):
    cycle=[v for path in paths for v in path[:-1]]
    remove=[i for i,row in enumerate(rows) if 'A' in row and 'C' in row]
    assert len(remove)==len(cycle)
    new=[]
    for i,(l,r) in enumerate(zip(cycle,cycle[1:]+cycle[:1])):
        d=f'D{i}'
        new.extend([[d,p,l,r] for p in ('A','C')])
        for end in (l,r):
            h='H'+end
            new.extend([[d,h,'A','C'],[d,h,'A',end],[d,h,'C',end]])
    tri,rows,_=replace_patch(tri,rows,remove,new)
    assert tri.isSphere()
    return tri,rows


def refined_pillow(tri,rows,x,y):
    # The two copies of a whole endpoint page are coned by its two fragment poles.
    old={}; cones={}
    for end in (x,y):
        h='H'+end
        for l,r in (('A','C'),('C',end),(end,'A')):
            first=occurrence(tri,rows,[h,l,r]); second=mate(tri,first)
            for i,f in (first,second):
                old[(end,rows[i][f],frozenset([h,l,r]))]=(i,f)
            tri.tetrahedron(first[0]).unjoin(first[1])
        cones[end]=sorted({d for e,d,face in old if e==end})
        assert len(cones[end])==2
    hx,hy='H'+x,'H'+y
    def trunk(end,d): return old[(end,d,frozenset(['H'+end,'A','C']))][0]
    from verify_open_pair_bridge import edge_sector_flags
    def trunk_flag(end,d):
        t=trunk(end,d)
        return t,tuple(sorted([rows[t].index('A'),rows[t].index('C')]))
    comp=edge_sector_flags(tri,trunk_flag(x,cones[x][0]))
    if trunk_flag(y,cones[y][0]) not in comp: cones[y].reverse()
    for end in (x,y):
        assert trunk_flag(end,cones[end][0]) in comp and trunk_flag(end,cones[end][1]) not in comp
    central=defaultdict(list)
    for side in (0,1):
        groups=defaultdict(list)
        for row in ([hx,'A',x,y],[hx,'C',x,y],[hx,hy,'A','C'],[hx,hy,'A',y],[hx,hy,'C',y]):
            i=len(rows);tri.newTetrahedron();rows.append(list(row))
            for f in range(4): groups[frozenset(row[:f]+row[f+1:])].append((i,f))
        for face,occ in groups.items():
            if len(occ)==2: join_named(tri,rows,*occ);continue
            assert len(occ)==1
            key=None
            for end in (x,y):
                cand=(end,cones[end][side],face)
                if cand in old: key=cand;break
            if key is None: central[face].append(occ[0])
            else: join_named(tri,rows,occ[0],old.pop(key))
    assert not old and set(central)=={frozenset(['A',x,y]),frozenset(['C',x,y])}
    for slots in central.values(): join_named(tri,rows,*slots)
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()
    return central,cones


def check_passive_records(tri,rows,cycle,selected,*,opened,split_stations):
    """Follow actual original record edges, excluding incidental pillow edges."""
    def ids(name):
        return {tri.tetrahedron(i).vertex(row.index(name)).index()
                for i,row in enumerate(rows) if name in row}
    graph=defaultdict(set)
    owners=[f'D{i}' for i in range(len(cycle))]
    owner_ids=[ids(d) for d in owners]
    assert all(len(v)==1 for v in owner_ids)
    assert len(set.union(*owner_ids))==len(owners)
    for v in cycle:
        h='H'+v
        assert len(ids(h))==(2 if opened and v in selected else 1)
        assert len(ids(v))==(2 if split_stations and v in selected else 1)
    for i,row in enumerate(rows):
        tet=tri.tetrahedron(i)
        for h in (name for name in row if name.startswith('H')):
            end=h[1:]
            for other in (name for name in row if name.startswith('D') or name==end):
                a=tet.vertex(row.index(h)).index()
                b=tet.vertex(row.index(other)).index()
                graph[a].add(b);graph[b].add(a)
    remaining=set(graph);components=[]
    while remaining:
        todo=[next(iter(remaining))];found=set(todo)
        while todo:
            u=todo.pop()
            for v in graph[u]-found:
                found.add(v);todo.append(v)
        remaining-=found;components.append(found)
    assert len(components)==(2 if split_stations else 1)


def check():
    tri,rows,paths=initial([3,7,4,5,11,8,5,9]);tri,rows=install_pages(tri,rows,paths)
    cycle=[v for path in paths for v in path[:-1]]
    x,y=paths[1][0],paths[1][-1]
    check_passive_records(tri,rows,cycle,{x,y},opened=False,split_stations=False)
    central,cones=refined_pillow(tri,rows,x,y)
    check_passive_records(tri,rows,cycle,{x,y},opened=True,split_stations=False)
    for a,sgn in (('A','+'),('C','-')):
        native=occurrence(tri,rows,[a,x,y],'U'+sgn)
        passive=central[frozenset([a,x,y])][0]
        assert physical_edge(tri,rows,native[0],a,y).index()==physical_edge(tri,rows,passive[0],a,y).index()
        switch(tri,rows,native,passive,a,x)
        check_passive_records(tri,rows,cycle,{x,y},opened=True,split_stations=False)
    ids=disk_inflate(tri,rows,['B0',x,y,'B2'])
    check_passive_records(tri,rows,cycle,{x,y},opened=True,split_stations=True)
    tri.tetrahedron(ids[0]).unjoin(3);tri.tetrahedron(ids[3]).unjoin(3)
    join_named(tri,rows,(ids[0],3),(ids[2],2),{'B0':'B2'})
    join_named(tri,rows,(ids[3],3),(ids[-1],2),{'B2':'B0'})
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()
    check_passive_records(tri,rows,cycle,{x,y},opened=True,split_stations=True)
    def vertices(i,name):return tri.tetrahedron(i).vertex(rows[i].index(name)).index()
    associations={}
    for v in (x,y):
        h='H'+v
        by_frag={}
        for d in cones[v]:
            inv={(vertices(i,h),vertices(i,v)) for i,r in enumerate(rows) if h in r and v in r and d in r}
            assert len(inv)==1
            by_frag[d]=next(iter(inv))
        tv={vertices(i,v) for i,r in enumerate(rows) if v in r and ('T+' in r or 'T-' in r)}
        assert len(tv)==1 and len({j for i,j in by_frag.values()})==2
        associations[v]=dict(fragment_witness_and_station=by_frag,archive_station=next(iter(tv)))
    return dict(tetrahedra=tri.size(),associations=associations)


if __name__=='__main__':print(check())
