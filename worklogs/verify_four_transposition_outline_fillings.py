"""Check an integer sphere filling of four marked outlines of a 2413 permutation."""

from collections import Counter, defaultdict, deque
from heapq import heappop, heappush
from itertools import pairwise

from verify_crossed_ear_portal import (
    cap_word,
    carry,
    check_numerical_rail,
    incident_faces,
    prepare_ear,
    sphere_chart,
    switch_ears,
)
from verify_crossing_ear_matchings import ear
from verify_native_permutation_path_fillings import ends, face_flag
from verify_printed_pair_on_private_radial_pages import true_edges
from verify_repeated_radial_splices import R, cycle
from verify_single_cone_slit import insert_cone


def q(i):
    return f"q{i}"


def guarded_chart(width, diagonals):
    n = 12 * width
    polygon = [i for i in range(n) if i % 3 != 1]
    disk = [ear(i) for i in range(4 * width)]

    def triangulate(vertices, chords):
        for a, b in chords:
            left, right = sorted((vertices.index(a), vertices.index(b)))
            if right - left in (1, len(vertices) - 1):
                continue
            for part in (
                vertices[left : right + 1],
                vertices[right:] + vertices[: left + 1],
            ):
                triangulate(
                    part, [ch for ch in chords if ch != (a, b) and set(ch) <= set(part)]
                )
            return
        disk.extend((q(vertices[0]), q(a), q(b)) for a, b in pairwise(vertices[1:]))

    triangulate(polygon, diagonals)
    assert len(disk) == n - 2
    return sphere_chart([q(i) for i in range(n)], disk)


def front(tri, names, positions, spent):
    candidates = []
    for a, b in cycle(positions):
        roles = ("m", a, b)
        faces = incident_faces(tri, names, roles)
        if a.startswith("q") and b.startswith("q"):
            lo, hi = sorted((int(a[1:]), int(b[1:])))
            cut_ear = hi == lo + 2 and lo % 3 == 0 and lo + 1 not in spent
            opposite = names[q(lo + 1) if cut_ear else "v"]
            faces = [
                f
                for f in faces
                if any(
                    em.simplex().vertex(em.face()).index() == opposite
                    for em in tri.triangle(f).embeddings()
                )
            ]
        candidates.append(
            [face_flag(tri, f, tuple(names[k] for k in roles)) for f in faces]
        )

    def choose(i, flags, used):
        if i == len(candidates):
            return flags if ends(tri, flags[-1])[1] == ends(tri, flags[0])[0] else None
        for flag in candidates[i]:
            a, _ = ends(tri, flag)
            if a in used or (flags and ends(tri, flags[-1])[1] != a):
                continue
            answer = choose(i + 1, [*flags, flag], used | {a})
            if answer is not None:
                return answer
        return None

    flags = choose(0, [], set())
    assert flags
    polygon = [("m", k, (k + 1) % len(flags)) for k in range(len(flags))]
    out = R.Triangulation3(tri)
    insert_cone(out, polygon, flags, check_closed=False)
    return out, carry(tri, out, names)


