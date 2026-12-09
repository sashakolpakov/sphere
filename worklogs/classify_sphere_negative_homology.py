#!/usr/bin/env python3
"""Exhaustively replay only sphere-negative pairings at N=6,7,8.

PYTHONPATH=/tmp/tetra-regina-runtime python3 \
  worklogs/classify_sphere_negative_homology.py --shards 2 --shard 0
Run the other shard independently, then use --summarize-only.  No purge,
no early exits, and sphere recognition only for integral-H1-zero gluings.
"""
import argparse
from collections import Counter
import csv
import fcntl
from fractions import Fraction
import hashlib
import json
from math import prod
import os
from pathlib import Path
import time

from euler_sphere_probabilities_from_checkpoints import regina, read_completed
from audit_euler_matching_support import union_find_euler_count

ROOT = Path(__file__).resolve().parents[1]
PREFIX = ROOT / 'worklogs' / 'sphere-negative-homology-n6-8'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_inputs():
    old = json.loads((ROOT/'worklogs/exact-euler-sphere-probabilities-n1-7.json').read_text())
    assert old['regina'] == regina.versionString()
    sources, summaries, tasks = {}, {}, []
    for n in (6, 7):
        rows, sha = read_completed(n)
        prior = {r['pairing']: r for r in old['pairings'] if r['N'] == n}
        assert sorted(prior) == sorted(rows)
        summaries[n] = {'total_pairings': len(rows),
            'sphere_pairings': sum(r['counts'].get('sphere_all', 0)>0 for r in rows.values()),
            'sphere_matching_mass': sum(prior[i]['matching_mass'] for i,r in rows.items()
                                        if r['counts'].get('sphere_all', 0)>0)}
        sources[n] = {'checkpoint_sha256': sha}
        def pairing(faces, autos):
            i = pairing.index
            pairing.index += 1
            p, r = prior[i], rows[i]
            mates = [4*faces.dest(v,f).simp+faces.dest(v,f).facet
                     for v in range(n) for f in range(4)]
            assert mates == p['face_mates'] and len(autos) == p['pairing_automorphisms']
            assert r['counts'].get('sphere_all',0) == p['sphere_all']
            if not p['sphere_all']:
                tasks.append({'N':n, 'pairing':i, 'text_rep':faces.textRep(),
                    'face_mates':mates, 'automorphisms':len(autos),
                    'matching_mass':p['matching_mass'],
                    'expected_callbacks':r['counts'].get('manifold_all',0)})
        pairing.index = 0
        regina.FacetPairing3.findAllPairings(n, regina.BoolSet(False), 0, pairing)
        assert pairing.index == len(rows)
        assert sum(r['matching_mass'] for r in prior.values()) == prod(range(1,2*n,2))

    prefix = ROOT/'worklogs/euler-matching-support-n8'
    meta_path = prefix.with_name(prefix.name+'-pairings.json')
    rows_path = prefix.with_name(prefix.name+'-checkpoints.jsonl')
    summary_path = prefix.with_name(prefix.name+'-summary.json')
    meta = json.loads(meta_path.read_text())
    summary = json.loads(summary_path.read_text())
    assert summary['complete'] and meta['regina'] == regina.versionString()
    assert summary['N'] == meta['N'] == 8
    rows = {}
    for line in rows_path.read_text().splitlines():
        row = json.loads(line)
        i = row['pairing']
        assert i not in rows
        p = meta['pairings'][i]
        assert row['N'] == 8 and row['regina'] == regina.versionString()
        assert row['graph_sha256'] == p['sha256']
        assert row['matching_mass'] == p['matching_mass']
        assert row['flags'] == {'orientable_only':True,'finite_only':True,'purge':'none'}
        assert row['status'] in ('supported','exhausted')
        assert row['search_returned_normally'] == (row['status']=='exhausted')
        assert (row['witness_isosig'] is None) == (row['status']=='exhausted')
        rows[i] = row
    assert sorted(rows) == list(range(meta['canonical_pairings']))
    assert len(rows) == summary['completed'] == summary['canonical_pairings']
    assert sum(r['callbacks'] for r in rows.values()) == summary['callbacks']
    assert sum(r['recognition_calls'] for r in rows.values()) == summary['recognition_calls']
    assert sum(r['status']=='exhausted' for r in rows.values()) == summary['exhausted_pairings']
    def pairing8(faces, autos):
        i = pairing8.index
        pairing8.index += 1
        p, r = meta['pairings'][i], rows[i]
        mates = [4*faces.dest(v,f).simp+faces.dest(v,f).facet
                 for v in range(8) for f in range(4)]
        assert p['pairing'] == i and faces.textRep() == p['text_rep']
        assert mates == p['face_mates'] and len(autos) == p['automorphisms']
        if r['status'] == 'exhausted':
            assert r['recognition_calls'] == r['callbacks']
            tasks.append({'N':8, 'pairing':i, 'text_rep':faces.textRep(),
                'face_mates':mates, 'automorphisms':len(autos),
                'matching_mass':p['matching_mass'],
                'expected_callbacks':r['callbacks']})
    pairing8.index = 0
    regina.FacetPairing3.findAllPairings(8, regina.BoolSet(False), 0, pairing8)
    assert pairing8.index == len(rows)
    assert sum(p['matching_mass'] for p in meta['pairings']) == prod(range(1,16,2))
    summaries[8] = {'total_pairings':len(rows),
        'sphere_pairings':sum(r['status']=='supported' for r in rows.values()),
        'sphere_matching_mass':sum(r['matching_mass'] for r in rows.values()
                                   if r['status']=='supported')}
    assert summaries[8]['sphere_matching_mass'] == summary['supported_matching_mass']
    sources[8] = {'checkpoint_sha256':digest(rows_path),'metadata_sha256':digest(meta_path)}
    tasks.sort(key=lambda r:(r['N'],r['pairing']))
    for task in tasks:
        e = union_find_euler_count(task['face_mates'])
        assert Fraction(4*task['N']*e, task['automorphisms']) == task['matching_mass']
        task['graph_sha256'] = hashlib.sha256(task['text_rep'].encode()).hexdigest()
    assert Counter(t['N'] for t in tasks) == Counter({6:2,7:2,8:19})
    return tasks, summaries, sources


