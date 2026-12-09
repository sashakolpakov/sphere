"""Check peripheral homology of the owner-merger reset by an independent cocycle.

The dual face cochain is constrained by every edge relation of the truncated
three-manifold. Its restriction is transferred to the actual vertex-link graph.
A primitive image certifies sphere filling here only because the global checker
also verifies that the truncated component is a solid torus.
"""
import sys
from collections import defaultdict, deque
import regina as R
from verify_owner_merger_reset import check_reset
import sympy as S
from math import gcd,lcm
parameters = tuple(map(int, sys.argv[1:])) or (5, 0, 3)
data = check_reset(*parameters)
out, kept, cones, owners = (data[k] for k in ('tri', 'kept', 'cones', 'owners'))
facevar={};ends=[]
for t in out.tetrahedra():
 for f in range(4):
  if (t.index(),f) in facevar:continue
  u=t.adjacentTetrahedron(f);p=t.adjacentGluing(f)
  j=len(ends);ends.append((t.index(),u.index()))
  facevar[t.index(),f]=(j,1);facevar[u.index(),p[f]]=(j,-1)
parent=list(range(out.size()))
def root(i):
 while parent[i]!=i:i=parent[i]
 return i
chords=[]
for j,(a,b) in enumerate(ends):
 ra,rb=root(a),root(b)
 if ra!=rb:parent[ra]=rb
 else:chords.append(j)
cols={v:i for i,v in enumerate(chords)}
mat=[]
for e in out.edges():
 row=[0]*len(chords)
 em=list(e.embeddings())
 for k,x in enumerate(em):
  t=x.simplex();p=x.vertices();f=p[2]
  u=t.adjacentTetrahedron(f)
  assert u==em[(k+1)%len(em)].simplex(),(e.index(),k,t.index(),u.index(),[z.simplex().index() for z in em])
  j,sign=facevar[t.index(),f]
  if j in cols:row[cols[j]]+=sign
 mat.append(row)
