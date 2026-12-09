"""Replay one inherited source halo through two marked spatial generations."""
from collections import defaultdict
import regina as R
from verify_doubled_fan_pair_merger import join_named,replace_patch
from verify_open_pair_bridge import initial,physical_edge,occurrence,switch,disk_inflate
from verify_refined_passive_bridge import install_pages,refined_pillow
from verify_forced_switch_port_order import switch_at,exact,actual
from verify_stellar_marked_page_fold import marked_fold
from verify_second_open_strip_split import graft

def template(paths):
    tri=R.Triangulation3();rows=[];faces=defaultdict(list)
    def enter(row,flag,end,sign,i):
        t=tri.size();tri.newTetrahedron();rows.append(row)
        for f in range(4):
            face=row[:f]+row[f+1:]
            tag=(flag,sign if flag=='c' else '') if len(end)==2 and set(end)<=set(face) else None
            if not any(z in sites for z in face):tag=('region',i)
            faces[tuple(sorted(face)),tag].append((t,f))
    sites={z for p in paths for z in p}
    for i,path in enumerate(paths):
        x,y=path[0],path[-1]
        for side,ext in (('+','A'),('-','C')):
            u,v,t='U'+side,'V'+side,'T'+side
            if i%2==0:
                b=f'B{i}'
                items=[(None,[pole,u,z,w]) for z,w in zip(path,path[1:]) for pole in (b,ext)]
                items += [(None,[b,u,t,end]) for end in (x,y)]
                items += [('c',[b,t,x,y]),('c',[b,v,x,y]),('c',[t,v,x,y]),('p',['B',v,x,y]),('p',[b,v,x,y])]
            else:
                items=[(None,[pole,v,z,w]) for z,w in zip(path,path[1:]) for pole in ('B',ext)]
                items += [(None,[ext,v,t,end]) for end in (x,y)]
                items += [('c',[ext,t,x,y]),('c',[ext,u,x,y]),('c',[t,u,x,y])]
            for flag,row in items:enter(row,flag,(x,y),side,i)
    for j,x in enumerate((paths[0][0],paths[-1][-1])):
        for side,ext in (('+','A'),('-','C')):
            rad=[ext,'U'+side,'T'+side,'V'+side,'B']
            for z,w in zip(rad,rad[1:]):enter(['oldU'+side,z,w,x],None,(),side,'caps')
    bound=[]
    for key,parts in faces.items():
        assert len(parts) in (1,2),(key,parts)
        if len(parts)==2:join_named(tri,rows,*parts)
        else:bound.append(key)
    assert tri.isBall(),(tri.isValid(),tri.homology(),len(bound))
    return tri,rows

