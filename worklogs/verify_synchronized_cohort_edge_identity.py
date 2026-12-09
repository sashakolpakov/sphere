"""Check actual cohort-tail equality, including early/late archive owners."""
from verify_preconverted_wall_updates import initialise, full, e, v, EN, triangle
from verify_local_archive_export import old_merge


def keep_tail(s, bin_name, live_name, key):
    wanted = {v(s.t, s.vr[bin_name]), v(s.t, s.vr[live_name])}
    matches = {}
    for emb in e(s.t, s.er['wall']).embeddings():
        tet = emb.simplex()
        a, b = emb.vertices()[2], emb.vertices()[3]
        edge = tet.edge(EN[a][b])
        if {tet.vertex(a).index(), tet.vertex(b).index()} == wanted:
            matches[edge.index()] = tet.index(), a, b
    assert len(matches) == 1
    s.er[key] = next(iter(matches.values()))


def merge_archive(s, batch):
    names = (f'Y{batch}', f'R{batch}', 'Q')
    i, corners = triangle(s.t, [v(s.t, s.vr[z]) for z in names])
    old_merge(s.t, s.t.tetrahedron(i), corners)
    assert s.t.isSphere()


def check(owner_at):
    s = initialise()
    for batch in (1, 2, 3):
        full(s, batch)
        if owner_at == batch:
            merge_archive(s, batch)
        if batch > 1:
            old = batch - 1
            assert e(s.t, s.er[f'tail_x_{old}']) == e(s.t, s.er[f'tail_y_{old}'])
        keep_tail(s, f'R{batch}', f'X{batch}', f'tail_x_{batch}')
        keep_tail(s, f'R{batch}', f'Y{batch}', f'tail_y_{batch}')
        assert e(s.t, s.er[f'tail_x_{batch}']) != e(s.t, s.er[f'tail_y_{batch}'])
    return {'owner_batch': owner_at, 'tetrahedra': s.t.size(), 'passed': True}


if __name__ == '__main__':
    for owner_at in (0, 1, 2):
        print(check(owner_at))