def marked_sphere():
    lows = [3, 1, 4, 2, 6, 8, 5, 7]
    heights = [v for i, h in enumerate(lows) for v in (9 + i, h)] + [17]
    p = len(heights)
    jobs = [
        pair
        for i, h in enumerate(heights)
        for pair in ((3 * (p - 1 - i), 3 * (3 * p - h)), (3 * (p + i), 3 * (3 * p + i)))
    ]
    indices = list(range(len(lows)))
    ranked = sorted(indices, key=lambda i: jobs[4 * i + 2][1])
    diagonals = [
        (jobs[4 * k][1] + 2, jobs[4 * r + 2][1]) for k, r in zip(indices, ranked)
    ]
    tri, names = guarded_chart(p, diagonals)
    spent = set()
    for i, (x, y) in enumerate(jobs):
        if i == 0:
            positions = list(range(x + 2, y + 1))
        else:
            a, b = jobs[i - 1]
            left = range(x, a, -1) if a < x else range(x + 2, a + 2)
            right = range(b + 2, y + 1) if b < y else range(b, y + 1, -1)
            positions = [*left, *right]
        rear = ("middle", q(x + 1))
        for g in (x, y):
            names = prepare_ear(tri, names, (q(g), q(g + 1), q(g + 2)))
        tri, names = switch_ears(tri, names, q(x + 1), q(y + 1))
        names[f"h{i}"] = names["middle"]
        tri, names = front(
            tri,
            names,
            ["middle", *(q(k) for k in positions if k % 3 != 1 or k in spent)],
            spent,
        )
        if i % 2 or i // 2 == p - 1:
            tri, names = cap_word(tri, names, "t", rear)
        spent.update((x + 1, y + 1))
    for i in range(0, 2 * (p - 1), 2):
        tri, names = cap_word(tri, names, "t", (f"h{i}", q(jobs[i][0] + 1)))
    pairs = [(x + 1, y + 1) for x, y in jobs]
    check_numerical_rail(tri, names, 12 * p, pairs, pairs[-1])
    assert tri.isClosed() and tri.isValid() and tri.size() == 8538

    order = [ranked.index(i) for i in indices]
    assert order == [5, 7, 4, 6, 2, 0, 3, 1]
    outlines = []
    for a, b in enumerate(order[:4]):
        vertices = []
        for k, low in [(a, True), (b, False), (b, True), (a, False)]:
            x, y = jobs[4 * k + 2 * low]
            start, end = (x + 2, y) if low else (y + 2, x)
            vertices.extend([names[q(start)], names[q(x + 1)], names[q(end)]])
        outlines.append(vertices)
    assert len({v for w in outlines for v in w}) == 48
    return tri, outlines


def reduced_word(letters, cyclic=False):
    result = []
    for a in letters:
        if result and result[-1] == -a:
            result.pop()
        else:
            result.append(a)
    while cyclic and len(result) > 1 and result[0] == -result[-1]:
        result = result[1:-1]
    return tuple(result)


def eliminate(generators, relators, peripheral):
    words, uses, heap = {}, defaultdict(set), []
    alive = set(range(1, generators + 1))

    def update(i, letters):
        w = reduced_word(letters, cyclic=True)
        for k in set(map(abs, words.get(i, ()))):
            uses[k].discard(i)
        words[i] = w
        for k in set(map(abs, w)):
            uses[k].add(i)
        if w:
            heappush(heap, (len(w), i))

    for i, w in enumerate(relators):
        update(i, w)
    while heap:
        length, i = heappop(heap)
        w = words[i]
        if len(w) != length:
            continue
        single = [k for k, count in Counter(map(abs, w)).items() if count == 1]
        if not single:
            continue
        k = min(single, key=lambda a: len(uses[a]))
        pos = next(j for j, a in enumerate(w) if abs(a) == k)
        rest = w[pos + 1 :] + w[:pos]
        inverse = tuple(-a for a in rest[::-1])
        sub = {k: inverse, -k: rest} if w[pos] > 0 else {k: rest, -k: inverse}
        update(i, ())
        alive.remove(k)
        for j in list(uses[k]):
            update(j, (b for a in words[j] for b in sub.get(a, (a,))))
        peripheral = [
            reduced_word(b for a in u for b in sub.get(a, (a,)))
            if any(abs(a) == k for a in u)
            else u
            for u in peripheral
        ]
    idx = {v: j for j, v in enumerate(sorted(alive))}

    def encode(w):
        value = R.GroupExpression()
        for k in w:
            value.addTermLast(idx[abs(k)], 1 if k > 0 else -1)
        return value

    group = R.GroupPresentation(len(alive))
    for w in words.values():
        if w:
            group.addRelation(encode(w))
    peripheral = [encode(w) for w in peripheral]
    change = group.simplify()
    if change:
        peripheral = [change.evaluate(w) for w in peripheral]
    return group, peripheral