def replay(task):
    faces = regina.FacetPairing3.fromTextRep(task['text_rep'])
    autos = faces.findAutomorphisms()
    assert faces.isCanonical() and len(autos) == task['automorphisms']
    counts, groups, witnesses = Counter(), Counter(), {}
    started = last = time.monotonic()
    def visit(perms):
        nonlocal last
        tri = perms.triangulate()
        counts['callbacks'] += 1
        assert tri.isValid() and tri.isConnected() and tri.isClosed()
        assert tri.isOrientable() and not tri.isIdeal()
        h = tri.homology()
        factors = tuple(int(str(h.invariantFactor(i))) for i in range(h.countInvariantFactors()))
        rank = h.rank()
        groups[(rank,factors)] += 1
        integral = rank == 0 and not factors
        mod2 = rank == 0 and all(x % 2 for x in factors)
        assert mod2 == (rank == 0 and h.torsionRank(2) == 0)
        if mod2:
            counts['mod2_homology_sphere'] += 1
            if 'mod2' not in witnesses:
                witnesses['mod2'] = {'isosig':tri.isoSig(),'H1':str(h)}
        if integral:
            counts['integral_homology_sphere'] += 1
            sphere = tri.isSphere()
            counts['sphere_recognition_calls'] += 1
            counts['sphere'] += sphere
            if 'integral' not in witnesses:
                witnesses['integral'] = {'isosig':tri.isoSig(),'isSphere':sphere}
        now = time.monotonic()
        if now-last >= 25:
            print(json.dumps({'in_progress':[task['N'],task['pairing']],
                              'callbacks':counts['callbacks'],'seconds':now-started}),flush=True)
            last = now
    regina.GluingPermSearcher3.findAllPerms(
        faces, autos, True, True, regina.Flags_CensusPurge(), visit)
    assert counts['callbacks'] == task['expected_callbacks'], (task,dict(counts))
    assert counts['sphere'] == 0, 'Sphere-negative checkpoint contradicted'
    return {**task, 'regina':regina.versionString(), 'search_returned_normally':True,
        'flags':{'orientable_only':True,'finite_only':True,'purge':'none'},
        'counts':{k:counts[k] for k in ('callbacks','integral_homology_sphere',
            'mod2_homology_sphere','sphere_recognition_calls','sphere')},
        'homology_histogram':[{'free_rank':rank,'invariant_factors':list(factors),'count':count}
                              for (rank,factors),count in sorted(groups.items())],
        'witnesses':witnesses,'seconds':time.monotonic()-started}


def read_results(path):
    rows = {}
    if path.exists():
        for line in path.read_text().splitlines():
            row = json.loads(line)
            key = (row['N'],row['pairing'])
            assert key not in rows
            rows[key] = row
    return rows


