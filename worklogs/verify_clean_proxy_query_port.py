"""Run a clean interior data query on the measured outward Qw, assuming its arrival."""
from verify_two_lane_outward_transfer import tri,rs,p,w
from verify_forced_switch_port_order import actual,exact,switch_at
from verify_inherited_guard_cleanup import template
from verify_second_open_strip_split import graft
from verify_opposite_marked_register import mark_opposite
from verify_open_pair_bridge import physical_edge
from verify_open_passive_tail import split_rail,page,ring,rail_at
from itertools import pairwise
tri,rs=switch_at(tri,rs,p,3,marked=True)
rim=p[0][:-1]+p[2][1:-1]+p[4][1:];cuts=[0,2,4,rim.index(w),rim.index(p[2][6]),rim.index(p[4][4]),len(rim)-1];arms=[rim[a:b+1] for a,b in pairwise(cuts)]
num=actual(tri);names={}
for ext,hub,new in [('A','U+','oldU+'),('C','U-','oldU-')]:
 i=exact(rs,[ext,hub,*rim[:2]]);names[ext]=num[i][rs[i].index(ext)];names[new]=num[i][rs[i].index(hub)]
i=exact(rs,['B0','U+',*rim[:2]]);names['B']=num[i][rs[i].index('B0')]
for j,z in enumerate(rim):
 k=min(j,len(rim)-2);i,=[i for i,vv in enumerate(rs) if set(vv)=={'A','U+',*rim[k:k+2]} and num[i][vv.index('U+')]==names['oldU+']]
 names[z]=num[i][rs[i].index(z)]
desired={frozenset((names[a],names[b],names[x],names[y])) for (x,y) in pairwise(rim) for a,b in [('A','oldU+'),('C','oldU-'),('B','oldU+'),('B','oldU-')]}
support={i for i,row in enumerate(num) if frozenset(row) in desired};assert len(support)==len(desired)
tab,lib=template(arms);fresh=tri.countVertices()
for z in sorted({s for nr in lib for s in nr}-set(names)):
 names[z]=fresh;fresh+=1
tri,_,keep=graft(tri,num,support,tab,[[names[z] for z in nr] for nr in lib])
def old(x):return 'old'+x if x.startswith(('U','V','B','T','event','o')) else x
rs=[[old(z) for z in row] for i,row in enumerate(rs) if i in keep]+lib
assert len(arms)==6 and arms[2][-1]==arms[3][0]==w
for k in [1,3]:
 tri,rs=switch_at(tri,rs,arms,k,marked=True)
for k in [2,4]:
 tri,rs,_=mark_opposite(tri,rs,arms,k,shield=True)
num=actual(tri);hw='H'+w
def v(i,z):return num[i][rs[i].index(z)]
def ids(z):return {v(i,z) for i,row in enumerate(rs) if z in row}
split_rail(tri,rs,page(rs,'x0','D0'),page(rs,'s4.4','D33'))
split_rail(tri,rs,page(rs,'s0.2','D2'),page(rs,'x5','D39'))
even=rail_at(tri,rs,page(rs,'x0','D0')).index();odd=rail_at(tri,rs,page(rs,'x5','D39')).index()
ac={physical_edge(tri,rs,i,'A','C').index() for i,row in enumerate(rs) if {'A','C'}<=set(row)}
num=actual(tri);qtrue,=ids('oldevent1.Q0');qtip,={v(i,w) for i,row in enumerate(rs) if w in row and qtrue in num[i]}
roles={}
for tip in ids(w):
 h,={v(i,hw) for i,row in enumerate(rs) if {w,hw}<=set(row) and v(i,w)==tip}
 ach={physical_edge(tri,rs,i,'A','C').index() for i,row in enumerate(rs) if {'A','C',hw}<=set(row) and v(i,hw)==h}
 roles[tip]=ach
assert len(roles)==3 and all(len(a)==1 for a in roles.values())
reached={next(iter(a)) for a in roles.values()}
assert len(reached)==3 and {even,odd}<=reached<=ac
archive,=reached-{even,odd}
assert roles[qtip]=={even}
tplus,=ids('T+')
archive_station,=[tip for tip,rails in roles.items() if rails=={archive}]
assert any({archive_station,tplus}<=set(row) for row in num)
# Other earlier chart AC edges are disjoint from the reachable three.
a0={physical_edge(tri,rs,i,'A',w).index() for i,row in enumerate(rs) if {'A',w}<=set(row) and qtrue in num[i]}
a1={physical_edge(tri,rs,i,'A',hw).index() for i,row in enumerate(rs) if {'A',w,hw}<=set(row) and physical_edge(tri,rs,i,'A',w).index() in a0}
a2={physical_edge(tri,rs,i,'A','C').index() for i,row in enumerate(rs) if {'A','C',hw}<=set(row) and physical_edge(tri,rs,i,'A',hw).index() in a1}
assert a2==roles[qtip] and len(a0)==len(a1)==1 and tri.isSphere()
print(dict(true_station_daughters=len(roles),strong_source_rail=next(iter(a2)),
           even=even,odd=odd,historical=archive,final_tetrahedra=tri.size()))

def first_bridge_tip(prefix, left, right):
    """Follow true-private Q/S/Z/tip/H occurrences to one particular bridge cell."""
    q,=ids(prefix+'Q0')
    caps=ids(prefix+'L0')
    small,=[c for c in caps if any({c,q}<=set(row) for row in num)]
    large,=caps-{small}
    output=[]
    for i,tip in enumerate((left,right)):
        point,=ids(prefix+'Z'+str(i))
        assert any({small,point}<=set(row) for row in num)
        live,={v(i,tip) for i,ro in enumerate(rs) if tip in ro and point in num[i]}
        central,={v(i,tip) for i,ro in enumerate(rs) if tip in ro and large in num[i]}
        assert central!=live
        cells=[]
        for daughter in (live,central):
            witness,={v(i,'H'+tip) for i,ro in enumerate(rs)
                      if {tip,'H'+tip}<=set(ro) and v(i,tip)==daughter}
            pi,=[i for i,ro in enumerate(rs)
                 if set(ro)=={'A','C','H'+left,'H'+right} and v(i,'H'+tip)==witness]
            cells.append(pi)
        output.append(tuple(cells))
    assert output[0]==output[1] and output[0][0]!=output[0][1]
    return tuple(physical_edge(tri,rs,i,'A','C').index() for i in output[0])

for gap in (1,3):
    paths=first_bridge_tip('event'+str(gap)+'.',arms[gap][0],arms[gap][-1])
    assert paths==(even,archive),paths
# The original enriched birth was established before this receiver. Its own
# two old cells are still identifiable although their later cohort is unstated.
old_pair=first_bridge_tip('oldevent1.',p[1][0],p[1][-1])
print(dict(current_first_bridge_banks=(even,archive),inherited_bridge_rails=old_pair))
