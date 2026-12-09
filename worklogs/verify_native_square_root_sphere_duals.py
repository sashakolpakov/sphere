#!/usr/bin/env python3
"""Native geometric audit of all successful eight-tetrahedron witnesses.

Construct the actual 1-to-4 stellar table.  Derive its Hamiltonian cycle
and residual squares from physical facet occurrences, independently of
the subgroup census.  Test all 2**8 square orientations and recognize
every resulting (orientation-independent) 32-tetrahedron sphere.

PYTHONPATH=/tmp/tetra-regina-runtime python3 \
  worklogs/verify_native_square_root_sphere_duals.py
"""
import argparse
from collections import Counter, defaultdict
import hashlib
from itertools import combinations
import json
from pathlib import Path
import time

try:
    from regina import engine as regina
except ImportError:
    import regina

HERE = Path(__file__).resolve().parent


def mates(tri):
    return [4*tri.tetrahedron(v).adjacentTetrahedron(f).index()
            + tri.tetrahedron(v).adjacentFacet(f)
            for v in range(tri.size()) for f in range(4)]


def stellar_table(old):
    """T(v,f) uses label f for its private tetrahedron-centre vertex."""
    new = regina.Triangulation3()
    tets = [new.newTetrahedron() for _ in range(4*old.size())]
    for v in range(old.size()):
        for f in range(4):
            for g in range(f+1,4):
                p = list(range(4))
                p[f],p[g] = p[g],p[f]
                tets[4*v+f].join(g,tets[4*v+g],regina.Perm4(*p))
    for v in range(old.size()):
        tet = old.tetrahedron(v)
        for f in range(4):
            w,g = tet.adjacentTetrahedron(f).index(),tet.adjacentFacet(f)
            if (v,f)<(w,g):
                tets[4*v+f].join(f,tets[4*w+g],tet.adjacentGluing(f))
    # Check all 16N face maps, not only their destinations.
    for v in range(old.size()):
        for f in range(4):
            tet = new.tetrahedron(4*v+f)
            for g in range(4):
                p = tet.adjacentGluing(g)
                if g==f:
                    oldtet = old.tetrahedron(v)
                    w,h = oldtet.adjacentTetrahedron(f).index(),oldtet.adjacentFacet(f)
                    assert tet.adjacentTetrahedron(g).index()==4*w+h
                    assert p==oldtet.adjacentGluing(f)
                else:
                    assert tet.adjacentTetrahedron(g).index()==4*v+g
                    assert all(p[i]==(g if i==f else f if i==g else i) for i in range(4))
    return new