def append_result(path, row):
    with path.with_name(path.name+'.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        done = read_results(path)
        assert (row['N'],row['pairing']) not in done
        with path.open('a') as out:
            out.write(json.dumps(row)+'\n')
            out.flush()
            os.fsync(out.fileno())


def summarize(tasks, base, sources, rows):
    required = {(t['N'],t['pairing']):t for t in tasks}
    assert not (rows.keys()-required.keys())
    for key,row in rows.items():
        task = required[key]
        assert row['graph_sha256'] == task['graph_sha256']
        assert row['counts']['callbacks'] == task['expected_callbacks']
        assert row['search_returned_normally'] and row['counts']['sphere'] == 0
        assert row['regina'] == regina.versionString()
        assert sum(h['count'] for h in row['homology_histogram']) == row['counts']['callbacks']
        assert sum(h['count'] for h in row['homology_histogram']
                   if h['free_rank']==0 and not h['invariant_factors']) == row['counts']['integral_homology_sphere']
        assert sum(h['count'] for h in row['homology_histogram']
                   if h['free_rank']==0 and all(f%2 for f in h['invariant_factors'])) == row['counts']['mod2_homology_sphere']
        for kind,witness in row['witnesses'].items():
            tri = regina.Triangulation3.fromIsoSig(witness['isosig'])
            assert tri.size()==row['N'] and tri.isValid() and tri.isConnected()
            assert tri.isClosed() and tri.isOrientable() and not tri.isIdeal()
            canonical,_ = regina.FacetPairing3(tri).canonical()
            assert canonical.textRep()==task['text_rep']
            h = tri.homology()
            if kind=='mod2':
                assert h.rank()==0 and h.torsionRank(2)==0 and str(h)==witness['H1']
            else:
                assert kind=='integral' and h.rank()==0 and h.countInvariantFactors()==0
                assert tri.isSphere()==witness['isSphere']
    result = {'regina':regina.versionString(),'complete':rows.keys()==required.keys(),
        'negative_pairings_required':len(tasks),'negative_pairings_replayed':len(rows),
        'source_checksums':sources,'summaries':[]}
    for n in (6,7,8):
        mine = [r for (nn,_),r in sorted(rows.items()) if nn==n]
        if len(mine) != sum(t['N']==n for t in tasks):
            continue
        total = prod(range(1,2*n,2))
        sphere = base[n]['sphere_matching_mass']
        ih = sphere+sum(r['matching_mass'] for r in mine if r['counts']['integral_homology_sphere'])
        mh = sphere+sum(r['matching_mass'] for r in mine if r['counts']['mod2_homology_sphere'])
        result['summaries'].append({'N':n,**base[n],'matching_mass':total,
            'negative_callbacks_replayed':sum(r['counts']['callbacks'] for r in mine),
            'integral_homology_supported_mass':ih,'mod2_homology_supported_mass':mh,
            'integral_homology_supported_pairings':base[n]['sphere_pairings']+sum(bool(r['counts']['integral_homology_sphere']) for r in mine),
            'mod2_homology_supported_pairings':base[n]['sphere_pairings']+sum(bool(r['counts']['mod2_homology_sphere']) for r in mine),
            'q_sphere':str(Fraction(sphere,total)),
            'q_integral_homology_sphere':str(Fraction(ih,total)),
            'q_mod2_homology_sphere':str(Fraction(mh,total)),
            'sphere_given_integral_support':str(Fraction(sphere,ih)),
            'sphere_given_mod2_support':str(Fraction(sphere,mh)),
            'negative_with_integral_support':[r['pairing'] for r in mine if r['counts']['integral_homology_sphere']],
            'negative_with_mod2_support':[r['pairing'] for r in mine if r['counts']['mod2_homology_sphere']]})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--shards',type=int,default=1)
    parser.add_argument('--shard',type=int,default=0)
    parser.add_argument('--summarize-only',action='store_true')
    args = parser.parse_args()
    assert 0 <= args.shard < args.shards
    tasks, base, sources = load_inputs()
    path = PREFIX.with_name(PREFIX.name+'-checkpoints.jsonl')
    done = read_results(path)
    print(json.dumps({'required_negatives':[(t['N'],t['pairing'],t['expected_callbacks']) for t in tasks]}),flush=True)
    if not args.summarize_only:
        for i,task in enumerate(tasks):
            if i % args.shards != args.shard or (task['N'],task['pairing']) in done:
                continue
            row = replay(task)
            append_result(path,row)
            print(json.dumps({'N':row['N'],'pairing':row['pairing'],'counts':row['counts'],
                              'witnesses':row['witnesses'],'seconds':row['seconds']}),flush=True)
    rows = read_results(path)
    result = summarize(tasks,base,sources,rows)
    if result['complete']:
        PREFIX.with_name(PREFIX.name+'-summary.json').write_text(json.dumps(result,indent=2)+'\n')
        with PREFIX.with_name(PREFIX.name+'-pairings.csv').open('w',newline='') as handle:
            writer = csv.DictWriter(handle,fieldnames=('N','pairing','matching_mass',
                'callbacks','integral_homology_sphere','mod2_homology_sphere','sphere_recognition_calls','sphere'))
            writer.writeheader()
            for _,row in sorted(rows.items()):
                writer.writerow({**{k:row[k] for k in ('N','pairing','matching_mass')},**row['counts']})
    print(json.dumps(result,indent=2),flush=True)


if __name__ == '__main__':
    main()
