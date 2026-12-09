"""Trace one actual spent AC subword through an unmatched end and its next open split."""
from verify_forced_switch_port_order import actual, exact, switch_at
from verify_inherited_guard_cleanup import template
from verify_inherited_paired_toggles import temporal_chart
from verify_open_pair_bridge import physical_edge
from verify_opposite_marked_register import mark_opposite
from verify_second_open_strip_split import graft


def page(rows, station, owner):
    i = exact(rows, ('A', 'C', 'H'+station, owner))
    return i, rows[i].index(owner)


def rail_at(tri, rows, port):
    return physical_edge(tri, rows, port[0], 'A', 'C')


def split_rail(tri, rows, first, second):
    edge = rail_at(tri, rows, first)
    flags = {}
    indices = []
    for i, f in (first, second):
        assert rail_at(tri, rows, (i, f)) == edge
        tet = tri.tetrahedron(i)
        face = tet.triangle(f)
        j, = [j for j, e in enumerate(edge.embeddings())
              if e.simplex().triangle(e.vertices()[3]) == face]
        indices.append(j)
        for j, name in enumerate(rows[i]):
            if j != f:
                flags[name] = (i, j)
    old_size = tri.size()
    assert len(flags) == 4 and tri.zeroTwoMove(edge, *indices)
    names = {tri.tetrahedron(i).vertex(j).index(): name for name, (i, j) in flags.items()}
    for i in range(old_size, tri.size()):
        rows.append([names[tri.tetrahedron(i).vertex(j).index()] for j in range(4)])


def ring(edge, rows):
    return [rows[e.simplex().index()][e.vertices()[2]] for e in edge.embeddings()]


def contains_interval(word, interval):
    for sequence in (word, word[::-1]):
        doubled = sequence + sequence
        if any(doubled[i:i+len(interval)] == interval for i in range(len(word))):
            return True
    return False


def closure_corridor(tri, rows, first, last):
    """Return the adjacent AC directions across an actual end-pillow AHH face."""
    tips = {'A', 'C', 'H'+first, 'H'+last}
    pair = [i for i, row in enumerate(rows) if set(row) == tips]
    assert len(pair) == 2
    left, right = pair
    for omitted in ('A','C'):
        tet = tri.tetrahedron(left)
        face = rows[left].index(omitted)
        assert tet.adjacentTetrahedron(face).index() == right
        gluing = tet.adjacentGluing(face)
        assert all(rows[left][j] == rows[right][gluing[j]] for j in range(4) if j != face)
    rails = [physical_edge(tri, rows, i, 'A', 'C').index() for i in pair]
    assert len(set(rails)) == 2
    return frozenset(rails)


def next_open_split(tri, rows, old_arms, cut):
    corners = actual(tri)
    def at(names, name):
        i = exact(rows, names)
        return corners[i][rows[i].index(name)]
    root_edge = old_arms[0][:2]
    known = {key: at([ext, hub, *root_edge], old)
             for key,ext,hub,old in [('A','A','U+','A'),('C','C','U-','C'),
                                    ('oldU+','A','U+','U+'),('oldU-','C','U-','U-'),
                                    ('B','B0','U+','B0')]}
    rim = []
    for i in range(0, len(old_arms), 2):
        path = old_arms[i]
        active = path[int(i != 0):len(path)-int(i != len(old_arms)-2)]
        rim.extend(active)
        for z in active:
            j = min(path.index(z),len(path)-2)
            known[z] = at(['A','U+',*path[j:j+2]],z)
    desired = {frozenset((known[pole],known[hub],known[x],known[y]))
               for x,y in zip(rim,rim[1:])
               for pole,hub in [('A','oldU+'),('B','oldU+'),('B','oldU-'),('C','oldU-')]}
    active_cells = {i for i,r in enumerate(corners) if frozenset(r) in desired}
    assert len(active_cells) == len(desired) == 4*(len(rim)-1)
    j = rim.index(cut)
    tab, lib = template([rim[:j+1],rim[j:]])
    fresh = 1 + max(max(r) for r in corners)
    for z in sorted({v for r in lib for v in r} - set(known)):
        known[z] = fresh
        fresh += 1
    tri, _, keep = graft(tri,corners,active_cells,tab,[[known[z] for z in r] for r in lib])
    return tri, [r for i,r in enumerate(rows) if i in keep] + lib