def euler_trail(face_mates):
    """Hierholzer on physical old facet pairs, retaining both loop ends."""
    n = len(face_mates)//4
    used = [False]*(4*n)
    vertices, entered, reverse = [0], [], []
    while vertices:
        v = vertices[-1]
        dart = next((4*v+f for f in range(4) if not used[4*v+f]),None)
        if dart is None:
            vertices.pop()
            if entered:
                reverse.append(entered.pop())
        else:
            target = face_mates[dart]
            assert not used[target]
            used[dart] = used[target] = True
            vertices.append(target//4)
            entered.append((dart,target))
    answer = reverse[::-1]
    assert all(used) and len(answer)==2*n
    assert len({min(a,b) for a,b in answer})==2*n
    assert all(answer[i-1][1]//4==a//4 for i,(a,b) in enumerate(answer))
    return answer


def edge_pair(a,b):
    return (a,b) if a<=b else (b,a)


def geometric_actions(old,new):
    oldmates,newmates = mates(old),mates(new)
    trail = euler_trail(oldmates)
    flag_to_tet,visits = [],defaultdict(list)
    for i,(outgoing,target) in enumerate(trail):
        incoming = trail[i-1][1]
        v = outgoing//4
        assert incoming//4==v
        flag_to_tet.extend((incoming,outgoing))
        visits[v].append(i)
    d = new.size()
    assert sorted(flag_to_tet)==list(range(d))
    tet_to_flag = {tet:flag for flag,tet in enumerate(flag_to_tet)}
    tau = [-1]*len(trail)
    for station_pair in visits.values():
        assert len(station_pair)==2
        i,j = station_pair
        tau[i],tau[j] = j,i

    # Identify the exact x-edge facet at each incoming/outgoing flag.
    x_darts = set()
    for flag,source in enumerate(flag_to_tet):
        target = flag_to_tet[(flag+1)%d]
        facet = target%4 if flag%2==0 else source%4
        dart = 4*source+facet
        assert newmates[dart]//4==target
        assert dart not in x_darts and newmates[dart] not in x_darts
        x_darts.update((dart,newmates[dart]))
    assert len(x_darts)==2*d

    residual = {}
    for flag,tet in enumerate(flag_to_tet):
        residual[flag] = [tet_to_flag[newmates[4*tet+f]//4]
                          for f in range(4) if 4*tet+f not in x_darts]
        assert len(residual[flag])==2 and len(set(residual[flag]))==2
        assert all(flag_to_tet[q]//4==tet//4 for q in residual[flag])
    squares = []
    for v in range(old.size()):
        flags = sorted(tet_to_flag[4*v+f] for f in range(4))
        cycle = [flags[0],min(residual[flags[0]])]
        while len(cycle)<4:
            choices = [q for q in residual[cycle[-1]] if q!=cycle[-2]]
            assert len(choices)==1
            cycle.append(choices[0])
        assert sorted(cycle)==flags and cycle[0] in residual[cycle[-1]]
        assert all(cycle[(j+2)%4]==(cycle[j]^1) for j in range(4))
        squares.append(cycle)

    actual_edges = Counter(edge_pair(tet_to_flag[dart//4],tet_to_flag[target//4])
                           for dart,target in enumerate(newmates) if dart<target)
    assert sum(actual_edges.values())==2*d
    x_edges = [edge_pair(i,(i+1)%d) for i in range(d)]
    for mask in range(1<<old.size()):
        y = [-1]*d
        for v,cycle in enumerate(squares):
            step = -1 if (mask>>v)&1 else 1
            for j,flag in enumerate(cycle):
                y[flag] = cycle[(j+step)%4]
        assert sorted(y)==list(range(d))
        assert all(y[y[i]]==(i^1) for i in range(d))
        assert all(y[i]//2==tau[i//2] for i in range(d))
        schreier = Counter(x_edges+[edge_pair(i,y[i]) for i in range(d)])
        assert schreier==actual_edges
    # Recover the original quotient, retaining loops and parallel edges.
    recovered = Counter(edge_pair(flag_to_tet[2*i+1]//4,
                                  flag_to_tet[(2*i+2)%d]//4)
                        for i in range(len(trail)))
    original = Counter(edge_pair(a//4,b//4) for a,b in enumerate(oldmates) if a<b)
    assert recovered==original
    return {'tau':tau,'flag_to_native_tetrahedron':flag_to_tet,'square_cycles':squares,
        'old_self_gluing_edges':sum(a//4==b//4 for a,b in enumerate(oldmates) if a<b),
        'star_parallel_edge_excess':sum(c-1 for c in actual_edges.values()),
        'orientations_checked':1<<old.size()}


def canonical_unstar(star):
    """Use only corner degrees and physical centre-edge directions."""
    centres = {v.index() for v in star.vertices() if v.degree()==4}
    groups,local_centre = defaultdict(list),{}
    for tet in star.tetrahedra():
        positions = [j for j in range(4) if tet.vertex(j).index() in centres]
        assert len(positions)==1
        c = positions[0]
        local_centre[tet.index()] = c
        groups[tet.vertex(c).index()].append(tet.index())
    assert len(groups)*4==star.size() and all(len(ts)==4 for ts in groups.values())
    centre_number = {centre:i for i,centre in enumerate(sorted(groups))}
    old = regina.Triangulation3()
    old_tets = [old.newTetrahedron() for _ in groups]
    frame,owner = {},{}
    for centre,indices in groups.items():
        edge_ids = sorted({star.tetrahedron(t).edge(local_centre[t],j).index()
                           for t in indices for j in range(4) if j!=local_centre[t]})
        assert len(edge_ids)==4
        edge_number = {e:i for i,e in enumerate(edge_ids)}
        for t in indices:
            tet,c = star.tetrahedron(t),local_centre[t]
            chart = [None]*4
            for j in range(4):
                if j!=c:
                    chart[j] = edge_number[tet.edge(c,j).index()]
            chart[c] = next(iter(set(range(4))-set(chart)))
            assert sorted(chart)==list(range(4))
            frame[t],owner[t] = chart,centre_number[centre]
    for tet in star.tetrahedra():
        t = tet.index()
        c = local_centre[t]
        other = tet.adjacentTetrahedron(c).index()
        target_c = local_centre[other]
        assert tet.adjacentFacet(c)==target_c
        i,f = owner[t],frame[t][c]
        j,g = owner[other],frame[other][target_c]
        if (i,f)<(j,g):
            p = tet.adjacentGluing(c)
            inverse = [frame[t].index(k) for k in range(4)]
            old_p = [frame[other][p[inverse[k]]] for k in range(4)]
            assert old_p[f]==g
            old_tets[i].join(f,old_tets[j],regina.Perm4(*old_p))
    return old,groups,owner


def unlabelled_inverse_checks(old,star):
    # Reconstruct from the canonical signature, erasing all construction labels.
    generic = regina.Triangulation3.fromIsoSig(star.isoSig())
    degrees = Counter(v.degree() for v in generic.vertices())
    expected = Counter(3*v.degree() for v in old.vertices())
    expected[4] += old.size()
    assert degrees==expected
    restored,groups,owner = canonical_unstar(generic)
    assert restored.isoSig()==old.isoSig()
    old_aut = len(old.findAllIsomorphisms(old))
    new_aut = len(generic.findAllIsomorphisms(generic))
    assert old_aut==new_aut

    face_mates = mates(generic)
    physical = Counter(edge_pair(a//4,b//4)
                       for a,b in enumerate(face_mates) if a<b)
    adjacency = [set() for _ in range(generic.size())]
    for a,b in physical:
        assert a!=b
        adjacency[a].add(b)
        adjacency[b].add(a)
    cliques = []
    for a in range(generic.size()):
        for rest in combinations(sorted(b for b in adjacency[a] if b>a),3):
            if all(c in adjacency[b] for b,c in combinations(rest,2)):
                cliques.append(frozenset((a,*rest)))
    assert set(cliques)=={frozenset(ts) for ts in groups.values()}
    assert len(cliques)==old.size()
    clique_number = {tet:i for i,block in enumerate(cliques) for tet in block}
    remainder = physical.copy()
    for block in cliques:
        for a,b in combinations(sorted(block),2):
            assert remainder[a,b]>=1
            remainder[a,b]-=1
    quotient = Counter()
    for (a,b),count in remainder.items():
        quotient[edge_pair(clique_number[a],clique_number[b])] += count
    quotient = +quotient
    # Relabel the independently recovered clique quotient by centre ownership.
    to_owner = {i:owner[next(iter(block))] for i,block in enumerate(cliques)}
    relabelled = Counter()
    for (a,b),count in quotient.items():
        relabelled[edge_pair(to_owner[a],to_owner[b])] += count
    restored_mates = mates(restored)
    expected_quotient = Counter(edge_pair(a//4,b//4)
                               for a,b in enumerate(restored_mates) if a<b)
    assert relabelled==expected_quotient
    canonical_graph,_ = regina.FacetPairing3(generic).canonical()
    return {'canonical_unstar_recovers_input':True,'old_automorphisms':old_aut,
        'starred_automorphisms':new_aut,'four_cliques':len(cliques),
        'clique_quotient_recovers_old_dual':True},canonical_graph.textRep()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-witnesses',type=int)
    parser.add_argument('--output',type=Path,default=HERE/'native-square-root-sphere-duals-n8.json')
    args = parser.parse_args()
    path = HERE/'euler-matching-support-n8-checkpoints.jsonl'
    meta_path = HERE/'euler-matching-support-n8-pairings.json'
    data,metadata_bytes = path.read_bytes(),meta_path.read_bytes()
    rows = [json.loads(line) for line in data.splitlines()]
    metadata = json.loads(metadata_bytes)
    assert len(rows)==len({r['pairing'] for r in rows})==metadata['canonical_pairings']==1635
    assert sorted(r['pairing'] for r in rows)==list(range(1635))
    assert metadata['regina']==regina.versionString()
    supported = sorted((r for r in rows if r['status']=='supported'),key=lambda r:r['pairing'])
    assert len(supported)==1616
    if args.max_witnesses is not None:
        supported = supported[:args.max_witnesses]
    started = last = time.monotonic()
    results,sphere_seconds = [],0.0
    distinct_graphs = set()
    for row in supported:
        old = regina.Triangulation3.fromIsoSig(row['witness_isosig'])
        assert old.size()==8 and old.isValid() and old.isConnected()
        assert old.isClosed() and old.isOrientable() and not old.isIdeal()
        canonical,_ = regina.FacetPairing3(old).canonical()
        assert canonical.textRep()==metadata['pairings'][row['pairing']]['text_rep']
        assert old.isSphere()
        new = stellar_table(old)
        assert new.size()==32 and new.isValid() and new.isConnected()
        assert new.isClosed() and new.isOrientable() and not new.isIdeal()
        assert new.countVertices()==old.countVertices()+8
        assert new.countEdges()==old.countEdges()+32
        assert new.countTriangles()==old.countTriangles()+48
        h = new.homology()
        assert h.rank()==0 and h.countInvariantFactors()==0
        actions = geometric_actions(old,new)
        tick = time.monotonic()
        recognized = new.isSphere()
        sphere_seconds += time.monotonic()-tick
        assert recognized
        inverse,graph_key = unlabelled_inverse_checks(old,new)
        assert graph_key not in distinct_graphs
        distinct_graphs.add(graph_key)
        results.append({'pairing':row['pairing'],'old_isosig':row['witness_isosig'],
            'starred_isosig':new.isoSig(),'tetrahedra':new.size(),
            'old_vertices':old.countVertices(),'starred_vertices':new.countVertices(),
            'valid_closed_orientable_finite_connected':True,'integral_H1_zero':True,
            'isSphere':recognized,**actions,**inverse})
        now = time.monotonic()
        if now-last>=20:
            print(json.dumps({'completed':len(results),'seconds':now-started}),flush=True)
            last = now
    result = {'regina':regina.versionString(),'N':8,'starred_tetrahedra':32,
        'complete_successful_witness_set':len(results)==1616,
        'witnesses_checked':len(results),'stellar_face_maps_checked':128*len(results),
        'signed_actions_edge_multisets_checked':sum(r['orientations_checked'] for r in results),
        'input_isSphere_calls':len(results),'starred_isSphere_calls':len(results),
        'starred_isSphere_seconds':sphere_seconds,
        'canonical_unstar_checks':len(results),'automorphism_equalities_checked':len(results),
        'four_cliques_checked':sum(r['four_cliques'] for r in results),
        'distinct_unlabelled_starred_dual_graphs':len(distinct_graphs),
        'witnesses_with_old_self_gluings':sum(bool(r['old_self_gluing_edges']) for r in results),
        'witnesses_with_star_parallel_edges':sum(bool(r['star_parallel_edge_excess']) for r in results),
        'checkpoint_sha256':hashlib.sha256(data).hexdigest(),
        'metadata_sha256':hashlib.sha256(metadata_bytes).hexdigest(),
        'seconds':time.monotonic()-started,
        'scope':'Actual stellar face tables, canonical unstar, automorphism equality, unlabelled clique inverse, and all square orientations for one Euler tour of every supported N8 witness; no subgroup-order computation and no new gluing search.',
        'records':results}
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='records'},indent=2),flush=True)


if __name__=='__main__':
    main()
