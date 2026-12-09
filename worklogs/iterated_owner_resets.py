"""Carry the actual material charts through a sequence of ideal owner resets."""
from collections import Counter, defaultdict, deque
from dataclasses import dataclass
import regina as R
from edge_cycle_filling import fill_edge_cycle
from verify_closed_seed_pair_cleanup import build_bank, named_edge, write_seed_pair
from verify_owner_merger_reset import reset_existing
from verify_owner_pair_compression import compress_owner_path


def vertex(corner):
    tet, pos = corner
    return tet.vertex(pos).index()


@dataclass
class Carrier:
    tri: object
    seeds: dict
    owners: dict
    pages: dict
    reference: list
    target_stars: dict
    b: tuple
    v: tuple
    records: list
    hubs: list

    @classmethod
    def initial(cls, count):
        tri, seeds, native, stations = build_bank(count)
        for tet, labels in native.values():
            tet.setDescription('native|' + '|'.join(labels))
        for i, (cells, _) in enumerate(seeds):
            for tag, tet in cells.items():
                tet.setDescription(f'seed|{i}|{tag}')
        owners, pages, stars, reference = {}, {}, {}, []
        for index in range(count):
            g = f'g{index}'
            at = stations.index(g)
            tet, labels = native['a', 'H', at]
            owners[index] = tet, labels.index(g)
            if index+1 < count:
                reference.append((tet, R.Edge3.edgeNumber[labels.index(g)][labels.index(f'g{index+1}')]))
            tet, labels = native['b', 'V', at]
            pages[index] = tet, next(k for k, lab in enumerate(labels) if lab not in ('b', 'V', g))
            stars[index] = [t for t, labels in native.values() if f'w{index}' in labels]
        tet, labels = native['b','V',0]
        return cls(tri, dict(enumerate(seeds)), owners, pages, reference, stars,
                   (tet, labels.index('b')), (tet, labels.index('V')), [], [])

    def transport(self, tri, mapper):
        def address(c):
            return mapper(c[0]), c[1]
        return type(self)(tri, {i: ({k: mapper(t) for k,t in cells.items()}, names)
                             for i,(cells,names) in self.seeds.items()},
                       {i: address(c) for i,c in self.owners.items()},
                       {i: address(c) for i,c in self.pages.items()},
                       [address(c) for c in self.reference],
                       {i: [mapper(t) for t in cells] for i,cells in self.target_stars.items()},
                       address(self.b), address(self.v),
                       [(i,j,address(m)) for i,j,m in self.records],
                       [address(c) for c in self.hubs])

    def ideal_write(self, left, right, slit_side=0):
        """Consume two live charts and transport all surviving handles to the ideal table."""
        if left == right or left not in self.seeds or right not in self.seeds:
            raise ValueError("The pair must name two distinct live seeds")
        chosen = self.seeds[left], self.seeds[right]
        write_seed_pair(self.tri, *chosen)
        rank = compress_owner_path(self.tri, *chosen)
        tet = chosen[0][0]['A']
        w = tet.vertex(chosen[0][1]['A'].index('w')).index()
        names = {w:'w', vertex(self.b):'b', vertex(self.v):'V'}
        labels = {t.index(): [names.get(t.vertex(j).index(),str(t.vertex(j).index())) for j in range(4)]
                  for t in self.tri.tetrahedra()}
        result = reset_existing(self.tri, rank, 'w', labels, slit_side=slit_side)
        for i,t in result['kept'].items():
            t.setDescription(self.tri.tetrahedron(i).description())
        for t in result['cones']:
            t.setDescription('reset-cap')
        for i in (left, right):
            del self.seeds[i]
            del self.target_stars[i]
        output = self.transport(result['tri'], lambda t: result['kept'][t.index()])
        centre = next(t for t in result['cones'] if t.component().size()>2)
        output.records.append((left,right,(centre,0)))
        return output

    def target_rail(self):
        rails = {named_edge(s, k, 'b', p).index() for s in self.seeds.values()
                 for k,p in [('S1','1'),('S2','2')]}
        assert len(rails) <= 1
        return next(iter(rails),None)

    def read_pairs(self):
        readings = defaultdict(set)
        for i,c in self.owners.items():
            readings[vertex(c)].add(i)
        return {frozenset(s) for s in readings.values() if len(s)>1}

    def audit(self, ideal=False):
        assert self.tri.isValid() and self.tri.isOrientable()
        pieces = sorted(self.tri.triangulateComponents(),key=lambda c:c.size(),reverse=True)
        assert (pieces[0].isSolidTorus() if ideal else pieces[0].isSphere())
        assert all(c.isSphere() for c in pieces[1:])
        self.target_rail()
        assert len(self.records)+1 == len(pieces)
        pairs = {frozenset((i,j)) for i,j,_ in self.records}
        assert self.read_pairs() == pairs
        assert len({t.edge(k).index() for t,k in self.reference}) == len(self.reference)
        for i,(tet, edge) in enumerate(self.reference):
            external=tet.edge(edge)
            assert {external.vertex(0).index(),external.vertex(1).index()}=={
                vertex(self.owners[i]),vertex(self.owners[i+1])}
        for i,seed in self.seeds.items():
            assert named_edge(seed,'R','Z','X').degree()==1
            cells,names=seed
            assert cells['S1'].adjacentTetrahedron(names['S1'].index('w'))==cells['S2']
            w=cells['A'].vertex(names['A'].index('w')).index()
            actual={t.index() for t in self.tri.tetrahedra() if any(t.vertex(j).index()==w for j in range(4))}
            expected={t.index() for t in self.target_stars[i]} | {
                t.index() for key,t in cells.items() if 'w' in names[key]}
            assert len(self.target_stars[i])==8 and actual==expected


