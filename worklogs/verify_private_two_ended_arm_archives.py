"""Replay the four-cell archive of an entire arm before merging its working pole."""
from collections import defaultdict

from verify_doubled_fan_pair_merger import join_named
from verify_open_pair_bridge import disk_inflate, initial, mate, occurrence, physical_edge, switch
from verify_refined_passive_bridge import install_pages, refined_pillow


def archive_arm(tri, names, selected, pole):
    """Clone an actual disk in the pole link, retaining every other old face pairing."""
    fresh = pole + '-working'
    boundary = []
    for i in sorted(selected):
        row = names[i]
        tet = tri.tetrahedron(i)
        for f, label in enumerate(row):
            if label == pole or tet.adjacentTetrahedron(f).index() in selected:
                continue
            slot = (i,f)
            ends = [z for j,z in enumerate(row) if j != f and z != pole]
            boundary.append((slot,mate(tri,slot),ends))
    assert len(boundary) == 4
    for (i,f), outside, ends in boundary:
        tri.tetrahedron(i).unjoin(f)
    for i in selected:
        names[i][names[i].index(pole)] = fresh
    sides = defaultdict(list)
    collar = []
    for inside,outside,ends in boundary:
        i = tri.size()
        tri.newTetrahedron()
        names.append([pole,fresh,*ends])
        collar.append(i)
        join_named(tri,names,(i,0),inside)
        join_named(tri,names,(i,1),outside)
        for k in (2,3):
            sides[names[i][k]].append((i,5-k))
    for slots in sides.values():
        a,b = slots
        join_named(tri,names,a,b)
    assert tri.isSphere()
    return fresh,collar


def run(widths):
    tri,names,paths = initial(widths)
    tri,names = install_pages(tri,names,paths)
    apertures = {}
    for k in range(1,len(paths)-1,2):
        x,y = paths[k][0],paths[k][-1]
        central,_ = refined_pillow(tri,names,x,y)
        for pole,sign in [('A','+'),('C','-')]:
            face = [pole,x,y]
            switch(tri,names,occurrence(tri,names,face,'U'+sign),central[frozenset(face)][0],pole,x)
        apertures[k] = disk_inflate(tri,names,['B'+str(k-1),x,y,'B'+str(k+1)])
    start_size = tri.size()
    owners = {}
    for k in range(0,len(paths),2):
        pole = 'B'+str(k)
        work = set()
        for a,b in zip(paths[k],paths[k][1:]):
            for u in ('U+','U-'):
                i, = [i for i,r in enumerate(names) if set(r) == {u,pole,a,b}]
                work.add(i)
        for key in (k-1,k+1):
            for i in apertures.get(key,()):
                if pole in names[i]:
                    work.add(i)
        owners[k] = archive_arm(tri,names,work,pole)
    assert tri.size() == start_size + 4*len(owners)
    for k,ids in apertures.items():
        be,bf = owners[k-1][0],owners[k+1][0]
        tri.tetrahedron(ids[0]).unjoin(3)
        tri.tetrahedron(ids[3]).unjoin(3)
        join_named(tri,names,(ids[0],3),(ids[2],2),{be:bf})
        join_named(tri,names,(ids[3],3),(ids[-1],2),{bf:be})
        assert tri.isSphere()
    def vertex(i,z):
        return tri.tetrahedron(i).vertex(names[i].index(z)).index()
    cores,old_vertices,new_vertices = set(),set(),set()
    rays = {u:set() for u in ('U+','U-')}
    witnessed = 0
    for k,(fresh,collar) in owners.items():
        old = 'B'+str(k)
        old_vertices.add(vertex(collar[0],old))
        new_vertices.add(vertex(collar[0],fresh))
        core = physical_edge(tri,names,collar[0],old,fresh)
        assert core.degree() == 4
        cores.add(core.index())
        word = [names[e.simplex().index()][e.vertices()[2]] for e in core.embeddings()]
        assert set(word) == {'U+','U-',paths[k][0],paths[k][-1]}
        for end,key in ((paths[k][0],k-1),(paths[k][-1],k+1)):
            if key not in apertures:
                continue
            endpoint = {vertex(i,end) for i in collar if end in names[i]}
            historical = {vertex(i,end) for i,r in enumerate(names) if end in r and ('T+' in r or 'T-' in r)}
            assert len(endpoint) == 1 and historical == endpoint
            witnessed += 1
        for a,b in zip(paths[k],paths[k][1:]):
            for u in rays:
                i, = [i for i,r in enumerate(names) if set(r) == {u,fresh,a,b}]
                rays[u].add(physical_edge(tri,names,i,u,fresh).index())
    assert len(cores) == len(old_vertices) == len(owners)
    assert len(new_vertices) == 1 and old_vertices.isdisjoint(new_vertices)
    assert all(len(r) == 1 for r in rays.values())
    for u,edges in rays.items():
        v = 'U-' if u == 'U+' else 'U+'
        active,history = [],[]
        for k in owners:
            if active:
                active.append(v)
                history.append(v)
            active.extend(paths[k])
            history.extend((paths[k][0],'B'+str(k),paths[k][-1]))
        expected = active + history[-2:0:-1]
        rail = tri.edge(next(iter(edges)))
        observed = [names[e.simplex().index()][e.vertices()[2]] for e in rail.embeddings()]
        assert len(observed) == len(expected)
        assert any(direction[j:] + direction[:j] == expected
                   for direction in (observed,observed[::-1]) for j in range(len(direction)))
    return dict(arms=len(owners),ports=witnessed,core_degrees=[4]*len(owners),
                before=start_size,after=tri.size())


if __name__ == '__main__':
    print(run([3,7,4,5,11,8,5,9]))
