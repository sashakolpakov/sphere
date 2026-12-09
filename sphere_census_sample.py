"""IID uniform coherent-orientation labelled face tables, independent seeded batches.
Conditional on connectedness this is inverse-Aut+ (equivalently rooted) measure,
NOT uniform isomorphism classes. Each pairing gets one of 3 odd face maps.
"""
import argparse, itertools, random, json, time, pathlib, collections, math
from fractions import Fraction
import regina
p=argparse.ArgumentParser(); p.add_argument('n',type=int); p.add_argument('--batches',type=int,default=100); p.add_argument('--batch-size',type=int,default=1000); p.add_argument('--seconds',type=float,default=60); a=p.parse_args()
odd=[p for p in itertools.permutations(range(4)) if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2]
options={(i,j):[regina.Perm4(*p) for p in odd if p[i]==j] for i in range(4) for j in range(4)}
path=pathlib.Path(f'sphere_census_sample_n{a.n}.jsonl'); done={}
if path.exists():
 for l in path.read_text().splitlines():
  r=json.loads(l); done[r['batch']]=r
start=time.monotonic()
for batch in range(a.batches):
 if batch in done: continue
 if time.monotonic()-start>a.seconds: break
 seed=202612070000+a.n*10000+batch; rng=random.Random(seed); c=collections.Counter(); t=time.monotonic(); spheres=[]
 for trial in range(a.batch_size):
  tri=regina.Triangulation3(); tets=[tri.newTetrahedron() for _ in range(a.n)]
  slots=list(range(4*a.n)); rng.shuffle(slots)
  for i in range(0,len(slots),2):
   u,f=divmod(slots[i],4); v,g=divmod(slots[i+1],4)
   tets[u].join(f,tets[v],rng.choice(options[f,g]))
  c['trials']+=1
  if not tri.isConnected(): continue
  c['connected']+=1
  if not tri.isValid() or tri.isIdeal() or not tri.isClosed(): continue
  assert tri.isOrientable()
  c['manifolds']+=1
  if tri.isSphere():
   c['spheres']+=1; c['one_vertex_spheres']+=tri.countVertices()==1; spheres.append(tri.isoSig())
 r=dict(n=a.n,batch=batch,batch_size=a.batch_size,seed=seed,counts=dict(c),sphere_signatures=spheres,seconds=time.monotonic()-t)
 with path.open('a') as f: f.write(json.dumps(r)+'\n'); f.flush()
 done[batch]=r
c=collections.Counter()
for r in done.values(): c.update(r['counts'])
def wilson(k,n):
 if not n: return None
 z=1.959963984540054; p=k/n; den=1+z*z/n
 m=(p+z*z/(2*n))/den; d=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
 return [max(0,m-d),min(1,m+d)]
def clopper_pearson(k,n):
 if not n: return None
 def cdf(p,j):
  if p<=0: return 1.0
  if p>=1: return float(j>=n)
  return sum(math.exp(math.log(math.comb(n,i))+i*math.log(p)+(n-i)*math.log1p(-p)) for i in range(j+1))
 def solve(j,target):
  lo,hi=0.,1.
  for _ in range(80):
   m=(lo+hi)/2
   if cdf(m,j)>target: lo=m
   else: hi=m
  return (lo+hi)/2
 return [solve(k-1,.975) if k else 0., solve(k,.025) if k<n else 1.]
r=dict(n=a.n,batches=len(done),counts=dict(c),seconds=sum(r['seconds'] for r in done.values()),recognition_unresolved=0,sphere_fraction_connected=c['spheres']/c['connected'],sphere_fraction_connected_wilson95=wilson(c['spheres'],c['connected']),sphere_fraction_manifolds_wilson95=wilson(c['spheres'],c['manifolds']),measure='IID labelled coherent-orientation tables; conditional connected inverse Aut+ / rooted measure',regina=regina.versionString())
r['sphere_fraction_connected_exact95']=clopper_pearson(c['spheres'],c['connected'])
r['sphere_fraction_manifolds_exact95']=clopper_pearson(c['spheres'],c['manifolds'])
mass=[Fraction(1)]; cm=[Fraction(0)]
for k in range(1,a.n+1):
 mass.append(Fraction(math.prod(range(1,4*k,2))*3**(2*k),12**k*math.factorial(k)))
 cm.append(mass[k]-sum(Fraction(j,k)*cm[j]*mass[k-j] for j in range(1,k)))
den=12*a.n*cm[-1]; assert den.denominator==1
r['ambient_connected_rooted_classes']=int(den)
r['estimated_rooted_sphere_classes']=r['sphere_fraction_connected']*int(den)
r['estimated_rooted_sphere_classes_wilson95']=[x*int(den) for x in r['sphere_fraction_connected_wilson95']]
r['estimated_rooted_sphere_classes_exact95']=[x*int(den) for x in r['sphere_fraction_connected_exact95']]
json.dump(r,open(f'sphere_census_sample_n{a.n}_summary.json','w'),indent=2); print(json.dumps(r))
