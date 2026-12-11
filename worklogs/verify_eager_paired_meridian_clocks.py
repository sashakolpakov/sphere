"""Compare removing each cap union immediately with removing both at the end."""

from verify_two_successive_paired_meridian_clocks import (
    R, crush, exterior_rows, initial, mark_tuple_path, pocket, reconnect,
    refill_closed, roots, run, section, slit, tower_pair,
)
from verify_released_disk_marked_bypass import disk_crush
def release(m,off,height,g,rt):
 slit(m,off+5,g+3,height);slit(m,off+11,g,height)
 r=exterior_rows(m)[0];x=r[0].vertex(r[2]).index()
 return refill_closed(m,roots(m)[rt],x,height,return_mesh=True)[0]
def remove(m,dep,off,g):
 v,e,f=section(m,dep,off,g)
 bad={tr.index() for tr in m.triangles() if tr.index() not in f and all(tr.vertex(i).index() in v for i in range(3)) and sum(tr.edge(i).index() in e for i in range(3))>=2}
 ref,_,fi,_,old=mark_tuple_path(m,[],bad,set())
 out,_,kept=disk_crush(ref,{fi[j] for j in f},[])
 image={i:out.tetrahedron(kept[j]) for i,j in old.items() if j in kept}
 gate=tower_pair(m,image,g,dep)
 aa,bb=gate[dep-1]
 a,p,t,d,k=aa;b,pp,tt,dd,kk=bb
 block=pocket(out,(aa,bb));assert len(block)==8
 a.unjoin(d);b.unjoin(dd);ar=[0]*4;ar[p]=pp;ar[t]=tt;ar[d]=dd;ar[k]=kk
 a.join(d,b,R.Perm4(*ar));good=a.component()
 if off==0:
  for i,n in image.items():
   if n.component()==good:n.setDescription(m.tetrahedron(i).description())
 return out.triangulateComponents()[good.index()]
def joint(h,gs):
 m=run(h,*gs);o,im=crush(m,h,gs);o,js=reconnect(o,im,m,gs,h)
 j=js[0][0][0].component().index()
 return o.triangulateComponents()[j]
def early(h,gs):
 m=initial(h)
 for i,g in enumerate(gs):
  height=h-i;m=release(m,23*i,height,g,2*i)
  m=remove(m,height,23*i,g)
  assert m.isSphere()
  if i==0:first_size=m.size()
 return first_size,m
if __name__=='__main__':
 for h in (3,4):
  for schedule in ((50,55),(55,50)):
   first,immediate=early(h,schedule)
   simultaneous=joint(h,schedule)
   assert immediate.isoSig()==simultaneous.isoSig()
   print(h,schedule,first,immediate.size())