ns=S.Matrix(mat).nullspace();print('dual H1',len(ns),flush=True)
assert len(ns)==1
v=ns[0];den=lcm(*(z.q for z in v));vec=[int(z*den) for z in v];factor=gcd(*vec);vec=[z//factor for z in vec]
val={j:vec[i] for j,i in cols.items()}
V=next(v for v in out.vertices() if v.isIdeal()).index()
nodes={(t.index(),k) for t in cones for k in range(4) if t.vertex(k).index()==V}
adj=defaultdict(list)
for t,k in nodes:
 tet=out.tetrahedron(t)
 for f in range(4):
  if f==k:continue
  u=tet.adjacentTetrahedron(f);p=tet.adjacentGluing(f);other=(u.index(),p[k])
  if other not in nodes:continue
  j,sg=facevar[t,f];adj[t,k].append((other,sg*val.get(j,0),(t,f)))
potential={};nonzero=[]
for start in nodes:
 if start in potential:continue
 potential[start]=0;queue=[start]
 while queue:
  n=queue.pop()
  for m,w,tag in adj[n]:
   if m in potential:
    z=potential[n]+w-potential[m]
    if z:nonzero.append((z,n,m,tag))
   else:potential[m]=potential[n]+w;queue.append(m)
assert not nonzero
print('New-region induced dual-graph image: zero; V-link triangles:', len(nodes))
allnodes={(t.index(),k) for t in out.tetrahedra() for k in range(4) if t.vertex(k).index()==V}
alladj=defaultdict(list)
for t,k in allnodes:
 tet=out.tetrahedron(t)
 for f in range(4):
  if f==k:continue
  u=tet.adjacentTetrahedron(f);p=tet.adjacentGluing(f);m=(u.index(),p[k])
  assert m in allnodes
  j,sg=facevar[t,f];alladj[t,k].append((m,sg*val.get(j,0)))
def image_gcd(nodes):
 pot={};zs=[]
 for start in nodes:
  if start in pot:continue
  pot[start]=0;queue=[start]
  while queue:
   n=queue.pop()
   for m,w in alladj[n]:
    if m not in nodes:continue
    if m in pot:zs.append(pot[n]+w-pot[m])
    else:pot[m]=pot[n]+w;queue.append(m)
 return gcd(*zs)
newnodes=set(nodes)
for i in range(14):
 print('expanded',i,len(nodes),image_gcd(nodes),flush=True)
 nodes|={m for n in nodes for m,w in alladj[n]}
ownerregions={n for n in allnodes if any(out.tetrahedron(n[0]).vertex(k).index() in {owners[parameters[1]],owners[parameters[2]]} for k in range(4))}
print('new+owners',len(newnodes|ownerregions),image_gcd(newnodes|ownerregions),flush=True)
# Integrate the dual cocycle around each vertex of the V link, then transfer it
# to the primal link edges. A link vertex may be used at unit combinatorial cost.
from collections import deque
flags={(t,k,j) for t,k in allnodes for j in range(4) if j!=k}
fp={f:f for f in flags}
def fr(f):
 while fp[f]!=f:f=fp[f]
 return f
for t,k,j in flags:
 tet=out.tetrahedron(t)
 for f in range(4):
  if f in (k,j):continue
  u=tet.adjacentTetrahedron(f);p=tet.adjacentGluing(f)
  x,y=fr((t,k,j)),fr((u.index(),p[k],p[j]));fp[x]=y
classes=defaultdict(set)
for f in flags:classes[fr(f)].add(f)
cp={f:i for i,fs in enumerate(classes.values()) for f in fs}
h={}
for fs in classes.values():
 start=next(iter(fs));h[start]=0;queue=[start]
 while queue:
  t,k,j=queue.pop();tet=out.tetrahedron(t)
  for f in range(4):
   if f in (k,j):continue
   u=tet.adjacentTetrahedron(f);p=tet.adjacentGluing(f);other=(u.index(),p[k],p[j])
   en,sg=facevar[t,f];hw=h[t,k,j]-sg*val.get(en,0)
   if other in h:assert h[other]==hw
   else:h[other]=hw;queue.append(other)
primal=defaultdict(list)
for t,k in allnodes:
 js=[j for j in range(4) if j!=k]
 for j in js:
  for l in js:
   if j==l:continue
   v,w=cp[t,k,j],cp[t,k,l]
   primal[v].append((w,h[t,k,l]-h[t,k,j],(t,k,j,l)))

forbidden={cp[t,k,j] for t,k,j in flags if out.tetrahedron(t).vertex(j).index()==data['b']}

def graph_image(graph, forbidden):
    potential, values = {}, []
    for start in graph:
        if start in forbidden or start in potential:
            continue
        potential[start] = 0
        queue = [start]
        while queue:
            vertex = queue.pop()
            for other, value, tag in graph[vertex]:
                if other in forbidden:
                    continue
                if other in potential:
                    values.append(potential[vertex] + value - potential[other])
                else:
                    potential[other] = potential[vertex] + value
                    queue.append(other)
    return gcd(*values)

new_cells = {t.index() for t in cones}
new_primal = {v: [edge for edge in edges if edge[2][0] in new_cells]
              for v, edges in primal.items()}
assert graph_image(new_primal, set()) == 1
assert graph_image(new_primal, forbidden) == 0
print('Closed new primal region image: Z; avoiding bV: zero.')

def shortest_primitive(forbidden):
    # Search all walks shorter than the best one found. The initial bound contains
    # every simple edge cycle, so a returned simple minimizer is globally shortest.
    best = None
    bound = len(primal)
    for start in primal:
        if start in forbidden:
            continue
        queue = deque([(start, 0)])
        previous = {(start, 0): None}
        depth = {(start, 0): 0}
        while queue:
            v, w = queue.popleft()
            if v == start and abs(w) == 1:
                path, cur = [], (v, w)
                while previous[cur] is not None:
                    parent, tag = previous[cur]
                    path.append(tag)
                    cur = parent
                best, bound = path, len(path) - 1
                break
            if depth[v, w] >= bound:
                continue
            for u, value, tag in primal[v]:
                state = (u, w + value)
                if u in forbidden or state in previous:
                    continue
                previous[state] = ((v, w), tag)
                depth[state] = depth[v, w] + 1
                queue.append(state)
    if best:
        # The projected cyclic path has no repeated vertices other than its start.
        starts = [cp[t,k,j] for t,k,j,l in best]
        assert len(set(starts)) == len(best)
    return best

protected = shortest_primitive(forbidden)
unrestricted = shortest_primitive(set())
print('Parameters:', parameters)
print('Shortest primitive link edge cycle avoiding bV:', len(protected) if protected else None)
print('Shortest primitive link edge cycle allowing bV:', len(unrestricted) if unrestricted else None)
assert protected and unrestricted
for title, cycle in [('protected', protected), ('unrestricted', unrestricted)]:
    print(title, [(t,k,j,l) for t,k,j,l in cycle])