def check(*, return_chart=False):
    tri, rows, arms, gs = temporal_chart((True,False,True,False,True),opposite=True,parity=1)
    for k in (1,3):
        tri,rows = switch_at(tri,rows,arms,k,marked=True)
    for k in (2,4):
        tri,rows,_ = mark_opposite(tri,rows,arms,k,shield=True)
    # Last old reserve is [s9.6,s11.1]. Its physical AC word includes BOTH
    # old consumed source positions and the intervening old cap-side direction.
    def read(station,owner):
        return ring(rail_at(tri,rows,page(rows,station,owner)),rows)
    tail = ['Hs9.6','D69','Hx10','oldV+','Hx11','D77','Hs11.1']
    def check_token_rail(station, owner):
        expected = rail_at(tri,rows,page(rows,station,owner))
        for token, native_owner in (('x10','D69'),('x11','D77')):
            assert rail_at(tri,rows,page(rows,token,native_owner)) == expected
    assert contains_interval(read('s11.1','D77'),tail)
    check_token_rail('s11.1','D77')
    split_rail(tri,rows,page(rows,'x1','D7'),page(rows,'s11.1','D77'))
    split_rail(tri,rows,page(rows,'s3.1','D22'),page(rows,'x0','D83'))
    first_closures = [closure_corridor(tri,rows,*pair)
                      for pair in [('x1','s11.1'),('s3.1','x0')]]
    assert len(first_closures[0] & first_closures[1]) == 1
    assert contains_interval(read('s11.1','D77'),tail)
    check_token_rail('s11.1','D77')
    assert not contains_interval(read('x0','D83'),tail)
    after_escape = tri.size()
    tri,rows = next_open_split(tri,rows,arms,'s9.3')
    # Two coarse arms on this child; no interior spatial mergers are needed.
    # Use the actual left vs right D sectors of H(s9.3) in succession.
    split_rail(tri,rows,page(rows,'x1','D7'),page(rows,'s9.3','D65'))
    split_rail(tri,rows,page(rows,'s9.3','D66'),page(rows,'s11.1','D77'))
    tree_edges = [closure_corridor(tri,rows,*pair) for pair in
                  [('x1','s11.1'),('s3.1','x0'),('x1','s9.3'),('s9.3','s11.1')]]
    parent, = tree_edges[0] & tree_edges[1]
    child, = tree_edges[2] & tree_edges[3]
    assert tree_edges[0] == {parent, child}
    grandchildren = [rail_at(tri,rows,page(rows,'s9.3',owner)).index() for owner in ('D65','D66')]
    sibling = rail_at(tri,rows,page(rows,'x0','D83')).index()
    assert len({parent,child,sibling,*grandchildren}) == 5
    assert tree_edges[1] == {parent,sibling}
    assert {frozenset((child, g)) for g in grandchildren} == set(tree_edges[2:])
    assert contains_interval(read('s9.3','D66'),tail)
    check_token_rail('s9.3','D66')
    assert not contains_interval(read('s9.3','D65'),tail)
    assert tri.isSphere()
    if return_chart:
        return tri,rows,tree_edges
    return dict(unmatched_even_end=gs[-1],next_last_arm_cut='s9.3',old_H_tokens=2,
                after_unmatched=after_escape,final_tetrahedra=tri.size(),
                closure_tree_edges=[sorted(edge) for edge in tree_edges])


if __name__ == '__main__':
    print(check())
