"""Reassemble one parameter ball per complete chain, including all of its visits."""
from collections import defaultdict
from fan_archive_compression import Certificate, recone_certificate
from one_sided_hub_refunds import EDGE
from refill_terminal_chain_strips import replay
from slit_boundary_tools import extract


def recast_stages(car):
    tri = car.tri
    tags, archived = {}, set()
    for t in tri.tetrahedra():
        if t.description().startswith('one-side|'):
            tags[t.index()] = tuple(map(int,t.description().split('|')[1:]))
            archived.add(t.index())
    cuts, bounds = set(), []
    for idx in sorted(archived):
        t = tri.tetrahedron(idx)
        for f in range(4):
            adj = t.adjacentTetrahedron(f).index()
            if adj in archived and tags[adj][0] == tags[idx][0]:
                continue
            if adj in archived:
                cuts.add((idx,f))
            bounds.append((idx,f))
    sep, _ = extract(tri, archived, set())
    cert = Certificate(archived,cuts,[],True,'cut birth stars',
                       sep.countBoundaryTriangles(),len(bounds))
    out, kept = recone_certificate(tri,cert)
    car.hubs = []
    carried = car.transport(out,lambda t: kept[t.index()])
    carried.audit()
    flanks = {}
    for j,(idx,f) in enumerate(bounds):
        stage, bank, near, pos = tags[idx]
        if f == 1-bank:
            flanks[stage,pos,bank] = out.tetrahedron(len(kept)+j), near
    return carried, flanks


def check(count=24, seed=18):
    native, model, sites, ranks = replay(count,seed)
    car, flanks = recast_stages(native)
    tri = car.tri
    slot_edge, stages = {},defaultdict(dict)
    for (stage,pos),slot in sites.items():
        edge = flanks[stage,pos,0][0].edge(EDGE[2][3]).index()
        assert slot_edge.setdefault(slot,edge) == edge
        stages[slot][stage] = pos
    assert len(set(slot_edge.values())) == len(model.slot_chain) == len(slot_edge)
    archive, allowed, encounters = set(),set(),0
    for slot, blue in slot_edge.items():
        e=tri.edge(blue)
        assert e.degree() == 2+2*len(stages[slot])
        for emb in e.embeddings():
            idx = emb.simplex().index()
            assert idx not in archive
            archive.add(idx)
            allowed.update((idx,emb.vertices()[j]) for j in (2,3))
    for root in model.chain_minima:
        chain = [root]
        while chain[-1] in model.slot_successor:
            chain.append(model.slot_successor[chain[-1]])
        encounters += len(set().union(*(stages[s] for s in chain)))
        for older,younger in zip(chain,chain[1:]):
            common = sorted(stages[older].keys() & stages[younger].keys())
            assert common
            for t in common:
                p,q = stages[older][t],stages[younger][t]
                assert q == p+1
                t0,near = flanks[t,p,0]
                banks = (near,) if t==common[0] else (0,1)
                for bank in banks:
                    a = flanks[t,p,bank][0]
                    b = flanks[t,q,bank][0]
                    assert a.adjacentTetrahedron(2) == b and a.adjacentGluing(2)[2] == 3
                    allowed.update(((a.index(),2),(b.index(),3)))
    cut=set()
    for idx in sorted(archive):
        t=tri.tetrahedron(idx)
        for f in range(4):
            if t.adjacentTetrahedron(f).index() in archive and (idx,f) not in allowed:
                cut.add((idx,f))
    before,_=extract(tri,archive,set())
    after,_=extract(tri,archive,cut)
    parts=after.triangulateComponents()
    assert len(parts) == len(model.chain_minima) and all(c.isBall() for c in parts)
    predicted=6*len(slot_edge)-2*len(parts)+4*encounters
    assert after.countBoundaryTriangles() == predicted
    cert=Certificate(archive,cut,[],True,'welded chain balls',before.countBoundaryTriangles(),predicted)
    out,kept=recone_certificate(tri,cert)
    car.transport(out,lambda t: kept[t.index()]).audit()
    return dict(chains=len(parts),chain_slots=len(slot_edge),chain_passages=encounters,
                old_column_cells=len(archive),matched_ball_boundary=predicted)


if __name__=='__main__':
    print(check())
