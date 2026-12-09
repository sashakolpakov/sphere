"""Test both original guard flanks at each end of a later genuine temporal toggle."""
from verify_inherited_guard_cleanup import template
from verify_forced_switch_port_order import actual,exact,switch_at,order_on_rail,same_cyclic
from verify_open_pair_bridge import initial,occurrence,switch,disk_inflate,physical_edge
from verify_refined_passive_bridge import install_pages,refined_pillow
from verify_stellar_marked_page_fold import marked_fold
from verify_second_open_strip_split import graft
def temporal_chart(sides,*,opposite=False,parity=0,cut_positions=None):
    widths=([7,7] if parity else [7,4])*(len(sides)+1)
    tri,names,p=initial(widths);tri,names=install_pages(tri,names,p)
    gaps=list(range(1,len(p)-1,2))
    for j,side in zip(gaps,sides):
        tri,names=switch_at(tri,names,p,j,marked=True,guard_at_right=side if not parity else False)
    if opposite or parity:
        from verify_opposite_marked_register import mark_opposite
        for j,side in zip(range(2,len(p),2),sides):
            tri,names,_=mark_opposite(tri,names,p,j,shield=True,guard_at_right=side if parity else False)
    num=actual(tri)
    def val(i,z):return num[i][names[i].index(z)]
    def get(labels,z):return val(exact(names,labels),z)
    ns={}; hubbase='V' if parity else 'U'
    btag='B' if parity else 'B0'
    for pole,side in (('A','+'),('C','-'),(btag,'+')):
        hub=hubbase+side
        ix=exact(names,(pole,hub,*p[parity][:2]))
        ns['B' if pole==btag else pole]=val(ix,pole)
        ns['oldU'+side]=val(ix,hub)
    rim=[]
    for j in range(parity,len(p),2):
        arm=p[j][int(j!=parity):len(p[j])-int(j!=len(p)-2+parity)]
        rim.extend(arm)
        for z in arm:
            k=min(arm.index(z),len(arm)-2)
            ns[z]=get(('A',hubbase+'+',*arm[k:k+2]),z)
    gaps=[j+parity for j in gaps]
    gs=[p[j+1][1] if right else p[j-1][-2] for j,right in zip(gaps,sides)]
    if cut_positions is not None:
        assert len(cut_positions) == len(gs)
        gs = [p[arm][position] for arm, position in cut_positions]
    # The opposite birth uses the C--V- sector of its quadrangular fold.
    # Read representatives outside the temporal ball, using physical edge IDs.
    key=('C',hubbase+'-') if parity else (btag,hubbase+'+')
    t0=exact(names,(*key,*p[parity][:2]))
    bank=physical_edge(tri,names,t0,*key)
    tags={}; expected={}
    for j in gaps:
        old_caps={val(i,z) for i,rr in enumerate(names) for z in rr
                  if z in ((f'o{j}.L0',f'o{j}.L1') if parity else (f'event{j}.L0',))}
        archived={val(i,p[j][0]) for i,rr in enumerate(names) if p[j][0] in rr and 'T+' in rr}
        assert len(archived)==1
        large,=[c for c in old_caps if any(c in rr and archived<=set(rr) for rr in num)]
        av,bv=val(t0,key[0]),val(t0,key[1])
        occ=[(i,next(f for f,v in enumerate(rr) if v not in (av,bv,large)))
             for i,rr in enumerate(num) if {av,bv,large}<=set(rr)
             and physical_edge(tri,num,i,av,bv)==bank]
        assert len(occ)==2
        assert tri.tetrahedron(occ[0][0]).triangle(occ[0][1])==tri.tetrahedron(occ[1][0]).triangle(occ[1][1])
        tags[j]=occ[0]
    read=lambda tri,tags,edge: order_on_rail(tri,edge,{j:tri.tetrahedron(i).triangle(f) for j,(i,f) in tags.items()})
    assert same_cyclic(read(tri,tags,bank),gaps)
    cuts=[0,*map(rim.index,gs),len(rim)-1]
    pieces=[rim[a:b+1] for a,b in zip(cuts,cuts[1:])]
    assert all(len(z)>=3 for z in pieces)
    tab,lib=template(pieces)
    sets={}
    for i,row in enumerate(num):sets.setdefault(frozenset(row),[]).append(i)
    support=set()
    for side,ext in (('+','A'),('-','C')):
        for a,b in zip(rim,rim[1:]):
            for z in (ext,'B'):
                n,=sets[frozenset((ns[z],ns['oldU'+side],ns[a],ns[b]))]
                support.add(n)
    fresh=1+max(max(row) for row in num)
    for z in sorted({z for row in lib for z in row}-set(ns)):ns[z]=fresh;fresh+=1
    av,bv=val(t0,key[0]),val(t0,key[1])
    tri,libvals,keep=graft(tri,num,support,tab,[[ns[z] for z in row] for row in lib])
    tags={j:(keep[i],f) for j,(i,f) in tags.items()}
    oldbank=physical_edge(tri,libvals,tags[gaps[0]][0],av,bv)
    assert same_cyclic(read(tri,tags,oldbank),gaps)
    new_tags={}
    for j,g in zip(gaps,gs):
        wanted={ns['T+'],ns['U+'],ns[g]}
        i=next(i for i,r in enumerate(libvals) if wanted<=set(r))
        new_tags[j]=(i,next(f for f,v in enumerate(libvals[i]) if v not in wanted))
    newbank=physical_edge(tri,libvals,new_tags[gaps[0]][0],ns['T+'],ns['U+'])
    assert same_cyclic(read(tri,new_tags,newbank),gaps)
    def old(z):return 'old'+z if z.startswith(('U','V','T','B','event','o','park')) else z
    names=[[old(z) for z in row] for t,row in enumerate(names) if t in keep]+lib
    num=actual(tri)
    return tri,names,pieces,gs

def check(sides):
    tri,names,pieces,gs=temporal_chart(sides)
    def val(i,z):return num[i][names[i].index(z)]
    # Native D/H pages of the old buffer at the ends, now used as real toggles.
    x,y=gs
    central,_=refined_pillow(tri,names,x,y)
    for pole,side in (('A','+'),('C','-')):
        F=[pole,x,y]
        switch(tri,names,occurrence(tri,names,F,'U'+side),central[frozenset(F)][0],pole,x)
    axis=disk_inflate(tri,names,['B0',x,y,'B2'])
    i=exact(names,('A','U+',*pieces[0][-2:]))
    live=tri.tetrahedron(i).vertex(names[i].index(x)).index()
    tri,names,info=marked_fold(tri,names,axis,x,y,'B0','B2',live,prefix='current.')
    num=actual(tri)
    def copies(z):return {val(i,z) for i,row in enumerate(names) if z in row}
    def branch(site,tip):
        found={val(i,site) for i,row in enumerate(names) if site in row and tip in num[i]}
        x,=found;return x
    pattern=[]
    for j,z in zip((1,3),gs):
        oldq,=copies(f'oldevent{j}.Q0')
        archive,=copies('T+')
        large=info['cap_vertices'][1]
        element=(branch(z,oldq)==branch(z,large),branch(z,archive)==branch(z,large))
        pattern.append(element)
    assert pattern==[(not sides[0],True),(sides[1],True)] and tri.isSphere()
    return dict(right_flanks=sides,guard_stations=gs,old_Q_and_T_on_large_bank=pattern,
                new_sphere=tri.isSphere())

if __name__=='__main__':
    for left in (False,True):
        for right in (False,True):
            print(check((left,right)))
