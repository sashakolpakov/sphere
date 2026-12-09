from verify_reordered_private_rail_joins import *
from verify_split_connector_temporal_graft import graft_backing_pocket,opposite_shield
from verify_refined_opposite_page import fold_page
import inspect
import verify_forced_switch_port_order as program

v='guard.after.r'
native=next(z.simplex().index() for z in physical_edge(tri,rs,front,r,w).embeddings() if set(rs[z.simplex().index()])=={'A','C',r,w})
assert physical_edge(tri,rs,native,'A','C')==physical_edge(tri,rs,h0,'A','C')
tri,rs=edge_star(tri,rs,physical_edge(tri,rs,native,r,w),r,w,v)
extra=[]
if globals().get('KEEP_REFILL_FRINGE',False):
    t='permanent.inert'
    item=exact(rs,('A','C',v,w))
    assert physical_edge(tri,rs,item,v,w).degree()==5
    tri,rs=edge_star(tri,rs,physical_edge(tri,rs,item,v,w),v,w,t)
    extra=[t]
for i,(left,right) in enumerate(((l,left_split),(r,v),(v,extra[0] if extra else w))):
    t,=[t for t,row in enumerate(rs) if set(row)=={'A','C',left,right}]
    newlab='Drenew.'+str(i)
    ns=[[newlab if k==f else z for k,z in enumerate(rs[t])] for f in range(4)]
    tri,rs,_=replace_patch(tri,rs,[t],ns)
for guard,owner in ((left_split,'Drenew.0'),(v,'Drenew.1')):
    t=exact(rs,('A','C',guard,owner));tri,rs=subdivide_face(tri,rs,t,rs[t].index(owner),'H'+guard)

rim=p[0][:-1]+[left_split,right_split,r,v]+extra+p[2][2:]
cuts=[p[0][2],left_split,p[2][4],p[2][6]]
tri,rs,arms=graft_backing_pocket(tri,rs,rim,cuts,(left_split,right_split),True)
s=inspect.getsource(program.switch_at).replace('r,r2=paths[j+1][1:3]',"""right_index=paths[j+1].index('guard.after.r') if j==1 else 1
    r,r2=paths[j+1][right_index:right_index+2]""")
ns=dict(vars(program));exec(s,ns);widened=ns['switch_at']
for j in (1,3):
    tri,rs=widened(tri,rs,arms,j,marked=True)
    print('widened',j,tri.size(),flush=True)
tri,rs,_=fold_page(tri,rs,arms,2,working_source=True)
end,strips=opposite_shield(tri,rs,arms,2)
n=actual(tri)
def ev(i,z):return n[i][rs[i].index(z)]
def e(i,z,s):return physical_edge(tri,rs,i,z,s)
bb=next(i for i,row in enumerate(rs) if 'land.spent' in row)
b=ev(bb,'land.spent'); hf='H'+left_split;hj='H'+cuts[0]
outside,=[i for i,row in enumerate(rs) if {'A','C',hf,'oldB0'}<=set(row) and ev(i,'oldB0')==b]
fac=tri.tetrahedron(outside);f=rs[outside].index('oldB0')
bridge=fac.adjacentTetrahedron(f).index()
assert set(rs[bridge])=={'A','C',hf,hj}
rail=e(bridge,'A','C')
for guard in (v,'s0.1'):
    source=[i for i,row in enumerate(rs) if 'H'+guard in row]
    assert len(source)==6
    ac,={e(i,'A','C').index() for i in source if {'A','C'}<=set(rs[i])}
    assert ac==rail.index()
    for pole,hub in (('A','U+'),('C','U-')):
        # Adjacent live outer site w certifies the post-K working fan.
        solid={e(i,pole,guard).index() for i,row in enumerate(rs) if {pole,hub,guard}<=set(row)}
        incoming={e(i,pole,guard).index() for i in source if {pole,guard}<=set(rs[i])}
        print('guard rays',guard,pole,solid,incoming,flush=True)
        assert len(incoming)==1 and incoming==solid
print('STOCK',tri.size(),rail.index(),b,ev(bridge,hf),bridge,tri.isSphere(),flush=True)
# Identify the positive angular interval of the pending reserve, distinguishing
# its normal source endpoints and the still-active, exterior data H_w.
word=[(rs[z.simplex().index()][z.vertices()[2]],z.simplex().vertex(z.vertices()[2]).index())
      for z in rail.embeddings()]
lab=[z for z,_ in word]
def cyclic_part(seq,left,right):
    i=seq.index(left);x=seq[i:]+seq[:i]
    return x[:x.index(right)+1]
parts=[cyclic_part(s,'Hs0.1','H'+v) for s in (lab,lab[::-1])]
inner,=[z for z in parts if hf in z and hj in z]
assert 'H'+w not in inner
print('inside pending',inner,flush=True)
