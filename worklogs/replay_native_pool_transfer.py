"""Verify a multichild native pool transfer and query its inherited far port again."""
from collections import defaultdict

import regina as R

from edge_cycle_filling import fill_edge_cycle
from iterated_owner_resets import Carrier, arc, reverse, vertex
from maintained_owner_routes import gap_audit, ideal_tree, path_to, port, root_paths
from one_sided_hub_refunds import write
from verify_pool_splits_and_joins import cone, fan, rim_edges


EDGE = R.Edge3.edgeNumber


def chart_faces(cells):
    faces = defaultdict(list)
    for t, names in cells.items():
        assert len(set(names)) == 4
        for f in range(4):
            faces[frozenset(names[:f] + names[f+1:])].append((t, f))
    assert max(map(len, faces.values())) <= 2
    return faces


def face_map(old, f, new, g):
    return R.Perm4(*(g if i == f else new.index(n) for i, n in enumerate(old)))


def replace(car, old, cells, tag):
    tri = car.tri
    out = R.Triangulation3()
    kept = {}
    address = {}
    for t in tri.tetrahedra():
        if t.index() in old:
            continue
        n = out.newTetrahedron()
        kept[t.index()] = n
        n.setDescription(t.description())
        for f in range(4):
            address[t.index(), f] = n, R.Perm4()
    chart = {}
    for j, labels in enumerate(cells):
        tet = out.newTetrahedron()
        tet.setDescription(f'{tag}|{j}')
        chart[tet.index()] = tuple(labels)
    old_faces, new_faces = chart_faces(old), chart_faces(chart)
    old_border = {k for k, x in old_faces.items() if len(x) == 1}
    assert old_border == {k for k, x in new_faces.items() if len(x) == 1}
    for sides in old_faces.values():
        if len(sides) == 2:
            (i, f), (j, g) = sides
            assert tri.tetrahedron(i).adjacentTetrahedron(f).index() == j
            assert tri.tetrahedron(i).adjacentGluing(f) == face_map(old[i], f, old[j], g)
    for k, sides in new_faces.items():
        i, f = sides[0]
        if len(sides) == 2:
            j, g = sides[1]
            out.tetrahedron(i).join(f, out.tetrahedron(j), face_map(chart[i], f, chart[j], g))
        else:
            j, g = old_faces[k][0]
            address[j, g] = out.tetrahedron(i), face_map(old[j], g, chart[i], f)
    for (i, f), (n, p) in address.items():
        if n.adjacentTetrahedron(p[f]) is not None:
            continue
        t = tri.tetrahedron(i)
        h = t.adjacentGluing(f)
        mate, q = address[t.adjacentTetrahedron(f).index(), h[f]]
        n.join(p[f], mate, q*h*p.inverse())
    def carry(row):
        i, v, a, b = row
        f, = set(range(4)) - {v, a, b}
        n, p = address[i, f]
        return n.index(), p[v], p[a], p[b]
    assert out.isValid() and out.isOrientable()
    return car.transport(out, lambda t: kept[t.index()]), chart, carry


def around(rim, i):
    return rim[i:] + rim[:i]


def sides(rim, a, b):
    arc1 = around(rim, rim.index(a))
    at = arc1.index(b)
    return arc1[:at+1], [a] + arc1[:at:-1] + [b]


def closed_edges(rim):
    return rim_edges(rim + rim[:1])


def chart_row(chart, v, a, b, centre=None):
    for i, labels in chart.items():
        if all(x in labels for x in [v, a, b]) and (centre is None or centre in labels):
            return i, labels.index(v), labels.index(a), labels.index(b)
    raise AssertionError((v, a, b, centre))


def private_chart(car, stage, rim, V, W, P, far):
    cells = {}
    for t in car.tri.tetrahedra():
        if t.description().startswith(f'one-side|{stage}|'):
            _, _, bank, _, j = t.description().split('|')
            bank, j = int(bank), int(j)
            poles = [P, P]
            poles[bank] = V if bank == far else W
            cells[t.index()] = tuple(poles + [rim[j], rim[(j+1) % len(rim)]])
    assert len(cells) == 2*len(rim)
    return cells


def physical(t, i):
    return t.vertex(i).index()


def selected(cycle, tri, chart, label):
    for j, row in enumerate(cycle):
        t, v, u, w = row
        if t in chart and chart[t][w] == label:
            nxt = cycle[(j+1) % len(cycle)]
            assert chart[nxt[0]][nxt[2]] == label
            return j, chart[t][u], chart[nxt[0]][nxt[3]]
    raise AssertionError('The prescribed private centre was not on the route.')


