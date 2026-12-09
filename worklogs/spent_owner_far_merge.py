"""Merge a far-frame radial occurrence and read matched native station rays afterwards."""
from collections import defaultdict

import regina as R

from forward_tree_model import Model
from iterated_owner_resets import Carrier, vertex
from maintained_owner_routes import forward_write, gap_audit, path_to, port, root_paths
from radial_branch_transfer import peel
from visible_predecessor_routing import frame_depth, groups

EDGE = R.Edge3.edgeNumber


class RayCarrier(Carrier):
    def read_pairs(self):
        # One fixed mark class for all reset centres. Their order is immaterial.
        centres = {vertex(m) for _, _, m in self.records}
        rays = {}
        for station, (t, g) in self.owners.items():
            labels = t.description().split('|')
            a = labels[-4:].index('a')
            edge = t.edge(EDGE[a][g]).index()
            assert edge not in rays
            rays[edge] = station
        reading = defaultdict(set)
        for f in self.tri.triangles():
            for i in range(3):
                m = f.vertex(i).index()
                if m in centres and f.edge(i).index() in rays:
                    reading[m].add(rays[f.edge(i).index()])
        assert set(reading) == centres
        assert all(len(s) == 2 for s in reading.values())
        return {frozenset(s) for s in reading.values()}


def tree_ids(carrier, faces, model, source, remaining, count):
    root = port(carrier, source)[0]
    _, parents = root_paths(carrier, faces, root)
    known, inverse = {}, {}
    for y in remaining:
        terminal = port(carrier, count+y)[0]
        material = [root] + [e[1] for e in path_to(parents, terminal)]
        logical = model.path(y)
        assert len(material) == len(logical)
        for node, edge in zip(logical, material):
            assert known.setdefault(node, edge) == edge
            assert inverse.setdefault(edge, node) is node
    assert set(parents) == set(inverse) and len(known) == model.audit()
    return known


def local_merge(carrier, faces, page, source, targets):
    tri = carrier.tri
    before_size = tri.size()
    root = port(carrier, source)[0]
    _, parents = root_paths(carrier, faces, root)
    paths = {y: [e[2] for e in path_to(parents, port(carrier, y)[0])] for y in targets}
    keep = {idx: (tri.triangle(idx).embedding(0).simplex(), tri.triangle(idx).embedding(0).face())
            for idx in faces if idx != page}
    f = tri.triangle(page)
    emb = f.embedding(0)
    old, boundary = emb.simplex(), emb.face()
    pole = vertex(carrier.v)
    v = next(j for j in range(4) if j != boundary and old.vertex(j).index() == pole)
    g, w = [j for j in range(4) if j not in (boundary, v)]
    assert old.vertex(g) != old.vertex(w)
    mate, perm = old.adjacentTetrahedron(boundary), old.adjacentGluing(boundary)
    # Put t*double(VGw) across the selected one-V page. Its boundary keeps all
    # three old edge directions, including the original physical blue Gw.
    order = [v,g,w,boundary]
    other = [perm[j] for j in order]
    old.unjoin(boundary)
    p, r = tri.newTetrahedron(), tri.newTetrahedron()
    for t, neighbour, frame in ((p,old,order), (r,mate,other)):
        t.setDescription('far-occurrence-merge')
        t.join(3,neighbour,R.Perm4(*frame))
    for i in range(3):
        p.join(i,r,R.Perm4())
    # Open the tVG and tVw pages at their common Vt to produce the parallel Gw.
    rail = p.edge(EDGE[0][3]).index()
    cut = [p.triangle(i) for i in (1,2)]
    where = [next(j for j in range(3) if f.edge(j).index() == rail) for f in cut]
    assert tri.move02(cut[0],where[0],cut[1],where[1])
    pillow = tri.tetrahedron(before_size+2)
    new = next(e for e in (pillow.edge(i) for i in range(6)) if e.degree()==2
               and {e.vertex(j).index() for j in range(2)} == {p.vertex(1).index(),p.vertex(2).index()})
    assert new != p.edge(EDGE[1][2])
    assert tri.hasCollapseEdge(new) and tri.collapseEdge(new)
    assert tri.size() == before_size+2
    assert p.vertex(1) == p.vertex(2) and p.edge(EDGE[0][1]) == p.edge(EDGE[0][2])
    live = {idx:t.triangle(j).index() for idx,(t,j) in keep.items()}
    newfaces = set(live.values())
    assert len(newfaces) == len(live)
    _, parents = root_paths(carrier,newfaces,port(carrier,source)[0])
    for y, prior in paths.items():
        assert [e[2] for e in path_to(parents,port(carrier,y)[0])] == [live[f] for f in prior if f in live]
    gap_audit(carrier,newfaces)
    carrier.audit()
    return newfaces


