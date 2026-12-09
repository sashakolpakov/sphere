"""Track private ear witnesses and physical working rails in a refined C5 sphere."""
from verify_doubled_fan_pair_merger import join_named, replace_patch
from verify_open_pair_bridge import initial, occurrence, physical_edge, switch, disk_inflate, mate, face_sign
from verify_refined_passive_bridge import install_pages, refined_pillow


def check(widths, *, front=False, guard=False, star_live=False):
    tri, rows, paths = initial(widths)
    tri, rows = install_pages(tri,rows,paths)
    x,y = paths[1][0],paths[1][-1]
    central,_ = refined_pillow(tri,rows,x,y)
    for pole,sgn in (('A','+'),('C','-')):
        face = [pole,x,y]
        switch(tri,rows,occurrence(tri,rows,face,'U'+sgn),central[frozenset(face)][0],pole,x)
    axes = disk_inflate(tri,rows,['B0',x,y,'B2'])
    original = tri.size()
    before = [[tri.tetrahedron(i).vertex(j).index() for j in range(4)] for i in range(tri.size())]
    ext, = [i for i,r in enumerate(rows) if set(r)=={'A','U+',paths[0][-2],x}]
    live_x = before[ext][rows[ext].index(x)]
    if before[axes[0]][rows[axes[0]].index(x)]==live_x:
        removed = [axes[5],axes[3]]
        clean = axes[:3]
    else:
        removed = [axes[0],axes[2]]
        clean = axes[3:]
    if star_live:
        clean, removed = [axes[i] for i in ((3,4,5) if clean==axes[:3] else (0,1,2))], [clean[0],clean[2]]
        # The first starred cell must be at B0 even if the chosen bank is reversed.
        if 'B2' in rows[removed[0]]:
            removed.reverse()
    clean = [i-sum(j<i for j in removed) for i in clean]
    stars = []
    for i,q in zip(removed,('Q0','Q2')):
        for f in range(4):
            stars.append([q]+rows[i][:f]+rows[i][f+1:])
    tri, rows, _ = replace_patch(tri,rows,removed,stars)
    assert tri.isSphere()
    sides = []
    for b,q in (('B0','Q0'),('B2','Q2')):
        i, = [i for i,row in enumerate(rows) if set(row)=={'U+','U-',b,q}]
        sides.append([])
        for other in (q,'U-'):
            tiny = (i,rows[i].index(other))
            sides[-1].append((tiny,mate(tri,tiny)))
    for page in sides:
        for tiny,big in page:
            tri.tetrahedron(tiny[0]).unjoin(tiny[1])
    assert tri.isValid() and tri.isBall()
    for first,second in zip(*sides):
        for bank in (0,1):
            join_named(tri,rows,first[bank],second[bank],{'B0':'B2','Q0':'Q2'})
    assert tri.isValid() and tri.isOrientable() and tri.isClosed() and tri.isSphere()
    def vertex(i,z):
        return tri.tetrahedron(i).vertex(rows[i].index(z)).index()
    def true_ids(z):
        return {vertex(i,z) for i,row in enumerate(rows) if z in row}
    for u,v in (('B0','B2'),('Q0','Q2')):
        assert len(true_ids(u))==1 and true_ids(u)==true_ids(v)
    assert true_ids('B0')!=true_ids('Q0')
    rails = {}
    for apex in ('U+','U-'):
        live=set()
        for b,path in (('B0',paths[0]),('B2',paths[2])):
            for l,r in zip(path,path[1:]):
                i, = [i for i,row in enumerate(rows) if set(row)=={b,apex,l,r}]
                live.add(physical_edge(tri,rows,i,b,apex).index())
        assert len(live)==1
        all_edges={physical_edge(tri,rows,i,b,apex).index() for b in ('B0','B2')
                   for i,row in enumerate(rows) if {b,apex}<=set(row)}
        rails[apex]=(live.pop(),[tri.edge(j).degree() for j in all_edges])
    assert sorted(rails['U+'][1])[0]==2 and len(rails['U+'][1])==2
    assert len(rails['U-'][1])==1
    witness = tri.vertex(next(iter(true_ids('Q0'))))
    assert witness.degree()==8
    now = [[tri.tetrahedron(i).vertex(j).index() for j in range(4)] for i in range(tri.size())]
    middle = clean[1]
    active_x = now[middle][rows[middle].index(x)]
    active_y = now[middle][rows[middle].index(y)]
    active_b = next(iter(true_ids('B0')))
    tips = [next(iter(true_ids(z))) for z in ('U+','U-')]
    q = next(iter(true_ids('Q0')))
    if not star_live:
        assert not {active_x,active_y} & {z for row in now if q in row for z in row}
    if front:
        from verify_buffered_ear_front import add_front
        src = lambda i,z: now[i][rows[i].index(z)]
        p = [src(ext,'A'),tips[0],active_b,tips[1],None]
        lower, = [i for i,row in enumerate(rows) if set(row)=={'C','U-',paths[0][-2],x}]
        p[-1] = src(lower,'C')
        lhs = paths[0][-3:-1] if guard else paths[0][-2:]
        rhs = paths[2][1:3] if guard else paths[2][:2]
        take = lambda pair: next(i for i,row in enumerate(rows) if set(row)=={'A','U+',*pair})
        i,j = take(lhs),take(rhs)
        return add_front(tri,now,p,(src(i,lhs[1]),src(j,rhs[0])),(src(i,lhs[0]),src(j,rhs[1])),q,sides,source_names=rows)
    replacement = [[z,active_b,active_x,active_y] for z in tips]
    tri, now, filled = replace_patch(tri,now,clean,replacement)
    assert tri.isSphere()
    for i,z in zip(filled,tips):
        native = tri.tetrahedron(i).adjacentTetrahedron(now[i].index(active_x))
        assert physical_edge(tri,now,i,z,active_b)==physical_edge(tri,now,native.index(),z,active_b)
    return dict(before=original,after=tri.size(),private_Q_degree=8,
                unstarred_live_axis_reduced=True,live_and_all_rail_degrees=rails)


if __name__ == '__main__':
    print(check([3,7,4,5,11,8,5,9]))
