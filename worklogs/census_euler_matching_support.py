#!/usr/bin/env python3
"""Restartable SUPPORT-only census. Stop at the first sphere per graph.

PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python \
    worklogs/census_euler_matching_support.py --n 8
"""
import argparse
import fcntl
from fractions import Fraction
from math import prod
from pathlib import Path
import hashlib
import json
import os
import time
from euler_sphere_probabilities_from_checkpoints import regina, transition_tables, euler_count

ROOT = Path(__file__).resolve().parents[1]


class SphereFound(Exception):
    pass


def atomic_json(path, value):
    temp = path.with_name(path.name + '.tmp')
    with temp.open('w') as out:
        json.dump(value, out, indent=2)
        out.write('\n')
        out.flush()
        os.fsync(out.fileno())
    temp.replace(path)


def check_sentinel():
    saved = []
    regina.FacetPairing3.findAllPairings(1, regina.BoolSet(False), 0,
        lambda f, a: saved.append((regina.FacetPairing3(f), list(a))))
    faces, autos = saved[0]
    calls = [0]
    def stop(perms):
        calls[0] += 1
        raise SphereFound('sentinel self-test')
    try:
        regina.GluingPermSearcher3.findAllPerms(
            faces, autos, True, True, regina.Flags_CensusPurge(), stop)
    except SphereFound as error:
        assert str(error) == 'sentinel self-test' and calls[0] == 1
    else:
        raise AssertionError('Sentinel was swallowed')
    calls[0] = 0
    def exhaust(perms):
        calls[0] += 1
    regina.GluingPermSearcher3.findAllPerms(
        faces, autos, True, True, regina.Flags_CensusPurge(), exhaust)
    assert calls[0] == 4


def metadata(n, path):
    if path.exists():
        result = json.loads(path.read_text())
        assert result['N'] == n and result['regina'] == regina.versionString()
    else:
        turns, records = transition_tables(n), []
        started = time.monotonic()
        def pairing(faces, autos):
            mate = [4*faces.dest(v,f).simp + faces.dest(v,f).facet
                    for v in range(n) for f in range(4)]
            e = euler_count(mate, turns)
            assert 2**n <= e <= 3**n
            mass = Fraction(4*n*e, len(autos))
            assert mass.denominator == 1
            text = faces.textRep()
            records.append({'pairing': len(records), 'text_rep': text,
                'face_mates': mate, 'automorphisms': len(autos),
                'euler_transitions': e, 'matching_mass': int(mass),
                'sha256': hashlib.sha256(text.encode()).hexdigest()})
        regina.FacetPairing3.findAllPairings(n, regina.BoolSet(False), 0, pairing)
        result = {'N': n, 'regina': regina.versionString(),
            'canonical_pairings': len(records), 'pairings': records,
            'build_seconds': time.monotonic()-started,
            'matching_mass': sum(r['matching_mass'] for r in records)}
        atomic_json(path, result)
    assert result['matching_mass'] == prod(range(1,2*n,2))
    assert sum(r['matching_mass'] for r in result['pairings']) == result['matching_mass']
    return result


def search_one(n, record):
    faces = regina.FacetPairing3.fromTextRep(record['text_rep'])
    assert faces.isCanonical()
    autos = faces.findAutomorphisms()
    assert len(autos) == record['automorphisms']
    visited, recognized, witness = 0, 0, None
    started = last_progress = time.monotonic()
    def gluing(perms):
        nonlocal visited, recognized, witness, last_progress
        tri = perms.triangulate()
        visited += 1
        if tri.isValid() and tri.isClosed() and not tri.isIdeal() and tri.isOrientable():
            recognized += 1
            if tri.isSphere():
                witness = tri.isoSig()
                raise SphereFound()
        now = time.monotonic()
        if now-last_progress >= 30:
            print(json.dumps({'in_progress':record['pairing'],
                'tested':visited, 'seconds':now-started}), flush=True)
            last_progress = now
    exhausted = False
    try:
        regina.GluingPermSearcher3.findAllPerms(
            faces, autos, True, True, regina.Flags_CensusPurge(), gluing)
        exhausted = True
    except SphereFound:
        assert witness is not None
    assert exhausted == (witness is None)
    return {'N':n, 'pairing':record['pairing'], 'regina':regina.versionString(),
        'graph_sha256':record['sha256'], 'matching_mass':record['matching_mass'],
        'status':'exhausted' if exhausted else 'supported',
        'search_returned_normally':exhausted, 'witness_isosig':witness,
        'callbacks':visited, 'recognition_calls':recognized,
        'seconds':time.monotonic()-started,
        'flags':{'orientable_only':True,'finite_only':True,'purge':'none'}}


