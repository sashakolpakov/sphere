"""Merge a fresh numerical station with any occurrence of a named class."""

from collections import defaultdict, deque
from itertools import permutations

from verify_arbitrary_length_pole_routes import lift_banks
from verify_filtered_lookup_run_repairs import seed
from verify_independent_book_page_cuts import FaceTable
from verify_mirrored_ear_unlink import true_edges
from verify_native_permutation_path_fillings import ends, reverse
from verify_repeated_radial_splices import R, link_data
from verify_single_cone_slit import insert_cone


def start(count):
    tri, refs, labels = seed(2 * count)
    table = FaceTable(tri, refs)
    sites = []
    for tip, guard in zip(labels[::2], labels[1::2], strict=True):
        for tetra in tri.tetrahedra():
            names = [table.names[tetra.vertex(c).index()] for c in range(4)]
            if set(names) == {0, 1, tip, guard}:
                sites.append(
                    (tetra.index(), tuple(names.index(z) for z in (0, 1, tip, guard)))
                )
                break
        else:
            raise AssertionError("Missing original guarded station")
    for tetra in tri.tetrahedra():
        names = [table.names[tetra.vertex(c).index()] for c in range(4)]
        wanted = (2, 3, labels[0], labels[1])
        if set(names) == set(wanted):
            register = tetra.index(), tuple(names.index(z) for z in wanted)
            break
    else:
        raise AssertionError("Missing numerical flag")
    return tri, sites, register


def station(tri, mark):
    index, (q, _, a, i) = mark
    t = tri.tetrahedron(index)
    return t.vertex(a).index(), t.edge(q, a).index(), t.triangle(i).index()


def old_path(tri, mark, targets):
    ti, (qc, gc, _, _) = mark
    tetra = tri.tetrahedron(ti)
    pole = tetra.vertex(qc).index()
    g_dir = tetra.edge(qc, gc).index()
    source = station(tri, mark)[1]
    link, inc, _ = link_data(tri, pole)
    graph = defaultdict(list)
    for e in link.edges():
        em = e.embedding(0)
        i = em.simplex().index()
        p = inc.facetPerm(i)
        corners = [p[em.vertices()[j]] for j in range(3)]
        flag = (inc.simpImage(i), corners[2], (p[3], *corners[:2]))
        a, b = ends(tri, flag)
        if g_dir not in (a, b) and a != b:
            graph[a].append((b, flag))
            graph[b].append((a, reverse(flag)))
    targets_by_direction = {station(tri, t)[1]: t for t in targets}
    seen = {source: None}
    queue = deque([source])
    while queue:
        v = queue.popleft()
        if v in targets_by_direction:
            target = targets_by_direction[v]
            steps = []
            while v != source:
                v, flag = seen[v]
                steps.append(flag)
            return target, steps[::-1]
        for other, flag in graph[v]:
            if other not in seen:
                seen[other] = v, flag
                queue.append(other)
    raise AssertionError("Disconnected punctured sphere link")


def add_pocket(tri, mark):
    i, (q, g, a, guard) = mark
    first = i, guard, (q, g, a)
    second = i, g, (q, a, guard)
    n, _ = insert_cone(
        tri, [("q", "g", "a"), ("q", "a", "i")], [first, second], check_closed=False
    )
    return [tri.tetrahedron(n + j).triangle(0).index() for j in range(2)]


def switch(tri, mark, faces):
    t, (q, g, _, _) = mark
    tetra = tri.tetrahedron(t)
    q_name = tetra.vertex(q).index()
    rail = tetra.edge(q, g)
    shores = []
    for em in rail.embeddings():
        tet = em.simplex()
        p = [em.vertices()[j] for j in range(4)]
        face = tet.triangle(p[3]).index()
        if face not in faces:
            continue
        if tet.vertex(p[0]).index() != q_name:
            p[0], p[1] = p[1], p[0]
        other = tet.adjacentTetrahedron(p[3])
        gluing = tet.adjacentGluing(p[3])
        shores.append(((tet.index(), p), (other.index(), [gluing[v] for v in p])))
    assert len(shores) == 3
    for step in (1, 2):
        out = R.Triangulation3(tri)
        for (i, p), _ in shores:
            out.tetrahedron(i).unjoin(p[3])
        for i, (left, _) in enumerate(shores):
            _, right = shores[(i + step) % 3]
            f, p = left
            h, s = right
            out.tetrahedron(f).join(
                p[3], out.tetrahedron(h), R.Perm4(*(s[p.index(j)] for j in range(4)))
            )
        new = out.tetrahedron(t)
        if new.edge(q, g).degree() != rail.degree():
            continue
        assert out.isValid() and out.isOrientable() and out.isConnected()
        assert new.vertex(q).linkEulerChar() == tetra.vertex(q).linkEulerChar() - 2
        assert sum(v.linkEulerChar() != 2 for v in out.vertices()) == 1
        return out
    raise AssertionError("No three-cycle retained the entire axis")