def maximum_forest(order):
    """Weight each occupied arrow in the exact full-promotion model."""
    model, history = Model(len(order)), []
    weights = {}
    for j,q in enumerate(order):
        path = model.path(q)
        depths = sorted(frame_depth(model,q,p) for _,p in groups(history,q))
        model.write(q,depths=depths,far_only=True,promote_depths=depths)
        for token, occupied in model.last_promotions:
            assert token[0] == 'owner-' and occupied
            weights[token[1],j] = occupied
        history.append(q)
    parent = list(range(len(order)))
    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    forest = set()
    for a,b in sorted(weights,key=lambda edge:(weights[edge],*edge),reverse=True):
        if root(a) != root(b):
            parent[root(a)] = root(b)
            forest.add((a,b))
    return weights,forest


def audit_fork_rows(carrier, expected_peels):
    """Use corner roles even on rows whose two red tips have one true name."""
    from collections import Counter
    rows = defaultdict(list)
    for t in carrier.tri.tetrahedra():
        tag = t.description().split('|')
        if tag[0] == 'hybrid-fork':
            a,b,p,q,v,blue = map(int,tag[1:])
            rows[a,b].append((t,p,q,v,blue))
    assert sum(map(len,rows.values())) == 2*expected_peels
    cores = set()
    for cells in rows.values():
        census = Counter()
        rims = [set(),set()]
        local_cores = set()
        for t,p,q,v,b in cells:
            local_cores.add(t.edge(EDGE[p][q]).index())
            census[t.edge(EDGE[v][b]).index()] += 1
            for rim,opposite in zip(rims,(q,p)):
                rim.add(t.triangle(opposite).index())
        core, = local_cores
        assert core not in cores
        cores.add(core)
        assert max(census.values()) <= 2
        assert all(len(rim)==len(cells) for rim in rims)


def check(order, *, offline=False):
    n = len(order)
    carrier, faces, model = RayCarrier.initial(2*n),set(),Model(n)
    history = []
    weights,forest = maximum_forest(order)
    observed = {}
    counts = {'writes':0,'merges':0,'same_component':0,'child_peels':0,'paid_fan_sectors':0}
    for j,q in enumerate(order):
        future = order[j+1:]
        candidates = {p for _,p in groups(history,q)}
        depths = sorted(frame_depth(model,q,p) for p in candidates)
        carrier,faces,sectors,_,_ = forward_write(carrier,faces,j,n+q,list(range(j+1,n)),
                                  [n+y for y in future],j,depths=depths,far_only=True,raw_aliases=True)
        assert model.write(q,depths=depths,far_only=True)[0] == sectors
        counts['writes'] += 1
        counts['paid_fan_sectors'] += sectors
        fresh = model.last_births[2]
        children = [node for node in fresh.children if node.token in {('owner-',p) for p in candidates}]
        for child in children:
            ids = tree_ids(carrier,faces,model,j+1,future,n)
            root = port(carrier,j+1)[0]
            _, parents = root_paths(carrier,faces,root)
            incoming = parents[ids[child]]
            assert incoming[0] == ids[fresh]
            arrow = child.token[1],j
            observed[arrow] = len(child.children)
            same_class = vertex(carrier.owners[j]) == vertex(carrier.owners[arrow[0]])
            if same_class:
                counts['same_component'] += 1
            if (arrow in forest if offline else not same_class):
                assert not same_class
                faces = local_merge(carrier,faces,incoming[2],j+1,[n+y for y in future])
                counts['merges'] += 1
            else:
                mid = ids[child]
                for _ in child.children:
                    faces,mid,_ = peel(carrier,faces,j+1,[n+y for y in future],mid,n,
                                       raw_aliases=True,fork_arrow=arrow)
                    counts['child_peels'] += 1
                assert mid is None
            fresh.children.remove(child)
            assert child.gap is None
            for station in child.children:
                fresh.attach(station)
            child.children = []
            node = fresh
            while node is not None:
                node.refresh()
                node = node.parent
            tree_ids(carrier,faces,model,j+1,future,n)
        history.append(q)
    carrier.audit()
    audit_fork_rows(carrier,counts['child_peels'])
    assert weights == observed
    if offline:
        assert counts['child_peels'] == sum(w for e,w in weights.items() if e not in forest)
    return counts


if __name__ == '__main__':
    import argparse
    from collections import Counter
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--aligned-height',type=int)
    parser.add_argument('--seed',type=int,default=2)
    args = parser.parse_args()
    if args.aligned_height is not None:
        from aligned_atom_family import generate
        order,_ = generate(args.aligned_height,args.seed)
        weights,forest = maximum_forest(order)
        residual = Counter(w for e,w in weights.items() if e not in forest)
        print(dict(n=len(order),residual_by_weight=dict(sorted(residual.items()))))
    else:
        for order in ((0,2,4,1,3,5), (10,0,7,2,9,5,1,8,3,11,4,6),
                      (0,5,12,13,1,9,15,2,11,3,7,8,16,6,14,4,10)):
            print(check(order),check(order,offline=True),flush=True)
