from pathlib import Path
s0=Path(__file__).with_name('verify_two_lane_connector.py').read_text()
if globals().get('FAN_AT_SPENT_POLE', False):
    old_fan="pent=[['A','U+',b],['A',b,'U-'],['A','U-','C']]"
    assert old_fan in s0
    s0=s0.replace(old_fan,"pent=[['A','U+',b],['A',b,'C'],[b,'U-','C']]")
exec(s0[:s0.index("h='H'+l")])
from binding_guard_charts import edge_star
from verify_split_connector_temporal_graft import mark
true_r=r
a,b='dummy.a','dummy.b'
for end,fresh in ((l,a),(a,b)):
    t=next(i for i,ro in enumerate(rs) if {'A','U+',end,r}==set(ro))
    tri,rs=edge_star(tri,rs,physical_edge(tri,rs,t,end,r),end,r,fresh)
mark(tri,rs,p,(a,b))
source_b=b
b='B0'
r=a
exec(s0[s0.index("h='H'+l"):s0.index('qset=images')])
r=true_r
b=source_b
n=actual(tri)
usmall=next(n[i][row.index('U+')] for i,row in enumerate(rs) if {'event1.Q1','U+','B2'}<=set(row))
def smallcell(pole):
    i,=[i for i,ro in enumerate(rs) if set(ro)=={pole,'U+',b,r} and n[i][ro.index('U+')]==usmall]
    return i
dome=[smallcell('A'),smallcell('B0')]
labels={ro:n[i][j] for i in dome for j,ro in enumerate(rs[i])}
newrows=[['A','B0',b,r],['A','B0','U+',b],['A','B0','U+',r]]
tri,_,_=replace_patch(tri,n,dome,[[labels[z] for z in row] for row in newrows])
rs=[ro for i,ro in enumerate(rs) if i not in dome]+newrows
assert tri.isSphere()
num=actual(tri);qv,=images('event1.Q1')
s1=Path(__file__).with_name('verify_two_lane_outward_transfer.py').read_text()
exec(s1[s1.index('def vv'):s1.index('def matched_edges')])
qn='event1.Q1'
print('UNIFIED',tri.size(),tri.isSphere(),records,flush=True)
s2=Path(__file__).with_name('verify_shared_binding_tag.py').read_text()
exec(s2[s2.index('def ids'):s2.index('s=p[1][-1];chosen')])
base=R.Triangulation3(tri);base_rows=[ro[:] for ro in rs]
s3=Path(__file__).with_name('verify_data_side_binding_arch.py').read_text()
exec(s3[s3.index('data_tri = None'):])
print('ARCHS',len(data_arch_options),flush=True)
tri,rs=data_tri,data_rows
left_split,right_split='dummy.a','dummy.b'
def check_registers(tri,rows,left_source):
    def direction(cell,x,y):return physical_edge(tri,rows,cell,x,y)
    marker=next(i for i,row in enumerate(rows) if 'land.work' in row)
    true=actual(tri)
    def corner(cell,role):return true[cell][rows[cell].index(role)]
    backing=direction(marker,'land.work','land.spent')
    assert backing.degree()==2
    assert len({direction(i,left_split,right_split).index() for i,row in enumerate(rows) if 'land.work' in row})==2
    loopcell=exact(rows,('A',qn,'U+','B2'))
    sitecell=next(i for i,row in enumerate(rows) if {'A',qn,w}<=set(row))
    loop=direction(loopcell,'A',qn)
    assert loop.isLoop() and loop.degree()==7 and loop==direction(sitecell,'A',qn)
    assert corner(loopcell,'B2')==corner(marker,'land.spent')
    station=direction(sitecell,qn,w)
    assert station==direction(exact(rows,('A','U+',r,w)),'A',w)
    assert {station.index()}=={direction(i,'A',w).index() for i,row in enumerate(rows) if {'A','H'+w,w}<=set(row)}
    assert len({corner(sitecell,w),corner(loopcell,qn),corner(marker,'land.spent'),corner(marker,'land.work')})==4
    site_ac,={direction(i,'A','C').index() for i,row in enumerate(rows) if {'A','C','H'+w}<=set(row)}
    assert site_ac==left_source and tri.isSphere()
    return dict(loop=loop.index(),backing=backing.index(),Qb=direction(loopcell,qn,'B2').index(),site=station.index(),source=site_ac)
leftcell=exact(rs,('A','C',l,left_split))
global_ac=physical_edge(tri,rs,leftcell,'A','C').index()
print(check_registers(tri,rs,global_ac),flush=True)
# Install two fresh, conventional guard sources in the registered left subedge.
from binding_guard_charts import subdivide_face
def add_guard_pair(tri,rows):
    first_guard,second_guard='guard.a','guard.b'
    for first,g in ((l,first_guard),(first_guard,second_guard)):
        t=exact(rows,('A','C',first,left_split))
        edge=physical_edge(tri,rows,t,first,left_split)
        assert edge.degree()==5
        tri,rows=edge_star(tri,rows,edge,first,left_split,g)
    for j,(a,b) in enumerate(zip((l,first_guard,second_guard),(first_guard,second_guard,left_split))):
        t=exact(rows,('A','C',a,b))
        di='Dguard.'+str(j)
        cells=[[di if k==f else z for k,z in enumerate(rows[t])] for f in range(4)]
        tri,rows,_=replace_patch(tri,rows,[t],cells)
    for i,g in enumerate((first_guard,second_guard)):
        t=exact(rows,('A','C',g,'Dguard.'+str(i)))
        tri,rows=subdivide_face(tri,rows,t,rows[t].index('Dguard.'+str(i)),'H'+g)
    for g in (first_guard,second_guard):
        cells=[(i,row) for i,row in enumerate(rows) if 'H'+g in row]
        assert len(cells)==6
        for pole,sheet in (('A','U+'),('C','U-')):
            active={physical_edge(tri,rows,i,pole,g).index() for i,row in enumerate(rows) if {pole,g,sheet}<=set(row)}
            lookup={physical_edge(tri,rows,i,pole,g).index() for i,row in cells if {pole,g}<=set(row)}
            assert len(active)==1 and active==lookup
        rail,={physical_edge(tri,rows,i,'A','C').index() for i,row in cells if {'A','C'}<=set(row)}
        check_registers(tri,rows,rail)
    return tri,rows,(first_guard,second_guard)
tri,rs,guards=add_guard_pair(tri,rs)
print(dict(cells=tri.size(),source_guards=guards,sphere=tri.isSphere()),flush=True)
