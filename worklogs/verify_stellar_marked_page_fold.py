"""Refine and fold matched pages carrying two actual red source paths."""
from verify_doubled_fan_pair_merger import join_named, replace_patch
from verify_open_pair_bridge import initial, occurrence, physical_edge, switch, disk_inflate, mate
from verify_refined_passive_bridge import install_pages, refined_pillow


def stellar(cells, simplex, point):
    result = []
    for row, side in cells:
        if simplex <= set(row):
            for i,z in enumerate(row):
                if z in simplex:
                    result.append(([point]+row[:i]+row[i+1:],side))
        else:
            result.append((row,side))
    return result


def marked_fold(tri, names, axis, x, y, be, bf, live_x, *, prefix=''):
    """Replace the six fresh axis cells. live_x is the true input vertex index.

    The return value supplies the marked cap vertices, old UB physical
    direction on each bank and actual boundary/source port representatives.
    Outside facets and old row names are retained through the replacement.
    """
    size = tri.size()
    old = [[tri.tetrahedron(i).vertex(j).index() for j in range(4)] for i in range(size)]
    def vid(i,z):
        return old[i][names[i].index(z)]
    up,um = vid(axis[0],'U+'),vid(axis[0],'U-')
    tips=[vid(axis[0],be),vid(axis[2],bf)]
    lh = axis[1] if vid(axis[1],x)==live_x else axis[4]
    gh = axis[4] if lh==axis[1] else axis[1]
    live = [vid(lh,z) for z in (x,y)]
    gap = [vid(gh,z) for z in (x,y)]
    fresh=max(max(r) for r in old)+1
    ears=[fresh,fresh+1]
    holes=[fresh+2,fresh+3]
    bridges=[fresh+4,fresh+5]
    labels={up:'U+',um:'U-',tips[0]:be,tips[1]:bf,live[0]:x,gap[0]:x,live[1]:y,gap[1]:y}
    for key,nums in zip(('Q','L','Z'),(ears,holes,bridges)):
        for i,v in enumerate(nums):
            labels[v]=prefix+key+str(i)
    cells=[(old[i],None) for i in axis]
    for b,endpoint,q,h,z in zip(tips,live,ears,holes,bridges):
        cells=stellar(cells,{up,um,b,endpoint},q)
        cells=[(r,b if set(r)=={up,um,b,q} else side) for r,side in cells]
        cells=stellar(cells,{up,um,b},h)
        cells=stellar(cells,{um,q},z)
    tri,rows,patch=replace_patch(tri,old,axis,[r for r,side in cells])
    new_names=[r for i,r in enumerate(names) if i not in axis]+[[labels[v] for v in rows[i]] for i in patch]
    assert tri.isSphere() and tri.size()==size+22
    ancestor={i:s for i,(r,s) in zip(patch,cells)}
    pages=[]
    for b,h,q in zip(tips,holes,ears):
        page=[]
        for face in ((up,um,h),(up,b,h),(um,b,h),(up,b,q)):
            i,=[i for i in patch if ancestor[i]==b and set(face)<=set(rows[i])]
            f,=[j for j,z in enumerate(rows[i]) if z not in face]
            small=(i,f)
            big=mate(tri,small)
            assert big[0] in patch and ancestor[big[0]]!=b
            page.append((small,big))
        pages.append(page)
    for page in pages:
        for (i,f),_ in page:
            tri.tetrahedron(i).unjoin(f)
    assert tri.isValid() and tri.isBall()
    rename={tips[0]:tips[1],ears[0]:ears[1],holes[0]:holes[1]}
    for left,right in zip(*pages):
        for bank in (0,1):
            join_named(tri,rows,left[bank],right[bank],rename)
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()
    actual=[[tri.tetrahedron(i).vertex(j).index() for j in range(4)] for i in range(tri.size())]
    def images(z):
        return {r[p.index(z)] for r,p in zip(actual,rows) if z in p}
    def one(z):
        a,=images(z)
        return a
    def edge(a,b):
        e,={physical_edge(tri,actual,i,a,b).index() for i,r in enumerate(actual) if {a,b}<=set(r)}
        return e
    small,big=[actual[i][rows[i].index(holes[0])] for i,f in pages[0][1]]
    assert images(holes[0])==images(holes[1])=={small,big} and small!=big
    assert one(tips[0])==one(tips[1]) and one(ears[0])==one(ears[1])
    # Each old private ear contributes its own small-cap connector.
    # Select one actual occurrence even when their endpoint vertices agree.
    ear_edges={physical_edge(tri,actual,i,small,one(ears[0])).index() for i,r in enumerate(actual)
               if {small,one(ears[0])}<=set(r)}
    assert len(ear_edges)==2
    paths=[[one(live[0]),one(bridges[0]),small,one(bridges[1]),one(live[1])],
           [one(gap[0]),big,one(gap[1])]]
    assert len(set(sum(paths,[])))==8
    red=[edge(a,b) for path in paths for a,b in zip(path,path[1:])]
    assert len(set(red))==6
    radials=[physical_edge(tri,rows,i,up,tips[0]) for i,f in pages[0][1]]
    assert radials[0].degree()==2 and radials[1].degree()>2
    return tri,new_names,dict(paths=paths,cap_vertices=(small,big),Q=one(ears[0]),
                              ub_edges=[r.index() for r in radials],page_sides=pages,
                              removed=tuple(axis),added=patch)


def verify(widths):
    tri, names, paths=initial(widths)
    tri,names=install_pages(tri,names,paths)
    x,y=paths[1][0],paths[1][-1]
    centre,_=refined_pillow(tri,names,x,y)
    for pole,sign in (('A','+'),('C','-')):
        face=[pole,x,y]
        switch(tri,names,occurrence(tri,names,face,'U'+sign),
               centre[frozenset(face)][0],pole,x)
    axis=disk_inflate(tri,names,['B0',x,y,'B2'])
    cell,=[i for i,r in enumerate(names) if set(r)=={'A','U+',*paths[0][-2:]}]
    live_x=tri.tetrahedron(cell).vertex(names[cell].index(x)).index()
    before=tri.size()
    tri,names,info=marked_fold(tri,names,axis,x,y,'B0','B2',live_x)
    for b,path in (('B0',paths[0]),('B2',paths[2])):
        for ends in zip(path,path[1:]):
            i,=[i for i,r in enumerate(names) if set(r)=={'U+',b,*ends}]
            assert physical_edge(tri,names,i,'U+',b).index()==info['ub_edges'][1]
    return dict(before=before,after=tri.size(),
                radial_degrees=[tri.edge(i).degree() for i in info['ub_edges']],
                red_path_lengths=[len(p)-1 for p in info['paths']])


if __name__=='__main__':
    for widths in ([3,7,4,5,11,8,5,9],[33,7,41,5,11,8,5,9]):
        print(verify(widths))
