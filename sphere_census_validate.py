"""Cross-check local census aggregates and re-recognize saved sample certificates."""
import json,pathlib,collections
import regina
from sphere_fibres import VERIFIED_CENSUS
P=pathlib.Path(__file__).resolve().parent
checks=[]
for path in sorted(P.glob('sphere_census_n*_summary.json')):
 r=json.load(path.open()); n=r['n']; totals=collections.Counter(); seen=set()
 for l in (P/f'sphere_census_n{n}_checkpoints.jsonl').read_text().splitlines():
  batch=json.loads(l); assert batch['pairing'] not in seen; seen.add(batch['pairing']); totals.update(batch['counts'])
 assert dict(totals)==r['counts']
 if r['complete'] and n in VERIFIED_CENSUS:
  assert tuple(totals[k+'_one'] for k in ('sphere','oriented','rooted'))==VERIFIED_CENSUS[n][:3]
 checks.append(dict(n=n,complete=r['complete'],aggregate_check=True,old_sphere_triple_check=r['complete'] and n in VERIFIED_CENSUS))
certs={}
for n in (8,10):
 batches=[json.loads(l) for l in (P/f'sphere_census_sample_n{n}.jsonl').read_text().splitlines()]
 totals=collections.Counter()
 for b in batches: totals.update(b['counts'])
 assert dict(totals)==json.load(open(P/f'sphere_census_sample_n{n}_summary.json'))['counts']
 signatures=[s for b in batches for s in b['sphere_signatures']]
 for s in signatures:
  t=regina.Triangulation3.fromIsoSig(s)
  assert t.size()==n and t.isValid() and t.isClosed() and t.isConnected() and t.isSphere()
 assert len(signatures)==totals['spheres']
 certs[n]=dict(sphere_observations=len(signatures),distinct_sphere_signatures=len(set(signatures)),signatures=sorted(set(signatures)),recheck='Regina isSphere from saved isoSig; all passed')
json.dump(certs,open(P/'sphere_census_sample_certificates.json','w'),indent=2)
json.dump(dict(exact_checks=checks,sample_signature_checks=True,status='passed'),open(P/'sphere_census_validation.json','w'),indent=2)
print('All aggregate, prior sphere triple, and sampled signature checks passed.')
