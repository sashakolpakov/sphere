"""Two genuine private handles, two sparse lookups and separately registered cap paths."""

from verify_active_released_loop_caps import attach_and_register
from verify_closed_double_sided_meridian_exchange import old_chart, refill_closed
from verify_crossed_trunk_support_switch import sphere_component
from verify_local_meridian_fan_edits import R, join
from verify_paired_hole_closed_meridian_exchange import edge_ref
from verify_sparse_closed_second_slit import closed_sparse_slit
from verify_sparse_rear_hub_reset import access_chart, detached_chart, grow, mark_vertices, path_pillow


def first_detached(n, green, pending, *, exterior_cone=True, additional_reds=(), track_pillow=False):
    """Return connected sphere, named tetra IDs, old path occurrences, and pending corners."""
    reserves = (pending,*additional_reds)
    def complete(mesh, fixed):
        table = {te.description(): te for te in mesh.tetrahedra()}
        cuffs = [[(table[f'mount {j}'].index(), 2, 3) for j in range(r+1,r+5)] for r in reserves]
        return attach_and_register(
            mesh, fixed, extra_cuffs=cuffs, all_caps=True, exterior_cone=exterior_cone,
        )

    source, disk, fixed, arms, caps, all_arms = access_chart(n, green, complete, other_red=reserves)
    named,corners = {},{}
    for k,start in enumerate(reserves,1):
        prefix = '' if k==1 else f'later {start} '
        reserve, = [te for te in source.tetrahedra() if te.description().startswith(f'pending-red {start} ')]
        named[prefix+'pending'] = reserve.index()
        corners[prefix+'pending'] = tuple(map(int, reserve.description().split()[-2:]))
        for kind, records in (('cap', caps[k]), ('arm', all_arms[k])):
            for j, (i, *local) in enumerate(records):
                named[prefix+f'{kind} {j}'] = i
                corners[prefix+f'{kind} {j}'] = tuple(local)
    pillow = []
    def record(mesh,w,vertices,faces):
        before = mesh.size()
        output = path_pillow(mesh,w,vertices,faces)
        if track_pillow:pillow.extend(range(before,mesh.size()))
        return output
    detached, rows, strand, _ = detached_chart(
        n, green, initial_parts=(source, disk, fixed, arms), watch=named, detach=record,
    )
    sphere, image = sphere_component(detached, rows['pending'].index())
    mapped = {label: image[te.index()] for label, te in rows.items()}
    mapped.update({f'lower-pillow 0 {j}':image[i] for j,i in enumerate(pillow)})
    path = []
    for edge in strand:
        ep = edge.embedding(0)
        path.append((image[ep.tetrahedron().index()], ep.vertices()[0], ep.vertices()[1]))
    assert len(mark_vertices([edge_ref((sphere.tetrahedron(i), a, b)) for i,a,b in path])) == 47
    return sphere, mapped, path, corners


def prepare_second(sphere, rows, start, green):
    mid = start + 3
    rear = 'rear'
    requests = [(rear, mid), (rear, green), (mid, mid-1), (mid-1, mid-2), (mid-2, start),
                (mid, mid+1), (mid+1, mid+2), (mid+2, start+6)]
    frozen = {}
    for a,b in requests:
        i = b if a == rear else min(a,b)
        te = sphere.tetrahedron(rows[f'rear {i}'])
        u = 1 if a == rear else 2 + (a != i)
        v = 2 + (b != i)
        frozen[a,b] = te, 0, u, v, 6-u-v
    terminal = grow(sphere, requests, frozen).vertex(3)
    for i in range(start, start+6):
        front = sphere.tetrahedron(rows[f'front {i}'])
        cover = front.adjacentTetrahedron(0)
        assert {cover.vertex(k).index() for k in range(4)} == {
            terminal.index(), *(front.vertex(k).index() for k in (1,2,3))
        }
    assert sphere.isValid() and sphere.isSphere()
    return terminal.index()


def archive_closed_middle(mesh, edge, x, h=2):
    """Keep the outside X and h support levels on each side of a closed seam."""
    chart, vertices = old_chart(edge, x)
    j,k = h,len(vertices)-h-2
    assert 0 < j < k < len(vertices)-1 and vertices[j] == vertices[k]

    def side(pair, missing, end):
        i, = [i for i, labels in chart.items() if set(pair) <= set(labels)]
        labels = chart[i]
        local = [('off', d) for d in range(4)]
        for old, new in [('c','c'), ('d','d'), (end,('end',end))]:
            local[labels.index(old)] = new
        return mesh.tetrahedron(i), local, labels.index(missing)

    banks = {}
    for end in (j,k):
        left = side((end-1,end), end-1, end)
        right = side((end,end+1), end+1, end)
        assert left[0].adjacentTetrahedron(left[2]) == right[0]
        left[0].unjoin(left[2])
        banks[end] = (left,right)
    pillow = {}
    for layer in ('active','archive'):
        for end in (j,k):
            pillow[layer,end] = mesh.newTetrahedron(), ['c','d','tip',('end',end)]
        a,aa = pillow[layer,j]
        b,bb = pillow[layer,k]
        join((a,aa,3),(b,bb,3))
    for end in (j,k):
        a,aa = pillow['active',end]
        b,bb = pillow['archive',end]
        for face in (0,1):
            join((a,aa,face),(b,bb,face))
        active, archive = banks[end] if end == j else banks[end][::-1]
        join((a,aa,2),active)
        join((b,bb,2),archive)
    live = pillow['active',j][0].edge(0)
    assert live != pillow['archive',j][0].edge(0) and live.degree() == 2*h+4
    assert mesh.isValid() and mesh.isSphere()
    return live