def check():
    widths=[9,5,9,5]
    tri,names,paths=initial(widths);tri,names=install_pages(tri,names,paths)
    tri,names=switch_at(tri,names,paths,1,marked=True)
    x,y=paths[1][0],paths[1][-1]
    g=paths[0][-2];l=paths[0][-3];r=paths[2][1]
    rim=paths[0][:-1]+paths[2][1:]
    num=actual(tri)
    nums={}
    i=exact(names,('A','U+',*paths[0][:2]))
    for z in ('A','U+'):nums['oldU+' if z=='U+' else z]=num[i][names[i].index(z)]
    i=exact(names,('C','U-',*paths[0][:2]))
    for z in ('C','U-'):nums['oldU-' if z=='U-' else z]=num[i][names[i].index(z)]
    i=exact(names,('B0','U+',*paths[0][:2]))
    nums['B']=num[i][names[i].index('B0')]
    for path,arm in ((paths[0],paths[0][:-1]),(paths[2],paths[2][1:])):
        for z in arm:
            h=min(path.index(z),len(path)-2);i=exact(names,('A','U+',*path[h:h+2]))
            nums[z]=num[i][names[i].index(z)]
    pieces=[rim[:rim.index(l)+1],[l,g,r],rim[rim.index(r):]]
    portal,lib=template(pieces)
    support=set()
    for side,ext in (('+','A'),('-','C')):
        for a,b in zip(rim,rim[1:]):
            for pole in (ext,'B'):
                target={nums['oldU'+side],nums[pole],nums[a],nums[b]}
                candidates=[i for i,row in enumerate(num) if set(row)==target]
                assert len(candidates)==1,(side,pole,a,b,candidates)
                support.add(candidates[0])
    nxt=1+max(z for row in num for z in row)
    for z in sorted({v for row in lib for v in row}-set(nums)):nums[z]=nxt;nxt+=1
    tr,num,keep=graft(tri,num,support,portal,[[nums[z] for z in r] for r in lib])
    def old(z):
        return 'old'+z if (z.startswith(('U','V','T','B','event'))) else z
    names=[[old(z) for z in row] for i,row in enumerate(names) if i in keep]+lib
    cell=[exact(names,k) for k in (('T+','A','V+',l),('V+','A',l,g))]
    tr,names,_=replace_patch(tr,names,cell,[['T+',g,u,v] for u,v in (('V+','A'),('A',l),(l,'V+'))])
    assert tr.isSphere()
    before=tr.size()
    central,_=refined_pillow(tr,names,l,r)
    for pole,side in (('A','+'),('C','-')):
        F=[pole,l,r]
        switch(tr,names,occurrence(tr,names,F,'U'+side),central[frozenset(F)][0],pole,l)
    axis=disk_inflate(tr,names,['B0',l,r,'B2'])
    i=exact(names,('A','U+',*pieces[0][-2:]))
    live=tr.tetrahedron(i).vertex(names[i].index(l)).index()
    tr,names,info=marked_fold(tr,names,axis,l,r,'B0','B2',live,prefix='cleanup.')
    from verify_buffered_ear_front import add_front
    ns=actual(tr)
    left=pieces[0][-2];left2=pieces[0][-3];right=pieces[2][1];right2=pieces[2][2]
    def val(cell,z):return ns[cell][names[cell].index(z)]
    i=exact(names,('A','U+',left,left2)); k=exact(names,('C','U-',left,left2))
    bi=exact(names,('U+','B0',left,left2));v=exact(names,('U+','A',right,right2))
    sp=[val(i,'A'),val(i,'U+'),val(bi,'B0'),val(k,'U-'),val(k,'C')]
    strips=add_front(tr,ns,sp,[val(i,left),val(v,right)],[val(i,left2),val(v,right2)],info['Q'],
                     [[page[1],page[3]] for page in info['page_sides']],return_cells=True)
    for side in strips:
        for a,ix in enumerate(side):
            assert ix==len(names)
            names.append([['A','U+','B0','U-','C'][a],['A','U+','B0','U-','C'][a+1],left,right])
    num=actual(tr)
    def ids(z):return {num[i][row.index(z)] for i,row in enumerate(names) if z in row}
    info['Q'],=ids('cleanup.Q0');bigsmall=ids('cleanup.L0');adj={n for row in num if info['Q'] in row for n in row}
    sm,=adj&bigsmall; bg,=bigsmall-{sm};info['cap_vertices']=[sm,bg]
    # Read the actual old cap on the Q bank and the new gap cap, using the
    # original passive edge owners on the right of the preceding y pivot.
    old_q,=ids('oldevent1.Q0')
    old_small,=ids('oldevent1.L0') & {v for row in num if old_q in row for v in row}
    old_z,=ids('oldevent1.Z1')
    old_y,=ids(y) & {v for row in num if old_z in row for v in row}
    dname='D'+str(widths[0]+widths[1])
    di=exact(names,(dname,'H'+y,'A',y)); new_i=exact(names,(dname,'H'+r,'A',r))
    chain=[old_small,old_z,old_y,num[di][names[di].index('H'+y)],
           num[di][names[di].index(dname)],num[new_i][names[new_i].index('H'+r)],
           num[new_i][names[new_i].index(r)],bg]
    assert len(set(chain))==8
    for a,b in zip(chain,chain[1:]):
        assert len({physical_edge(tr,num,i,a,b).index() for i,row in enumerate(num) if {a,b}<=set(row)})==1
    gt,=ids(g); tv=ids('T+')
    assert len(tv)==1
    assert any({gt,old_q}<=set(row) for row in num)
    archive,=tv
    assert any({gt,archive}<=set(row) for row in num)
    assert tr.isSphere()
    return dict(before_cleanup=before,after_cleanup_and_shield=tr.size(),
                original_buffer_gates=(l,r),prior_small_to_new_big=len(chain)-1,
                retained_ear_guard=True,retained_archive_guard=True)


if __name__=='__main__':
    print(check())