def arc(tri, f, apex, first):
    emb=f.embedding(0)
    tet=emb.simplex();indices=[j for j in range(4) if j!=emb.face()]
    at=next(j for j in indices if tet.vertex(j).index()==apex)
    start=next(j for j in indices if j!=at and tet.vertex(j).index()==first)
    end=next(j for j in indices if j not in (at,start))
    row=tet.index(),at,start,end
    x,y=(tet.edge(R.Edge3.edgeNumber[at][j]).index() for j in (start,end))
    return x,y,f.index(),row


def reverse(e):
    x,y,face,(tet,k,i,j)=e
    return y,x,face,(tet,k,j,i)


def live_gaps(carrier):
    rail=carrier.target_rail()
    if rail is None:return None,{}
    portals={cells['S1'].triangle(names['S1'].index('w')).index() for cells,names in carrier.seeds.values()}
    marks=[]
    for emb in carrier.tri.edge(rail).embeddings():
        marks.append(emb.simplex().triangle(emb.vertices()[3]).index())
    # Each port and each route face has just one bV edge occurrence. Other
    # faces may have two V corners, so their cyclic labels need not be unique.
    assert all(marks.count(portal) == 1 for portal in portals)
    start=marks.index(next(iter(portals)))
    ordered=marks[start:]+marks[:start]
    gap=-1
    gaps={}
    for face in ordered:
        if face in portals:gap+=1
        else:gaps[face]=gap
    return rail,gaps


def route(carrier, owner_only=False):
    left,right,_=carrier.records[-1]
    v,b=vertex(carrier.v),vertex(carrier.b)
    first=arc(carrier.tri,carrier.pages[left][0].triangle(carrier.pages[left][1]),v,b)
    last=reverse(arc(carrier.tri,carrier.pages[right][0].triangle(carrier.pages[right][1]),v,b))
    assert first[1]==last[0] and first[2]!=last[2]
    active,gaps=live_gaps(carrier)
    old_v={vertex(carrier.owners[i]) for i,j,m in carrier.records[:-1]}
    old_v.update(vertex(m) for i,j,m in carrier.records[:-1])
    old_v.update(vertex(c) for c in carrier.hubs)
    allowed=old_v|{b}
    marker_edges={frozenset((vertex(carrier.owners[i]),vertex(m))) for i,j,m in carrier.records[:-1]}
    marker_edges.update(frozenset((b,vertex(carrier.owners[i]))) for i,j,m in carrier.records[:-1])
    graph=defaultdict(list)
    for f in carrier.tri.triangles():
        vs=[f.vertex(i).index() for i in range(3)]
        if v not in vs or len(set(vs))!=3:continue
        endpoints=[q for q in vs if q!=v]
        if not set(endpoints)<=allowed:continue
        if owner_only and frozenset(endpoints) not in marker_edges:continue
        e=arc(carrier.tri,f,v,endpoints[0]);graph[e[0]].append(e);graph[e[1]].append(reverse(e))
    valid_gaps=set(gaps.values()) if active is not None else {None}
    for e in (first,last):
        if active in e[:2]:valid_gaps&={gaps.get(e[2])}
    candidates=[]
    for gap in valid_gaps:
        source,dest=last[1],first[0]
        parents={source:None};pending=deque([source])
        while pending and dest not in parents:
            u=pending.popleft()
            for e in graph[u]:
                n=e[1]
                if n in parents or (active in e[:2] and gaps.get(e[2])!=gap):continue
                parents[n]=e
                pending.append(n)
        if dest not in parents:continue
        path=[];u=dest
        while u!=source:
            e=parents[u];path.append(e);u=e[0]
        candidates.append([first,last]+path[::-1])
    if not candidates:
        raise ValueError(f'No old-record route for {(left,right)} under the live target-sector condition')
    return min(candidates,key=lambda p:(len(p),[e[2] for e in p]))