def second_fold(sphere, rows, strand, corners, red, green, *, extra_marks=()):
    """Return (sphere,D',fixed,arms), relocated old edge occurrences, and named rows.

    All old edge occurrences including optional watches use (tetrahedron ID,a,b).
    """
    terminal = prepare_second(sphere, rows, red, green)
    closed_sparse_slit(sphere, rows, red+4, green, terminal)
    old = edge_ref((sphere.tetrahedron(rows['pending']), *corners['pending']))
    front = sphere.tetrahedron(rows[f'front {green}'])
    outer = front.adjacentTetrahedron(1)
    xslot = front.adjacentGluing(1)[1]
    cells = []
    for j in range(red+1, red+5):
        front = sphere.tetrahedron(rows[f'front {j}'])
        p = front.adjacentGluing(0)
        cells.append((front.adjacentTetrahedron(0).index(),p[0],p[2],p[3],p[1]))
    short = archive_closed_middle(sphere, old, outer.vertex(xslot).index())
    # Keep an occurrence outside the short edge star for every old edge mark.
    star = {ep.tetrahedron().index() for ep in short.embeddings()}
    watch = []
    for i,a,b in [*strand,*extra_marks]:
        edge = edge_ref((sphere.tetrahedron(i),a,b))
        ep = next(ep for ep in edge.embeddings() if ep.tetrahedron().index() not in star)
        direction = sphere.tetrahedron(i).vertex(a) == ep.tetrahedron().vertex(ep.vertices()[0])
        u,v = (0,1) if direction else (1,0)
        watch.append((ep.tetrahedron().index(),ep.vertices()[u],ep.vertices()[v]))
    result, fx = refill_closed(sphere,short,outer.vertex(xslot).index(),2,return_mesh=True)
    assert len(fx) == 1
    image = {
        int(te.description().split()[1]):te for te in result.tetrahedra()
        if te.description().startswith('outside ')
    }
    cap = [(image[rows[f'cap {i}']].index(), *corners[f'cap {i}']) for i in range(4)]
    arms = [(image[rows[f'arm {i}']].index(), *corners[f'arm {i}']) for i in range(2)]
    carry = [(image[i].index(),a,b) for i,a,b in watch]
    q,t,u,v,z = cells[0]
    first = image[q]
    owner, private, maintained = (first.vertex(j) for j in (t,u,z))
    contact, = [
        face for face in result.triangles()
        if sum(face.vertex(j) == owner for j in range(3)) == 2
        and any(face.vertex(j) == private for j in range(3))
    ]
    fixed, = [ep.tetrahedron() for ep in contact.embeddings() if
              any(ep.tetrahedron().vertex(i) == maintained for i in range(4))]
    ids = [fixed.vertex(i).index() for i in range(4)]
    a,z = ids.index(private.index()),ids.index(maintained.index())
    l,r = [i for i in range(4) if i not in (a,z)]
    support = [(image[i].index(),miss) for i,_,_,_,miss in cells] + [(fixed.index(),z)] + cap
    named = {name:image[i].index() for name,i in rows.items() if i in image}
    for name,i in named.items():
        if name.startswith(('front ','rear ','mount ')):
            result.tetrahedron(i).setDescription(name)
    return (result,support,(fixed.index(),a,l,r,z),arms),carry,named


def second_detached(n, green, red, spent, parts, carry, *, keep_rows=None, detach=path_pillow,
                    pillow_index=None):
    """Complete the second true cap bypass while preserving independent old edge occurrences."""
    before = {f'old-edge {i}':t for i,(t,_,_) in enumerate(carry)}
    if keep_rows:
        before.update(keep_rows)
    pillow = []
    def record(mesh,w,vertices,faces):
        size = mesh.size()
        output = detach(mesh,w,vertices,faces)
        if pillow_index is not None:pillow.extend(range(size,mesh.size()))
        return output
    main, rows, path, dormant = detached_chart(
        n, green, initial_parts=parts, watch=before, active_start=red, spent=spent, detach=record,
    )
    sphere, image = sphere_component(main, rows[f'front {green+1}'].index())
    old = [(image[rows[f'old-edge {i}'].index()],a,b) for i,(_,a,b) in enumerate(carry)]
    new = []
    for e in path:
        ep = e.embedding(0)
        new.append((image[ep.tetrahedron().index()],ep.vertices()[0],ep.vertices()[1]))
    named = {name:image[te.index()] for name,te in rows.items() if te.index() in image}
    named.update({f'lower-pillow {pillow_index} {j}':image[i] for j,i in enumerate(pillow)})
    return sphere, named, old, new, dormant


def check(n, green1, red, green2):
    sphere, rows, path, pending = first_detached(n,green1,red)
    parts, carry, _ = second_fold(sphere,rows,path,pending,red,green2)
    folded = parts[0].size()
    result, _, old, new, dormant = second_detached(
        n,green2,red,{*range(1,7),green1-1,green1},parts,carry,
    )
    vertex_sets = [
        set(mark_vertices([edge_ref((result.tetrahedron(i),a,b)) for i,a,b in strand]))
        for strand in (old,new)
    ]
    assert all(len(verts)==47 for verts in vertex_sets)
    assert vertex_sets[0].isdisjoint(vertex_sets[1])
    assert result.isSphere()
    return folded, result.size(), len(dormant)


if __name__ == '__main__':
    for parameters in ((36,23,10,30),(36,30,10,23),(48,17,23,37)):
        print(*parameters,*check(*parameters),flush=True)
