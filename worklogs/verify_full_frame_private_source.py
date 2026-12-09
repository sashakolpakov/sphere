"""Trace the inherited exterior source through a full passive-frame skip."""
from collections import deque
from three_private_dummy_chart import central_chart
from verify_buffered_ear_front import add_front
from verify_doubled_fan_pair_merger import join_named,replace_patch
from verify_forced_switch_port_order import actual,exact
from verify_open_pair_bridge import disk_inflate,mate,physical_edge

def check():
    tri,rows,paths,I,J=central_chart()
    # Materialize an exterior old receipt, with a physical edge to the old u.
    old=exact(rows,('A','u',*I[:2])); rr=rows[old]
    tri,rows,_=replace_patch(tri,rows,[old],[['Q_old']+rr[:f]+rr[f+1:] for f in range(4)])
    num=actual(tri)
    def one(z):
        a,={num[i][rr.index(z)] for i,rr in enumerate(rows) if z in rr}
        return a
    def end(j,z):
        path=paths[j]; k=min(path.index(z),len(path)-2)
        i=exact(rows,('A','U+',*path[k:k+2]))
        return num[i][rows[i].index(z)]
    a,b=J[0],J[-1]
    def val(i,z):return num[i][rows[i].index(z)]
    def namesat(z):return {val(i,z) for i,row in enumerate(rows) if z in row}


    s=[a,b];ne=[paths[2][-3],paths[4][2]]
    sp=['U+','A','u','b','v','C','U-']
    vx={}
    def lookup(p,q,z,v):
        i=exact(rows,(p,q,z,v))
        for n in (p,q,z,v):
            assert n not in vx or vx[n]==val(i,n),(n,vx[n],val(i,n))
            vx[n]=val(i,n)
    for x,y in zip(sp,sp[1:]):
        for z,v in zip(s,ne):lookup(x,y,z,v)
    ss=add_front(tri,num,[vx[z] for z in sp],[vx[z] for z in s],[vx[z] for z in ne],None,None,return_cells=True)
    for strip in ss:
        for t,(x,y) in zip(strip,zip(sp,sp[1:])):
            assert len(rows)==t
            rows.append([x,y,*s])
    num=actual(tri)

    line=[one('B0'),end(0,paths[1][0])]+[end(2,z) for z in paths[2][:-1]]+[end(4,z) for z in paths[4][1:]]+[end(6,paths[5][-1]),one('B6')]
    up,um=one('U+'),one('U-')
    alias=[['U+' if x==up else 'U-' if x==um else f'a{x}' for x in r] for r in num]
    line=[f'a{q}' for q in line]
    axis=disk_inflate(tri,alias,line);m=len(line)-1;faces=[]
    for k,tip in ((0,line[0]),(m-1,line[-1])):
        i=axis[k];f=next(f for f,v in enumerate(alias[i]) if v not in ('U+','U-',tip))
        faces.append([(i,f),mate(tri,(i,f))])
    for left,_ in faces:tri.tetrahedron(left[0]).unjoin(left[1])
    for j in (0,1):join_named(tri,alias,faces[0][j],faces[1][j],{line[0]:line[-1]})
    assert tri.isSphere()
    named=dict(zip(line,['B0',paths[1][0],*paths[2][:-1],*paths[4][1:],paths[5][-1],'B6']))
    named.update({'U+':'U+','U-':'U-'})
    rows.extend([[named[z] for z in alias[i]] for i in axis])
    num=actual(tri)
    def native(rowlabels):
        i=exact(rows,rowlabels)
        return dict(zip(rows[i],num[i]))
    lhs=paths[0][-3:-1];rhs=paths[6][1:3]
    names=['A','U+','B0','U-','C']
    facts={**native(('A','U+',*lhs)),**native(('B0','U+',*lhs)),**native(('C','U-',*lhs)),**native(('A','U+',*rhs))}
    spine=[facts[z] for z in names]
    ends=[facts[lhs[1]],facts[rhs[0]]]
    near=[facts[lhs[0]],facts[rhs[1]]]
    res=add_front(tri,num,spine,ends,near,None,None,return_cells=True)
    for bank,strip in enumerate(res):
        for j,t in enumerate(strip):
            rows.append([names[j],names[j+1],lhs[1],rhs[0]])
    num=actual(tri)
    def lookup(tag,others):
        found={val(i,tag) for i,row in enumerate(rows) if {tag,*others}<=set(row)}
        single,=found
        return single
    receipt=one('Q_old')
    outside=lookup('u',{'Q_old'});inner=lookup('u',{'L0'});g=one(J[2])
    assert outside!=inner
    assert len({physical_edge(tri,num,i,outside,receipt).index() for i,row in enumerate(num)
                if {outside,receipt}<=set(row)})==1
    mout=lookup('m0',{'L0'});minside=lookup('m0',{'L0.in'})
    # The relative dual graph includes every dummy arm, with fixed two-edge
    # collars of the real arms. Its components concern this support only.
    inside=set(sum(paths[1:6],[]))
    for j in (0,6,7):
        inside.update(paths[j][:3]);inside.update(paths[j][-3:])
    allow={i for i,row in enumerate(rows)
           if not any(z.startswith(('s','x')) and z not in inside for z in row)}
    allow-=set(res[0])
    def component(point):
        seen={i for i in allow if point in num[i]}
        todo=deque(seen)
        while todo:
            tet=tri.tetrahedron(todo.pop())
            for f in range(4):
                j=tet.adjacentTetrahedron(f).index()
                if j in allow and j not in seen:
                    seen.add(j);todo.append(j)
        return seen
    source=component(outside);sink=component(g)
    assert source.isdisjoint(sink)
    vertices=lambda cells:{point for i in cells for point in num[i]}
    assert {inner,minside,mout}<=vertices(sink)
    live=[num[res[0][0]][0]]+[num[i][1] for i in res[0]]
    assert vertices(source)&vertices(sink)==set(live)
    def edges(cells):return {tri.tetrahedron(i).edge(k).index() for i in cells for k in range(6)}
    common=edges(source)&edges(sink)
    assert common=={tri.tetrahedron(i).edge(0).index() for i in res[0]} and len(common)==4
    assert tri.isSphere()
    return dict(tetrahedra=tri.size(),full_frame_cost=2*(len(sp)-1),
                old_receipt_to_outer_u=True,outer_u_and_guard_in_one_relative_dual_component=False,
                both_m_copies_reach_guard=True,shared_rail_degrees=sorted(tri.edge(i).degree() for i in common))

if __name__=='__main__':
    print(check())
