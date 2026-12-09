"""Exact Regina census, checkpointed by dual pairing; no purge filters.
PYTHONPATH=/tmp/tetra-regina-runtime python3 sphere_census_compute.py 6 --seconds 60
Completed pairing rows are restartable. A killed in-progress pairing is rerun.
"""
import argparse, collections, json, os, time, sys
import regina

p=argparse.ArgumentParser(); p.add_argument('n',type=int); p.add_argument('--seconds',type=float,default=540); a=p.parse_args()
path=f'sphere_census_n{a.n}_checkpoints.jsonl'
done={}
if os.path.exists(path):
    for line in open(path):
        r=json.loads(line); done[r['pairing']]=r
start=time.monotonic(); index=0
class Deadline(Exception): pass

def pairing(faces, autos):
    global index
    k=index; index+=1
    if k in done: return
    if time.monotonic()-start>a.seconds: raise Deadline()
    counts=collections.Counter(); t=time.monotonic()
    def gluing(perms):
        tri=perms.triangulate()
        assert tri.isValid() and tri.isConnected() and tri.isClosed() and tri.isOrientable()
        one=tri.countVertices()==1
        counts['manifold_all']+=1
        counts['manifold_one']+=one
        # Actual recognition, not just homology or spherical vertex links.
        sphere=tri.isSphere()
        if sphere:
            tri.orient(); syms=tri.findAllIsomorphisms(tri)
            plus=sum(s.facetPerm(0).sign()==1 for s in syms)
            oriented=2*plus//len(syms); rooted=24*a.n//len(syms)
            for scope in ['all']+(['one'] if one else []):
                counts['sphere_'+scope]+=1
                counts['oriented_'+scope]+=oriented
                counts['rooted_'+scope]+=rooted
    regina.GluingPermSearcher3.findAllPerms(faces,autos,True,True,regina.Flags_CensusPurge(),gluing)
    row=dict(n=a.n,pairing=k,counts=dict(counts),seconds=time.monotonic()-t)
    with open(path,'a') as f: f.write(json.dumps(row)+'\n'); f.flush(); os.fsync(f.fileno())
    done[k]=row
    print(json.dumps(row),flush=True)
complete=False
try:
    regina.FacetPairing3.findAllPairings(a.n,regina.BoolSet(False),0,pairing)
    complete=True
except Deadline: pass
counts=collections.Counter()
for row in done.values(): counts.update(row['counts'])
result=dict(n=a.n,complete=complete,pairings_completed=len(done),counts=dict(counts),seconds_this_run=time.monotonic()-start,seconds_completed_pairings=sum(r['seconds'] for r in done.values()),regina=regina.versionString(),python=sys.version,recognition_unresolved=0,unprocessed_pairings='none' if complete else 'remaining; not a random sample')
with open(f'sphere_census_n{a.n}_summary.json','w') as f: json.dump(result,f,indent=2)
print(json.dumps(result),flush=True)
sys.exit(0 if complete else 2)
