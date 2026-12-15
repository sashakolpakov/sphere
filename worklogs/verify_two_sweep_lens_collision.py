"""Track six different second-sweep choices to the same 244-tetrahedron sphere."""

import json
from pathlib import Path

from verify_numbered_book_matching import R, bisect, rotation

# isort: split
from verify_arbitrary_length_pole_routes import lift_banks
from verify_folding_an_embedded_bigon import fold_bigon
from verify_synchronized_temporal_writes import edges_of, face_with_vertices

ROWS = 4
SITES = 7
FIRST = (1, 5, 2, 6)
FIXTURE = Path(__file__).with_name('fixtures') / 'two-sweep-lens-selector.json'


def vertex(table, flag):
    return table.tetrahedron(flag[0]).vertex(flag[1]).index()


def edge(table, flag):
    return table.tetrahedron(flag[0]).edge(*flag[1:])


def unique_face(table, names):
    found = []
    for face in table.triangles():
        em = face.embedding(0)
        tet, opposite = em.simplex(), em.face()
        if {tet.vertex(c).index() for c in range(4) if c != opposite} == set(names):
            found.append(face_with_vertices(tet, names, opposite=opposite))
    result, = found
    return result


def bisect_short_spoke(table, flags, axis, name):
    """Transport every marked simplex corner through this edge subdivision."""
    ends = {em.simplex().index(): (em.vertices()[0], em.vertices()[1])
            for em in axis.embeddings()}
    starts = []
    total = 0
    for i in range(table.size()):
        starts.append(total)
        total += 1 + (i in ends)
    result, midpoint = bisect(table, axis)
    assert result.size() == total
    for tag, (i, *corners) in list(flags.items()):
        assert i not in ends or not set(ends[i]).issubset(corners)
        offset = int(i in ends and ends[i][0] in corners)
        flags[tag] = [starts[i] + offset, *corners]
    germ = midpoint.embedding(0)
    flags[name] = [germ.simplex().index(), germ.vertex()]
    return result


def check_archive(table, flags, prefix, expected):
    for i, choice in enumerate(expected):
        numbers = [vertex(table, flags[f'a{i}.{j}']) for j in range(SITES)]
        assert len(set(numbers)) == SITES
        word = rotation(edge(table, flags[f'{prefix}{i}']))
        assert set(word) & set(numbers) == {numbers[choice]}


def expose_mouths(table, flags, choices):
    start = table.size()
    for i, j in enumerate(choices):
        rail = edge(table, flags[f'rail{i}'])
        w, a = (vertex(table, flags[tag]) for tag in ('w', f'a{i}.{j}'))
        word = rotation(rail)
        assert word.count(w) == word.count(a) == 1
        assert table.move02(rail, word.index(w), word.index(a))
    for i, j in enumerate(choices):
        p, q, a = (vertex(table, flags[tag]) for tag in (f'p{i}', f'p{(i+1)%ROWS}', f'a{i}.{j}'))
        cells = [table.tetrahedron(start + 2*i + bank) for bank in (0, 1)]
        flags[f'r{i}'] = [cells[0].index(), next(c for c in range(4) if cells[0].vertex(c).index() == a)]
        faces = [face_with_vertices(cell, (p, q, a))[:2] for cell in cells]
        fold_bigon(table, faces, p, q)
    for i in range(ROWS):
        tips = {vertex(table, flags[tag]) for tag in ('w', f'p{i}')}
        spoke, = (e for e in table.edges() if {e.vertex(c).index() for c in (0, 1)} == tips)
        assert spoke.degree() == 8
        table = bisect_short_spoke(table, flags, spoke, f'm{i}')
    numerical, receipt = [], []
    for i, j in enumerate(choices):
        assert vertex(table, flags[f'a{i}.{j}']) != vertex(table, flags[f'r{i}'])
        for h in (i, (i+1) % ROWS):
            numerical.append(unique_face(table, [vertex(table, flags[v]) for v in ('d', f'p{h}', f'a{i}.{j}')]))
            receipt.append(unique_face(table, [vertex(table, flags[v]) for v in ('w', f'm{h}', f'r{i}')]))
    return table, numerical, receipt


def glue_mouths(table, numerical, receipt):
    banks = [lift_banks(table, disk) for disk in (numerical, receipt)]
    for swap in (0, 1):
        result = R.Triangulation3(table)
        for disk in banks:
            for (i, cs), _ in disk:
                result.tetrahedron(i).unjoin(cs[3])
        for left, right in zip(*banks, strict=True):
            for bank in (0, 1):
                i, cs = left[bank]
                j, ds = right[bank ^ swap]
                result.tetrahedron(i).join(cs[3], result.tetrahedron(j),
                                           R.Perm4(*(ds[cs.index(h)] for h in range(4))))
        assert result.isValid() and result.isClosed() and result.isConnected()
        if result.isOrientable():
            assert result.homology().isFree(1)
            return result, [result.tetrahedron(i).vertex(cs[0]).index() for i, cs in banks[0][0]]
    raise AssertionError('Both mouth gluings reverse orientability')