def step(tri, row):
    i, v, a, b = row
    t = tri.tetrahedron(i)
    f, = set(range(4)) - {v, a, b}
    return t.edge(EDGE[v][a]).index(), t.edge(EDGE[v][b]).index(), t.triangle(f).index(), row


def surface_fan_flips(triangles, anchor):
    faces = set(map(frozenset, triangles))
    layers = []
    while any(anchor not in face for face in faces):
        for face in sorted(faces, key=lambda f: sorted(f)):
            if anchor not in face:
                continue
            edge = face - {anchor}
            other = next((t for t in faces if t != face and edge <= t), None)
            if other is not None:
                break
        else:
            raise AssertionError('No front between the fan and its complement.')
        w, = other - edge
        u, v = sorted(edge)
        layers.append((anchor, u, v, w))
        faces -= {face, other}
        faces |= {frozenset((anchor, u, w)), frozenset((anchor, v, w))}
    return layers


def split_fill(car, cycle, pool, rim, centre, disk, stage, target_count, later,
               suffix=(), outer_mirror=None):
    j, a, b = selected(cycle, car.tri, pool, centre)
    assert j >= 2 and j+1 < len(cycle)
    left, right = sides(rim, a, b)
    assert min(len(left), len(right)) >= 3, (a,b,left,right)
    disks = [fan(part, a) for part in (left, right)]
    fresh = []
    for p, part, data in zip(('PL','PR'), (left, right), disks):
        fresh += cone(p, cone('V', closed_edges(part)) + data)
    if outer_mirror is None:
        fresh += surface_fan_flips(disk, a)
    else:
        fresh += cone(outer_mirror, disks[0]+disks[1])
    # Only the currently accessed P is replaced; keep all previous records.
    centres = [physical(car.tri.tetrahedron(i), labs.index(centre))
               for i,labs in pool.items() if centre in labs]
    assert len(set(centres)) == 1
    car.hubs = [ref for ref in car.hubs if vertex(ref) != centres[0]]
    car, table, carry = replace(car, pool, fresh, f'pool-{stage}')
    gate = chart_row(table, 'V', a, b, 'PL')
    rows = [carry(row) for row in cycle[:j]] + [gate] + [carry(row) for row in cycle[j+2:]]
    suffix = [carry(row) for row in suffix]
    gap_audit(car, {step(car.tri, row)[2] for row in rows})
    offset = car.tri.size()
    tri = fill_edge_cycle(car.tri, rows)
    car = car.transport(tri, lambda t: tri.tetrahedron(t.index()))
    car.audit()
    first = tri.tetrahedron(offset)
    source = port(car, stage+1)[0]
    near, = [k for k in (0,1) if first.edge(EDGE[k][2]).index()==source]
    far = 1-near
    gate_cell = tri.tetrahedron(offset+j)
    old_side = gate_cell.adjacentTetrahedron(1-far).index()
    active, = set(table[old_side]) & {'PL','PR'}
    which = int(active == 'PR')
    old = {i: t for i,t in table.items() if active in t}
    old_rim = (left, right)[which]
    assert {tri.tetrahedron(i).index() for i in old} == {
        e.simplex().index() for e in tri.tetrahedron(old_side).vertex(
            table[old_side].index(active)).embeddings()}
    if later is None:
        return car, {'gate': (a,b),'old_rim':len(rim),'return':len(rows),
                     'far_arc':len(old_rim),'confirmed_far_mate':True}

    qrim = [f'q{i}' for i in range(len(rows))]
    qrim[j], qrim[(j+1)%len(qrim)] = a,b
    qdisk = fan(qrim, qrim[1])
    for k in range(len(rows)):
        poles = ['W_new','W_new']
        poles[far] = 'V'
        old[offset+k] = tuple(poles+[qrim[k], qrim[(k+1)%len(qrim)]])
    qarc, = [p for p in sides(qrim,b,a) if len(p)>2]
    merged = old_rim + qarc[1:-1]
    assert len(set(merged)) == len(merged)
    back = disks[which]+qdisk
    new = cone('merged', cone('V',closed_edges(merged))+back) + cone('W_new',qdisk)
    car, chart, carry_join = replace(car, old, new, 'pool-joined')
    suffix = [carry_join(row) for row in suffix]
    car.audit()
    assert later in old_rim[1:-1], (later, old_rim)
    entry = chart_row(chart,'V',qrim[1],'merged')
    exit_gate = chart_row(chart,'V','merged',later)
    first_radial = step(car.tri,entry)[0]
    bridge = native_bridge(car, stage, source_index=stage+1, far_g=first_radial)
    path = bridge+[entry, exit_gate]+suffix
    arcs = [step(car.tri,row) for row in path]
    assert all(a[1]==b[0] for a,b in zip(arcs,arcs[1:]))
    assert len({e[0] for e in arcs} | {arcs[-1][1]}) == len(arcs)+1
    fset = {e[2] for e in arcs}
    assert arcs[-1][1] == port(car,target_count+15)[0]
    gap_audit(car,fset)
    tag = chart_row(chart, 'V', qrim[1], 'merged')
    centre_vertex = car.tri.tetrahedron(tag[0]).vertex(tag[3])
    assert {e.simplex().index() for e in centre_vertex.embeddings()} == {
        i for i,labels in chart.items() if 'merged' in labels}
    retain = {car.tri.tetrahedron(i).description(): labels
              for i,labels in chart.items() if 'merged' in labels}
    return car, fset, retain, merged, back, {
        'gate':(a,b),'old_rim':len(rim),'return':len(rows),
        'far_arc':len(old_rim),'new_rim':len(merged),'inherited_next_port':later}


