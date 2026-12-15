"""Replay two further four-row writes with the same four registered numerical paths."""

import json
from itertools import pairwise
from pathlib import Path

from verify_two_sweep_lens_collision import (
    ROWS,
    R,
    cap_both_shores,
    edge,
    edges_of,
    expose_mouths,
    glue_mouths,
    rotation,
    vertex,
)

# isort: split
from verify_single_cone_slit import insert_cone

FIXTURE = Path(__file__).with_name('fixtures') / 'registered-numerical-path-sweeps.json'


def face_materials(table, face):
    tetrahedron, opposite, corners = face
    assert sorted([opposite, *corners]) == list(range(4))
    return tuple(table.tetrahedron(tetrahedron).vertex(c).index() for c in corners)


def numerical_paths(table, flags, sites):
    rows = [[vertex(table, flags[f'a{i}.{j}']) for j in range(sites)] for i in range(ROWS)]
    assert len({a for row in rows for a in row}) == ROWS * sites
    edges = {frozenset(e.vertex(c).index() for c in (0, 1)) for e in table.edges()}
    for row in rows:
        assert all(frozenset(pair) in edges for pair in pairwise(row))
    return rows


def check_archive(table, flags, rows, choices):
    for s, job in enumerate(choices):
        for i, j in enumerate(job):
            rail = edge(table, flags[f'archive{s}.{i}'])
            assert set(rotation(rail)).intersection(rows[i]) == {rows[i][j]}


def check_surface(table, surface):
    materials = [face_materials(table, f) for f in surface]
    plus, minus = materials[0][0], materials[1][0]
    rim = [materials[2*i][1] for i in range(ROWS)]
    assert len({plus, minus, *rim}) == ROWS + 2
    for i, p in enumerate(rim):
        q = rim[(i+1) % ROWS]
        assert materials[2*i:2*i+2] == [(plus, p, q), (minus, q, p)]
    counts, incidence = edges_of(table, surface)
    assert set(counts.values()) == {2}
    assert all(len(group) == 1 for group in incidence.values())


def check_split_ranges(table, rows, poles, daughters, previous):
    """Read all donor-to-station triangles at both ends of each active row."""
    triangles = {frozenset(f.vertex(c).index() for c in range(3)) for f in table.triangles()}
    assert len(daughters) == 2
    by_donor = []
    for donor in daughters:
        domain = []
        for i, row in enumerate(rows):
            ends = (poles[i], poles[(i+1) % ROWS])
            domain.append(tuple(j for j, a in enumerate(row)
                                if all(frozenset((donor, p, a)) in triangles for p in ends)))
        by_donor.append(tuple(domain))
    lower = tuple(tuple(range(j+1)) for j in previous)
    upper = tuple(tuple(range(j, len(row))) for j, row in zip(previous, rows, strict=True))
    assert set(by_donor) == {lower, upper}


def run():
    data = json.loads(FIXTURE.read_text())
    table = R.Triangulation3.tightDecoding(data['encoding'])
    assert table.size() == data['size'] and table.isSphere()
    assert data['rows'] == ROWS
    sites = data['sites']
    flags = {f'a{i}.{j}': flag for i, row in enumerate(data['stations']) for j, flag in enumerate(row)}
    flags.update({f'archive0.{i}': f for i, f in enumerate(data['first_archive'])})
    jobs = [data['first']]
    check_archive(table, flags, numerical_paths(table, flags, sites), jobs)

    for stage in data['sweeps']:
        fan = stage['clock_fan']
        choices = stage['choices']
        rows = numerical_paths(table, flags, sites)
        for i, f in enumerate(stage['rails']):
            flags[f'rail{i}'] = f
            assert set(rows[i]).issubset(rotation(edge(table, f)))
        clock = face_materials(table, fan[0])[0]
        old_clock = [(t.index(), c) for t in table.tetrahedra() for c in range(4)
                     if t.vertex(c).index() == clock]
        poles = [face_materials(table, f)[1] for f in fan]
        assert len(set(poles)) == ROWS
        for i, f in enumerate(fan):
            assert face_materials(table, f) == (clock, poles[i], poles[(i+1) % ROWS])
            assert edge(table, stage['rails'][i]) == table.tetrahedron(f[0]).edge(*f[2][1:])

        facets = stage['station_facets']
        for i, f in enumerate(facets):
            _, p, a = face_materials(table, f)
            assert (p, a) == (poles[i], rows[i][choices[i]])
            flags[f'p{i}'] = (f[0], f[2][1])
        flags['d'] = (facets[0][0], facets[0][2][0])
        polygon = [('center', i, (i+1) % ROWS) for i in range(ROWS)]
        flags['w'] = insert_cone(table, polygon, fan)
        donor = vertex(table, flags['d'])
        assert all(face_materials(table, f)[0] == donor for f in facets)
        if len(jobs) == 1:
            check_split_ranges(table, numerical_paths(table, flags, sites),
                               [vertex(table, flags[f'p{i}']) for i in range(ROWS)],
                               {vertex(table, f) for f in old_clock}, jobs[-1])

        table, numerical, receipt = expose_mouths(table, flags, choices)
        table, _ = glue_mouths(table, numerical, receipt)
        check_surface(table, stage['surface'])
        original = cap_both_shores(table, stage['surface'])
        assert table.isSphere()
        active = original + ROWS * stage['active_bank']
        rows = numerical_paths(table, flags, sites)
        for i, row in enumerate(rows):
            assert set(row).issubset(rotation(table.tetrahedron(active+i).edge(2, 3)))
        assert table.collapseEdge(table.tetrahedron(active).edge(0, 1))
        assert table.size() == stage['size'] and table.isSphere()
        for i in range(ROWS):
            flags[f'archive{len(jobs)}.{i}'] = (original+i, 2, 3)
        jobs.append(choices)
        check_archive(table, flags, numerical_paths(table, flags, sites), jobs)
        print(f'{len(jobs)} jobs, {table.size()} tetrahedra, {ROWS} ordered paths and {ROWS*len(jobs)} readable records.')


if __name__ == '__main__':
    run()
