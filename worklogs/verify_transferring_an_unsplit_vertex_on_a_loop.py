"""Transport a stellar vertex across an arbitrary interval of a loop edge link."""

from argparse import ArgumentParser
from functools import partial
from itertools import combinations, product

from verify_folding_an_embedded_bigon import R, fold_bigon
from verify_printed_pair_on_private_radial_pages import local_move, true_edges


def rotation(edge):
    return [emb.simplex().vertex(emb.vertices()[2]).index() for emb in edge.embeddings()]


def cyclic(word):
    return min(tuple(order[i:] + order[:i]) for order in (word, word[::-1]) for i in range(len(word)))


def join(size):
    table = R.Triangulation3()
    tetrahedra = [table.newTetrahedron() for _ in range(size)]
    for i, tet in enumerate(tetrahedra):
        tet.join(0, tet, R.Perm4(0, 1))
        tet.join(2, tetrahedra[(i + 1) % size], R.Perm4(2, 3))
    names = {i: tet.vertex(2).index() for i, tet in enumerate(tetrahedra)}
    names['q'] = tetrahedra[0].vertex(0).index()
    return table, names


def end_faces(edge, tip):
    result = []
    for emb in edge.embeddings():
        tet, p = emb.simplex(), emb.vertices()
        if tet.vertex(p[2]).index() == tip:
            spokes = {tet.edge(p[j], p[2]).index() for j in (0, 1)}
            if len(spokes) == 2:
                result.append((tet.triangle(p[3]).index(), spokes))
    return result


def strips(table, pole, b, c, first, last):
    left, right = end_faces(first, b), end_faces(last, c)
    for middle in true_edges(table, b, c):
        fans = []
        for emb in middle.embeddings():
            tet, p = emb.simplex(), emb.vertices()
            if tet.vertex(p[2]).index() != pole:
                continue
            i, j = p[0], p[1]
            if tet.vertex(i).index() != b:
                i, j = j, i
            fans.append((tet.triangle(p[3]).index(), tet.edge(i, p[2]).index(),
                         tet.edge(j, p[2]).index()))
        for x, y in combinations(fans, 2):
            for (f, u), (g, v) in product(left, right):
                if {x[1], y[1]} == u and {x[2], y[2]} == v:
                    yield [f, x[0], y[0], g]


def transfer(size, a, b):
    assert 0 < a and a + 2 <= b and b + 2 < size
    table, names = join(size)
    tet = table.tetrahedron(b)
    names = local_move(table, names, partial(table.pachner, tet))
    payload, = set(range(table.countVertices())) - set(names.values())
    q = names['q']
    rail, = true_edges(table, q, q)
    word = rotation(rail)
    assert table.move02(rail, word.index(names[a]), word.index(names[b]))
    edge, = true_edges(table, q, names[b])
    word = rotation(edge)
    assert len(word) == 10
    first_cut = [i for i, tip in enumerate(word) if tip == q and
                 {word[i-1], word[(i+1) % len(word)]} == {names[b-1], names[a]}]

    for i in first_cut:
        cut = R.Triangulation3(table)
        assert cut.move02(cut.edge(edge.index()), i, word.index(names[b+1]))
        outer, = [e for e in true_edges(cut, q, names[b+1]) if e.degree() == 8]
        around = rotation(outer)
        for j in (j for j, tip in enumerate(around) if tip == names[b]):
            padded = R.Triangulation3(cut)
            assert padded.move02(padded.edge(outer.index()), around.index(names[b+2]), j)
            loops = true_edges(padded, q, q)
            first, = [e for e in loops if names[a+1] in rotation(e)]
            last, = [e for e in loops if names[0] in rotation(e)]
            assert first != last
            for flags in strips(padded, q, names[b], names[b+1], first, last):
                result = R.Triangulation3(padded)
                fold_bigon(result, flags, q, q)
                descendants = {}
                for tet in padded.tetrahedra():
                    new = result.tetrahedron(tet.index())
                    for k in range(4):
                        descendants.setdefault(tet.vertex(k).index(), set()).add(new.vertex(k).index())
                split = {v for v, copies in descendants.items() if len(copies) > 1}
                assert split == {names[b], names[b+1]}
                post, = descendants[payload]
                stable = {k: next(iter(descendants[names[k]])) for k in range(size)
                          if k not in (a, b, b + 1)}
                before = [stable[k] for k in range(a)]
                after = [stable[k] for k in range(a + 1, size) if k in stable]
                expected = before + [post] + after
                assert len(expected) == size - 2
                final_q, = descendants[q]
                merged, = true_edges(result, final_q, final_q)
                read = [v for v in rotation(merged) if v in set(expected)]
                if cyclic(read) != cyclic(expected):
                    continue
                for vb, vc in product(descendants[names[b]], descendants[names[b+1]]):
                    survivors = [vb if k == b else vc if k == b+1 else
                                 next(iter(descendants[names[k]])) for k in range(size)]
                    if all(true_edges(result, v, survivors[(k+1) % size])
                           for k, v in enumerate(survivors)):
                        assert result.size() == size + 21 and result.isSphere()
                        return result.size(), bool(true_edges(result, post, vb) or
                                                   true_edges(result, post, vc))
    raise AssertionError("The marked transfer was not realized")


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('parameters', type=int, nargs='*', help='one triple of size, destination, source')
    args = parser.parse_args()
    if args.parameters and len(args.parameters) != 3:
        parser.error('give exactly three parameters')
    examples = [args.parameters] if args.parameters else [(7, 1, 4), (10, 2, 7), (32, 15, 28)]
    for size, destination, source in examples:
        count, adjacent = transfer(size, destination, source)
        print(f'{size} stations, slot {source} to {destination}, {count} tetrahedra, '
              f'payload adjacent to an identified source guard = {adjacent}')