def native_bridge(car, stage, source_index, far_g):
    v,b = vertex(car.v),vertex(car.b)
    g,m = vertex(car.owners[stage]),vertex(car.records[-1][2])
    stages = [[(port(car,source_index)[0],[])]]
    for l,r in ((b,g),(g,m),(m,g)):
        nxt = []
        for face in car.tri.triangles():
            if {face.vertex(i).index() for i in range(3)} != {v,l,r}:
                continue
            e = arc(car.tri,face,v,l)
            for radial,path in stages[-1]:
                if e[0]==radial:
                    nxt.append((e[1],path+[e[3]]))
        stages.append(nxt)
    return next(rows for end,rows in stages[-1] if end==far_g)


def query_cycle(ideal, tree, stage, target):
    first = port(ideal, stage)
    last = reverse(port(ideal, target))
    assert first[1] == last[0]
    _, parents = root_paths(ideal,tree,first[0])
    route = path_to(parents,last[1])
    return [e[3] for e in [first,last]+[reverse(e) for e in reversed(route)]], parents


def check():
    n = 16
    prefix = (2,10,0,14,6)
    car,tree = Carrier.initial(2*n),set()
    for j,x in enumerate(prefix):
        remaining = sorted(set(range(n))-set(prefix[:j+1]))
        car,tree,length,*_ = write(car,tree,j,n+x,list(range(j+1,n)),[n+y for y in remaining])
    # Hub 4 has precisely three live b-child cohorts 7..9, 11..13, and 15.
    stage = len(prefix)
    ideal,tree = ideal_tree(car,tree,stage,n+11)
    rows, parents = query_cycle(ideal,tree,stage,n+11)
    hub = ideal.hubs[-1]
    far = hub[1]
    rim = [f'u{i}' for i in range(length)]
    old = private_chart(ideal,stage-1,rim,'V','W','P',far)
    next_path = path_to(parents,port(ideal,n+15)[0])
    ends_at_hub = [j for j,e in enumerate(next_path)
                   if e[3][0] in old and old[e[3][0]][e[3][3]] == 'P']
    i, = ends_at_hub
    leave = next_path[i+1][3]
    later = old[leave[0]][leave[3]]
    used = set()
    for y in set(range(n))-set(prefix)-{11}:
        for e in path_to(parents,port(ideal,n+y)[0]):
            ix,_,a,b = e[3]
            if ix in old and old[ix][a]=='P':
                used.add(old[ix][b])
    _, entry, exit_ = selected(rows,ideal.tri,old,'P')
    # The return traverses the lookup path in reverse.
    used.add(entry)
    assert exit_ not in used and len(used) == 3, (exit_, used)
    suffix = [e[3] for e in next_path[i+2:]]
    car,tree,retained,new_rim,back,first_result = split_fill(
        ideal,rows,old,rim,'P',None,stage,n,later,suffix,outer_mirror='W')
    stage += 1
    ideal,tree = ideal_tree(car,tree,stage,n+15)
    rows,_ = query_cycle(ideal,tree,stage,n+15)
    active = {t.index():retained[t.description()] for t in ideal.tri.tetrahedra()
              if t.description() in retained}
    assert len(active)==len(retained)
    car,second_result = split_fill(ideal,rows,active,new_rim,'merged',back,stage,n,None)
    car.audit()
    assert car.read_pairs() == {frozenset((j,n+y)) for j,y in enumerate((*prefix,11,15))}
    return {'prefix':prefix,'first_query':11,'next_query':15, 'first':first_result,
            'next':second_result,'records':len(car.records),'surviving_seeds':len(car.seeds),
            'reference_edges':len(car.reference),'native_child_ports':sorted(used)}


if __name__=='__main__':
    print(check())