def separating_faces(table, flags, choices, donors):
    """Select the two donor sectors enclosing the numerical copy of the new choice."""
    surface = []
    for i, j in enumerate(choices):
        p, q = (vertex(table, flags[f'p{h}']) for h in (i, (i+1) % ROWS))
        names = {vertex(table, flags[f'a{i}.{h}']) for h in range(SITES)}
        chosen = vertex(table, flags[f'a{i}.{j}'])
        assert chosen == vertex(table, flags[f'r{i}'])
        rail = edge(table, flags[f'rail{i}'])
        sectors = [(em.simplex().vertex(em.vertices()[2]).index(), em) for em in rail.embeddings()]
        occurrences = [h for h, (mat, _) in enumerate(sectors) if mat in donors]
        pairs = []
        for a, b in zip(occurrences, occurrences[1:] + occurrences[:1], strict=True):
            if sectors[a][0] == sectors[b][0]:
                continue
            between = [sectors[h % len(sectors)][0]
                       for h in range(a+1, b if b > a else b+len(sectors))]
            if [v for v in between if v in names] == [chosen, chosen]:
                pairs.append({sectors[t][0]: sectors[t][1] for t in (a, b)})
        match, = pairs
        for donor, ends in zip(donors, ((p, q), (q, p)), strict=True):
            emb = match[donor]
            surface.append(face_with_vertices(emb.simplex(), (donor, *ends), opposite=emb.vertices()[3]))
    counts, incidences = edges_of(table, surface)
    assert set(counts.values()) == {2} and all(len(group) == 1 for group in incidences.values())
    return surface


def cap_both_shores(table, surface):
    """Cut a two-pole sphere and fill its shores with the two poles joined to the rim."""
    banks = lift_banks(table, surface)
    for (i, cs), _ in banks:
        table.tetrahedron(i).unjoin(cs[3])
    assert table.isValid() and table.isConnected()
    assert [b.eulerChar() for b in table.boundaryComponents()] == [2, 2]
    original = table.size()
    for bank in (0, 1):
        row = [table.newTetrahedron() for _ in range(ROWS)]
        for i, tet in enumerate(row):
            tet.join(2, row[(i+1) % ROWS], R.Perm4(2, 3))
            for side in (0, 1):
                h, (d, x, y, f) = banks[2*i+side][bank]
                perm = R.Perm4(d, f, x, y) if side == 0 else R.Perm4(f, d, y, x)
                tet.join(1-side, table.tetrahedron(h), perm)
    assert table.isValid() and table.isClosed() and table.isOrientable()
    return original


def cap_and_collapse(table, flags, surface, choices):
    original = cap_both_shores(table, surface)
    live = {vertex(table, flags[f'a0.{j}']) for j in range(SITES)}
    active, = (original + bank*ROWS for bank in (0, 1)
               if live.issubset(rotation(table.tetrahedron(original + bank*ROWS).edge(2, 3))))
    assert table.collapseEdge(table.tetrahedron(active).edge(0, 1))
    for i in range(ROWS):
        flags[f'new{i}'] = [original+i, 2, 3]
    check_archive(table, flags, 'prior', FIRST)
    check_archive(table, flags, 'new', choices)
    assert table.size() == 244 and table.isSphere()
    return table


def run():
    data = json.loads(FIXTURE.read_text())
    reference = None
    reference_archives = None
    for j in (0, 2, 3, 4, 5, 6):
        choices = j, 1, 6, 2
        table = R.Triangulation3.fromIsoSig(data['isosig'])
        assert table.size() == 168 and table.isSphere()
        flags = dict(data['flags'])
        check_archive(table, flags, 'prior', FIRST)
        table, first, second = expose_mouths(table, flags, choices)
        table, donors = glue_mouths(table, first, second)
        surface = separating_faces(table, flags, choices, donors)
        table = cap_and_collapse(table, flags, surface, choices)
        archives = [flags[f'{prefix}{i}'] for prefix in ('prior', 'new') for i in range(ROWS)]
        if reference is None:
            reference = R.Triangulation3(table)
            reference_archives = [edge(reference, flag).index() for flag in archives]
        for iso in table.findAllIsomorphisms(reference):
            image = [reference.tetrahedron(iso.simpImage(t)).edge(iso.facetPerm(t)[a], iso.facetPerm(t)[b]).index()
                     for t, a, b in archives]
            if image == reference_archives:
                assert iso.apply(table) == reference
                break
        else:
            raise AssertionError('No isomorphism preserved the eight ordered archive rails')
        print(f'{choices} gives {table.size()} tetrahedra and an explicit face-pairing isomorphism.')
    return reference.isoSig()


if __name__ == '__main__':
    run()