def exterior(tri, routes, *, edge_indices=None):
    parents = list(range(tri.size()))
    generators, orientations = {}, {}

    def root(i):
        while parents[i] != i:
            parents[i] = parents[parents[i]]
            i = parents[i]
        return i

    for face in tri.triangles():
        a, b = face.embeddings()
        u, v = root(a.simplex().index()), root(b.simplex().index())
        if u == v:
            generators[face.index()] = len(generators) + 1
        else:
            parents[u] = v
        orientations[face.index()] = (a.simplex().index(), a.face())

    def crossing(tet, side):
        face = tet.triangle(side).index()
        signed = generators.get(face)
        if signed is None:
            return []
        return [signed if orientations[face] == (tet.index(), side) else -signed]

    def meridian(edge):
        word = []
        for current, other in cycle(list(edge.embeddings())):
            tet, p, n = current.simplex(), current.vertices(), other.vertices()
            shared = [
                f
                for f in (p[2], p[3])
                if tet.adjacentTetrahedron(f).index() == other.simplex().index()
                and {tet.adjacentGluing(f)[p[k]] for k in (0, 1)} == {n[0], n[1]}
            ]
            assert shared
            word.extend(crossing(tet, shared[0] if len(shared) == 1 else p[2]))
        return word

    def corner_word(start, finish):
        pred, queue = {start: None}, deque([start])
        while finish not in pred:
            cell, v = queue.popleft()
            tet = tri.tetrahedron(cell)
            for side in range(4):
                if side == v:
                    continue
                next_flag = (
                    tet.adjacentTetrahedron(side).index(),
                    tet.adjacentGluing(side)[v],
                )
                if next_flag not in pred:
                    pred[next_flag] = ((cell, v), crossing(tet, side))
                    queue.append(next_flag)
        steps = []
        while finish != start:
            finish, step = pred[finish]
            steps.extend(step)
        return steps[::-1]

    removed, peripheral = set(), []
    for i, route in enumerate(routes):
        flags, edges = [], []
        for j, (a, b) in enumerate(cycle(route)):
            if edge_indices is None:
                (edge,) = true_edges(tri, a, b)
            else:
                edge = tri.edge(edge_indices[i][j])
                assert {edge.vertex(k).index() for k in (0, 1)} == {a, b}
            removed.add(edge.index())
            edges.append(edge)
            emb = edge.embedding(0)
            tet, p = emb.simplex(), emb.vertices()
            u, v = (p[0], p[1]) if tet.vertex(p[0]).index() == a else (p[1], p[0])
            flags.append((tet.index(), u, v))
        longitude = []
        for (cell, _, v), (other, u, _) in cycle(flags):
            longitude.extend(corner_word((cell, v), (other, u)))
        peripheral.extend([meridian(edges[0]), longitude])
    relations = [meridian(e) for e in tri.edges() if e.index() not in removed]
    return eliminate(len(generators), relations, peripheral)


def verify():
    tri, outlines = marked_sphere()
    group, periphery = exterior(tri, outlines)
    assert group.countGenerators() == 4 and group.abelianisation().rank() == 4
    meridians = periphery[::2]
    original = R.GroupPresentation(group)
    for meridian in meridians:
        original.addRelation(R.GroupExpression(meridian))
    original.simplify()
    assert original.countGenerators() == 0
    linking = [[0, -1, -2, -1], [-1, 0, -2, -2], [-2, -2, 0, -1], [-1, -2, -1, 0]]
    framing = [0, 0, 0, -1]

    def counts(w):
        coeff = [0] * 4
        for term in w.terms():
            coeff[term.generator] += term.exponent
        return coeff

    mu = [counts(w) for w in meridians]
    assert R.MatrixInt(mu).det() in (-1, 1)
    for i, longitude in enumerate(periphery[1::2]):
        discrepancy = [
            a - sum(linking[i][j] * mu[j][k] for j in range(4))
            for k, a in enumerate(counts(longitude))
        ]
        k = next(k for k, v in enumerate(mu[i]) if v)
        self_linking, remainder = divmod(discrepancy[k], mu[i][k])
        assert remainder == 0 and discrepancy == [self_linking * v for v in mu[i]]
        filled = R.GroupExpression(longitude)
        filled.addTermsLast(meridians[i].power(framing[i] - self_linking))
        group.addRelation(filled)
    group.simplify()
    assert group.countGenerators() == 0
    print(f"{tri.size()} tetrahedra, four disjoint twelve-edge outlines.")
    print("The preferred integer filling (0,0,0,-1) has trivial fundamental group.")


if __name__ == "__main__":
    verify()