def read_done(path, meta):
    done = {}
    if not path.exists():
        return done
    data, offset = path.read_bytes(), 0
    for line in data.splitlines(keepends=True):
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            if offset+len(line) == len(data) and not line.endswith(b'\n'):
                with path.open('r+b') as out:
                    out.truncate(offset)
                print('Truncated interrupted final checkpoint line.', flush=True)
                break
            raise
        index = row['pairing']
        expected = meta['pairings'][index]
        assert row['N'] == meta['N'] and row['regina'] == meta['regina']
        assert row['graph_sha256'] == expected['sha256']
        assert row['matching_mass'] == expected['matching_mass']
        assert row['status'] in ('supported','exhausted')
        assert (row['witness_isosig'] is not None) == (row['status']=='supported')
        assert row['search_returned_normally'] == (row['status']=='exhausted')
        assert index not in done
        done[index] = row
        if offset+len(line)==len(data) and not line.endswith(b'\n'):
            # A kill can leave a complete JSON object without its newline.
            # Keep that completed result, but delimit the next append.
            with path.open('ab') as out:
                out.write(b'\n')
                out.flush()
                os.fsync(out.fileno())
        offset += len(line)
    return done


def summarize(meta, done):
    total = meta['matching_mass']
    completed = sum(r['matching_mass'] for r in done.values())
    supported = sum(r['matching_mass'] for r in done.values() if r['status']=='supported')
    complete = len(done) == len(meta['pairings'])
    if complete:
        assert completed == total == prod(range(1,2*meta['N'],2))
    return {'N':meta['N'], 'regina':meta['regina'], 'complete':complete,
        'canonical_pairings':len(meta['pairings']), 'completed':len(done),
        'supported_pairings':sum(r['status']=='supported' for r in done.values()),
        'exhausted_pairings':sum(r['status']=='exhausted' for r in done.values()),
        'matching_mass':total, 'completed_matching_mass':completed,
        'supported_matching_mass':supported,
        'q_lower':str(Fraction(supported,total)),
        'q_upper':str(Fraction(supported+total-completed,total)),
        'q_exact':str(Fraction(supported,total)) if complete else None,
        'q_decimal':supported/total if complete else None,
        'callbacks':sum(r['callbacks'] for r in done.values()),
        'recognition_calls':sum(r['recognition_calls'] for r in done.values()),
        'completed_search_seconds':sum(r['seconds'] for r in done.values()),
        'scope':'Support only: stop at first sphere; exhaust each negative.'}


def validate(meta, done):
    for index,row in done.items():
        if row['status']=='supported':
            tri = regina.Triangulation3.fromIsoSig(row['witness_isosig'])
            assert tri.size()==meta['N'] and tri.isValid() and tri.isClosed()
            assert not tri.isIdeal() and tri.isOrientable() and tri.isSphere()
            canonical,_ = regina.FacetPairing3(tri).canonical()
            assert canonical.textRep()==meta['pairings'][index]['text_rep']


def checkpoint_state(path, summary_path, meta, row=None):
    """Atomic shared checkpoint for disjoint worker shards."""
    with path.with_name(path.name+'.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        done=read_done(path,meta)
        if row is not None:
            index=row['pairing']
            if index in done:
                assert done[index]['status']==row['status']
            else:
                with path.open('a') as out:
                    out.write(json.dumps(row)+'\n')
                    out.flush()
                    os.fsync(out.fileno())
                done[index]=row
        atomic_json(summary_path,summarize(meta,done))
        return done


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--n',type=int,default=8)
    p.add_argument('--prefix',type=Path)
    p.add_argument('--metadata-only',action='store_true')
    p.add_argument('--max-graphs',type=int)
    p.add_argument('--indices')
    p.add_argument('--shards',type=int,default=1)
    p.add_argument('--shard',type=int,default=0)
    p.add_argument('--validate',action='store_true')
    a=p.parse_args()
    prefix=a.prefix or ROOT/'worklogs'/f'euler-matching-support-n{a.n}'
    meta=metadata(a.n,prefix.with_name(prefix.name+'-pairings.json'))
    path=prefix.with_name(prefix.name+'-checkpoints.jsonl')
    summary_path=prefix.with_name(prefix.name+'-summary.json')
    check_sentinel()
    print(json.dumps({k:v for k,v in meta.items() if k!='pairings'}),flush=True)
    assert a.shards>=1 and 0<=a.shard<a.shards
    done=checkpoint_state(path,summary_path,meta)
    indices=([int(x) for x in a.indices.split(',')] if a.indices
             else range(a.shard,len(meta['pairings']),a.shards))
    now=0
    if not a.metadata_only:
        for index in indices:
            if index in done:
                continue
            if a.max_graphs is not None and now>=a.max_graphs:
                break
            row=search_one(a.n,meta['pairings'][index])
            done=checkpoint_state(path,summary_path,meta,row)
            now+=1
            print(json.dumps(row),flush=True)
    done=checkpoint_state(path,summary_path,meta)
    if a.validate or len(done)==len(meta['pairings']):
        validate(meta,done)
    result=summarize(meta,done)
    print(json.dumps(result),flush=True)


if __name__=='__main__':
    main()
