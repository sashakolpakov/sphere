"""Check native two-tetrahedron diagonal insertion on both banks of a fan."""
from itertools import combinations

import regina as R

from iterated_owner_resets import Carrier, advance
from verify_swapped_fan_chunks import unique_minimum


def stage_archive(carrier):
    tri = carrier.tri
    pole = carrier.v[0].vertex(carrier.v[1]).index()
    table, protected = {}, set()
    for tet in tri.tetrahedra():
        desc = tet.description().split('|')
        if desc[0] != 'chord-stage':
            continue
        red = tuple(k for k in range(4) if tet.vertex(k).index() == pole)
        blue = tuple(k for k in range(4) if k not in red)
        assert len(red) == len(blue) == 2 and tet.vertex(blue[0]) != tet.vertex(blue[1])
        table[tet.index()] = int(desc[1]), red, blue
        if desc[-1] == 'protected':
            protected.add(tet.index())
    # Around either daughter of a split core, all sampling labels still agree.
    for i, (stage, _, blue) in table.items():
        for f in blue:
            mate = tri.tetrahedron(i).adjacentTetrahedron(f).index()
            assert table[mate][0] == stage

    active = set(table) - protected
    seen = set()
    for i in sorted(active):
        first = tri.tetrahedron(i)
        for f in table[i][1]:
            if i in seen or first.adjacentTetrahedron(f).index() in active:
                continue
            cells = []
            tet, incoming = first, f
            while tet.index() in active:
                idx = tet.index()
                assert idx not in seen
                seen.add(idx)
                cells.append((idx, incoming))
                outgoing = next(k for k in table[idx][1] if k != incoming)
                incoming = tet.adjacentGluing(outgoing)[outgoing]
                tet = tet.adjacentTetrahedron(outgoing)
            unique_minimum([table[idx][0] for idx, _ in cells])
            for end in table[i][2]:
                u = first.vertex(end).index()
                radial = []
                for idx, incoming in cells:
                    tet = tri.tetrahedron(idx)
                    corner = next(k for k in table[idx][2] if tet.vertex(k).index() == u)
                    outgoing = next(k for k in table[idx][1] if k != incoming)
                    directions = [tet.edge(R.Edge3.edgeNumber[k][corner]).index()
                                  for k in (outgoing, incoming)]
                    if radial:
                        assert radial[-1] == directions[0]
                    else:
                        radial.append(directions[0])
                    radial.append(directions[1])
                assert len(set(radial)) == len(radial)
    assert seen == active


def mark_new_row(carrier, stage):
    for tet in carrier.tri.tetrahedra():
        if tet.description() == 'fill-fan':
            tet.setDescription(f'chord-stage|{stage}')


def check_chords():
    carrier = Carrier.initial(12)
    for stage, pair in enumerate([(0, 8), (2, 10)]):
        carrier, faces = advance(carrier, *pair)
        mark_new_row(carrier, stage)

    tri = carrier.tri
    size = tri.size()
    num = R.Edge3.edgeNumber
    core = tri.tetrahedron(size - len(faces)).edge(num[0][1])
    ports = [(e.simplex().index(), e.vertices()[2]) for e in core.embeddings()]
    checks = 0
    for i, j in combinations(range(len(ports)), 2):
        tips = [ports[index] for index in (i, j)]
        if len({tri.tetrahedron(t).vertex(q).index() for t, q in tips}) != 2:
            continue
        out = R.Triangulation3(tri)
        assert out.zeroTwoMove(out.edge(core.index()), i, j)
        assert out.size() == size + 2
        new = carrier.transport(out, lambda tet: out.tetrahedron(tet.index()))
        pole = new.v[0].vertex(new.v[1]).index()

        # Old corners 0,1 are consistent physical ends of the same loop.
        tips = [(out.tetrahedron(t), q) for t, q in tips]
        names = {old.vertex(q).index() for old, q in tips}
        expected = {frozenset(old.edge(num[end][q]).index() for old, q in tips)
                    for end in (0, 1)}
        cores, chords, new_faces, ends = set(), set(), set(), set()
        for idx in (size, size + 1):
            tet = out.tetrahedron(idx)
            tet.setDescription('chord-stage|1' + ('|protected' if idx == size else ''))
            red = [q for q in range(4) if tet.vertex(q).index() == pole]
            blue = [q for q in range(4) if q not in red]
            assert len(red) == len(blue) == 2
            assert {tet.vertex(q).index() for q in blue} == names
            cores.add(tet.edge(num[red[0]][red[1]]).index())
            xy = tet.edge(num[blue[0]][blue[1]])
            assert xy.degree() == 2
            chords.add(xy.index())
            for end in red:
                new_faces.add(tet.triangle(next(q for q in red if q != end)).index())
                ends.add(frozenset(tet.edge(num[end][q]).index() for q in blue))
        assert (len(cores), len(chords), len(new_faces)) == (2, 1, 2)
        assert ends == expected
        assert sorted(out.edge(e).degree() for e in cores) == sorted([
            j - i + 1, len(ports) - (j - i) + 1])
        new.audit()
        stage_archive(new)
        later, _ = advance(new, 1, 6)
        mark_new_row(later, 2)
        stage_archive(later)
        checks += 1
    return checks


if __name__ == '__main__':
    print(f'Verified {check_chords()} native two-bank chord insertions.')