def advance(carrier,left,right,materialize=False,owner_only=False):
    ideal=carrier.ideal_write(left,right)
    ideal.audit(True)
    cycle=route(ideal,owner_only)
    out=fill_edge_cycle(ideal.tri,[e[3] for e in cycle],materialize_hub=materialize)
    complete=ideal.transport(out,lambda t:out.tetrahedron(t.index()))
    for i in range(ideal.tri.size(),out.size()):
        out.tetrahedron(i).setDescription('fill-fan')
    if materialize:complete.hubs.append((out.tetrahedron(ideal.tri.size()),1))
    complete.audit()
    return complete,[e[2] for e in cycle]


def shuffled_pairs(count, seed):
    """Deterministic family fixture, pairing consecutive entries of a shuffled permutation."""
    from random import Random
    if count < 2 or count % 2:
        raise ValueError("count must be positive and even")
    permutation = list(range(count))
    Random(seed).shuffle(permutation)
    return list(zip(permutation[::2], permutation[1::2]))


if __name__ == '__main__':
    import argparse
    import json
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--owners', type=int, default=32)
    p.add_argument('--seed', type=int, default=1729)
    p.add_argument('--limit', type=int)
    p.add_argument('--materialize-hubs', action='store_true')
    p.add_argument('--owner-only', action='store_true')
    p.add_argument('--certify-archive', action='store_true')
    args = p.parse_args()
    if args.materialize_hubs and args.certify_archive:
        p.error('the archive certificate requires monochromatic unmaterialized rows')
    pairs = shuffled_pairs(args.owners, args.seed)
    if args.limit is not None:
        if not 1 <= args.limit <= len(pairs):
            p.error('limit must lie between 1 and the number of pairs')
        pairs = pairs[:args.limit]
    carrier = Carrier.initial(args.owners)
    lengths = []
    edge_multiplicities = []
    record_visits = []
    for left, right in pairs:
        carrier, faces = advance(carrier, left, right, args.materialize_hubs, args.owner_only)
        length = len(faces)
        lengths.append(length)
        # Each half of a materialized row has the same blue edge and endpoints.
        cells = [carrier.tri.tetrahedron(i) for i in range(carrier.tri.size()-length, carrier.tri.size())]
        edge_use = Counter(t.edge(R.Edge3.edgeNumber[2][3]).index() for t in cells)
        edge_multiplicities.append(max(edge_use.values()))
        owners = {vertex(carrier.owners[i]) for i, _, _ in carrier.records}
        endpoints = Counter(t.vertex(k).index() for t in cells for k in (2,3)
                            if t.vertex(k).index() in owners)
        assert all(n % 2 == 0 for n in endpoints.values())
        record_visits.append(max(endpoints.values()) // 2)
    report = dict(pairs=pairs, lengths=lengths, total_length=sum(lengths),
                  tetrahedra=carrier.tri.size(), remaining_owners=sorted(carrier.seeds),
                  maximum_edge_uses_per_row=edge_multiplicities,
                  maximum_record_visits_per_row=record_visits)
    if args.certify_archive:
        from fan_archive_link_cuts import normalize_then_compress
        from fan_archive_compression import recone_certificate
        cert, openings = normalize_then_compress(carrier.tri)
        report.update(link_openings=openings, cut_face_pairs=cert.face_pairs,
                      archive_boundary=cert.original_boundary, archive_complete=cert.complete,
                      reason=cert.reason)
        if cert.complete:
            result, kept = recone_certificate(carrier.tri, cert)
            carrier.transport(result, lambda tet: kept[tet.index()]).audit()
            report['reconed_tetrahedra'] = result.size()
    print(json.dumps(report, indent=2))