def fill_cycle(tri, path):
    """Compress using two fan disks, keeping even parallel boundary edges distinct."""
    banks = lift_banks(tri, path)
    for (tetra, corners), _ in banks:
        tri.tetrahedron(tetra).unjoin(corners[3])
    layers = [[tri.newTetrahedron() for _ in path] for _ in range(2)]
    for side, layer in enumerate(layers):
        for j, tetra in enumerate(layer):
            tetra.join(1, layer[(j + 1) % len(layer)], R.Perm4(1, 2))
            exterior, corners = banks[j][side]
            tetra.join(3, tri.tetrahedron(exterior), R.Perm4(*corners))
    for left, right in zip(*layers, strict=True):
        left.join(0, right, R.Perm4())
    assert tri.isValid() and tri.isOrientable()


def write(tri, source, targets):
    target, path = old_path(tri, source, targets)
    size = tri.size()
    old_length = len(path)
    faces = add_pocket(tri, source)
    faces.append(station(tri, target)[2])
    out = switch(tri, source, faces)
    assert station(out, source)[0] == station(out, target)[0]
    assert all(
        ends(out, f)[1] == ends(out, path[(j + 1) % len(path)])[0]
        for j, f in enumerate(path)
    )
    fill_cycle(out, path)
    assert out.size() == size + 4 + 2 * old_length
    simplified = R.Triangulation3(out)
    simplified.simplify()
    assert simplified.isSphere()
    return out, old_length


def data_circle(tri, flag):
    index, (w, x, a, b) = flag
    tetra = tri.tetrahedron(index)
    circle = []
    for _ in range(tetra.edge(w, x).degree()):
        circle.append(tetra.vertex(a).index())
        gluing = tetra.adjacentGluing(a)
        tetra = tetra.adjacentTetrahedron(a)
        w, x, a, b = [gluing[c] for c in (w, x, b, a)]
    assert (tetra.index(), (w, x, a, b)) == flag
    return circle[::2]


def replay(alphabet, word, order):
    tri, sites, register = start(alphabet + len(word))
    assert data_circle(tri, register) == [station(tri, s)[0] for s in sites]
    available = {letter: [sites[letter]] for letter in range(alphabet)}
    costs = []
    for j in order:
        letter = word[j]
        mark = sites[alphabet + j]
        tri, length = write(tri, mark, available[letter])
        costs.append(length)
        available[letter].append(mark)
        i, (q, g, _, _) = sites[0]
        tet = tri.tetrahedron(i)
        assert len(true_edges(tri, tet.vertex(q).index(), tet.vertex(g).index())) == 1
    signature, mapping = tri.isoSigDetail()
    copy = R.Triangulation3.fromIsoSig(signature)
    tetra, corners = register
    flag = mapping.simpImage(tetra), tuple(mapping.facetPerm(tetra)[c] for c in corners)
    positional = data_circle(copy, flag)
    reference = {m: i for i, m in enumerate(positional[:alphabet])}
    assert len(reference) == alphabet
    assert [reference[m] for m in positional[alphabet:]] == list(word)
    return tri.size(), costs


def check_shared_star():
    """Four source leaves share one five-spoke tree for their longitudinal fillings."""
    tri, sites, register = start(7)
    target = sites[0]
    source_ids = (1, 3, 4, 6)
    index, (qc, _, _, _) = target
    reg_index, (_, xc, _, _) = register
    outside = tri.tetrahedron(reg_index).vertex(xc).index()
    tags = {}
    for j in (0, *source_ids):
        tip = station(tri, sites[j])[0]
        (spoke,) = true_edges(tri, outside, tip)
        emb = spoke.embedding(0)
        tags[j] = emb.simplex().index(), emb.vertices()[0], emb.vertices()[1]

    initial = tri.size()
    for j in reversed(source_ids):
        faces = add_pocket(tri, sites[j])
        faces.append(station(tri, target)[2])
        tri = switch(tri, sites[j], faces)

    previous = 0
    for j in source_ids:
        q = tri.tetrahedron(index).vertex(qc).index()
        x = tri.tetrahedron(reg_index).vertex(xc).index()
        choices = []
        for number in (previous, j):
            it, a, b = tags[number]
            edge = tri.tetrahedron(it).edge(a, b)
            bank = {}
            for emb in edge.embeddings():
                tet, corners = emb.simplex(), emb.vertices()
                for i in (2, 3):
                    if tet.vertex(corners[i]).index() != q:
                        continue
                    u, v = corners[0], corners[1]
                    if tet.vertex(u).index() != x:
                        u, v = v, u
                    flag = tet.index(), corners[5 - i], (corners[i], u, v)
                    bank[ends(tri, flag)] = flag
            choices.append(bank)
        first, second = choices
        (directions,) = first.keys() & second.keys()
        fill_cycle(tri, [first[directions], reverse(second[directions])])
        previous = j

    assert tri.size() == initial + 8 * len(source_ids)
    assert tri.isSphere()
    circle = data_circle(tri, register)
    assert [i for i, z in enumerate(circle) if z == circle[0]] == [0, *source_ids]
    return tri.size()


if __name__ == "__main__":
    word = (1, 0, 2, 0, 1, 2)
    for order in (range(6), (5, 2, 0, 4, 3, 1)):
        print("three-letter word", word, "order", list(order), replay(3, word, order))
    for order in permutations(range(3)):
        replay(2, (1, 0, 1), order)
    print("verified all six orders for the short word")
    print("four simultaneous identifications on a five-spoke tree", check_shared_star())
