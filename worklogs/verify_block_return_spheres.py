"""Block-return and sentinel regression; no triangulation recognition.

The abstract tests compare actual positive row words after the baseline prefix
substitution with first-return words.  For local tree-test sectors certified
trivial, rational elimination checks the remaining rank h-c.  Independent
incidence and suffix matrices check q-kappa and mu=h-c-q+kappa.

Literal circle tests use two-station blocks with one transposition probe each,
plus q-1 nested fixed sentinel stations.  They call the actual sparse packet
constructor and check both conjugate partitions and the omitted-arrow lens
intersection values.  These finite checks do not recognize any 3-manifold.

Run: python3 -B worklogs/verify_block_return_spheres.py
"""

import argparse
from collections import Counter
from itertools import permutations, product

from verify_sparse_return_packets import (
    A, B, binary_rank, cycles, inverse, labelled_trees, noncrossing, packet_case,
    rational_rank,
)


def reduce_word(word):
    stack = []
    for x in word:
        if stack and stack[-1] == -x:
            stack.pop()
        else:
            stack.append(x)
    return tuple(stack)


def cyclic_word(word):
    word = reduce_word(word)
    while len(word) > 1 and word[0] == -word[-1]:
        word = word[1:-1]
    return min((word[i:] + word[:i] for i in range(len(word))), default=())


def first_return(p, kept):
    out = {}
    for i in kept:
        j = p[i]
        while j not in kept:
            j = p[j]
        out[i] = j
    return out


def compositions(m):
    for mask in range(1 << (m - 1)):
        blocks, start = [], 0
        for i in range(m):
            if i == m - 1 or mask & (1 << i):
                blocks.append(tuple(range(start, i + 1)))
                start = i + 1
        yield tuple(blocks)


def matrix_rank(rows, width):
    words = [tuple((j + 1) * (1 if value > 0 else -1)
                   for j, value in enumerate(row) for _ in range(abs(value)))
             for row in rows]
    return rational_rank(words, width)


def projection_check(lam, block, omega):
    """Keep the global prefix roots: do not incorrectly reroot local cycles."""
    roots = {min(c) for c in cycles(lam)}

    def word_at(i, end):
        return tuple(x for x in (-(i + 1), end + 1) if abs(x) - 1 not in roots)

    oi = inverse(omega)
    theta = {i: oi[lam[i]] for i in lam}
    raw = Counter()
    for c in cycles(theta):
        word = cyclic_word(tuple(x for i in c for x in word_at(i, lam[i])))
        if word:
            raw[word] += 1
    ret = first_return(lam, set(block))
    projected = Counter()
    for c in cycles({i: oi[ret[i]] for i in block}):
        word = cyclic_word(tuple(x for i in c for x in word_at(i, ret[i])))
        if word:
            projected[word] += 1
    assert raw == projected


def block_data(lam, blocks):
    cs = cycles(lam)
    which_c = {i: j for j, c in enumerate(cs) for i in c}
    which_b = {i: j for j, b in enumerate(blocks) for i in b}
    cells = sorted({(which_c[i], which_b[i]) for i in lam})
    c, q, h = len(cs), len(blocks), len(cells)
    adjacency = [set() for _ in range(c + q)]
    for a, b in cells:
        adjacency[a].add(c + b)
        adjacency[c + b].add(a)
    unseen, kappa = set(range(c + q)), 0
    while unseen:
        todo = [unseen.pop()]
        kappa += 1
        while todo:
            for y in adjacency[todo.pop()]:
                if y in unseen:
                    unseen.remove(y)
                    todo.append(y)
    root_block = [which_b[min(cycle)] for cycle in cs]
    columns = [(a, b) for a, b in cells if b != root_block[a]]
    assert len(columns) == h - c
    suffix = [[int(root_block[a] > cut) - int(b > cut)
               for a, b in columns] for cut in range(q - 1)]
    assert matrix_rank(suffix, h - c) == q - kappa
    masks = [sum((value % 2) << j for j, value in enumerate(row)) for row in suffix]
    assert binary_rank(masks) == q - kappa
    mu = h - c - q + kappa
    assert mu >= 0
    return h, c, q, kappa, mu, which_b, cs, columns, suffix


def abstract_checks(max_m):
    projections = sectors = incidence = 0
    mu_profile = Counter()
    for m in range(1, max_m + 1):
        for lam_tuple in permutations(range(m)):
            lam = dict(enumerate(lam_tuple))
            for blocks in compositions(m):
                h, c, _, _, mu, *_ = block_data(lam, blocks)
                incidence += 1
                mu_profile[mu] += 1
                probes, local_trivial = [], True
                for block in blocks:
                    # Every permutation supported in one block tests the word identity.
                    for targets in permutations(block):
                        omega = dict(enumerate(range(m)))
                        omega.update(zip(block, targets))
                        projection_check(lam, block, omega)
                        projections += 1
                    # A fixed path tree in this block supplies a group certificate
                    # exactly when each first-return cycle is an interval in the path.
                    ret = first_return(lam, set(block))
                    local_trivial &= all(max(cc) - min(cc) + 1 == len(cc)
                                         for cc in cycles(ret))
                    for u, v in zip(block, block[1:]):
                        omega = list(range(m))
                        omega[u], omega[v] = v, u
                        probes.append(omega)
                if local_trivial:
                    # Read the native rewritten arrow-cycle words, independently of
                    # the first-return and incidence calculations above.
                    raw, _ = packet_case(lam_tuple, probes)
                    assert m - rational_rank(raw, m) == h - c
                    sectors += 1
    return projections, sectors, incidence, dict(sorted(mu_profile.items()))


def grouped_pair_circle(q):
    """An explicit dense planar chart, not a hypothesized arbitrary chart."""
    real, sentinels, k = 2 * q, q - 1, q
    probes = []
    for j in range(q):
        p = list(range(real + sentinels))
        p[2 * j], p[2 * j + 1] = 2 * j + 1, 2 * j
        probes.append(p)
    intervals = []
    for block in range(q):
        local_row = block + 1
        # Identity slots after the local row wrap to the front of each star.
        order = (*range(local_row + 1, k + 1), A, B, *range(local_row + 1))
        intervals.append(tuple((0, i, j) for i in (2 * block, 2 * block + 1)
                               for j in order))
    circle = []
    for j, interval in enumerate(intervals):
        circle.extend(interval)
        if j < q - 1:
            circle.append((0, real + j, A))
    for j in reversed(range(q - 1)):
        circle.extend((0, real + j, key) for key in (B, *range(k + 1)))
    return tuple(circle), probes


def native_lens_checks(max_q):
    checked = 0
    for q in range(1, max_q + 1):
        real, total = 2 * q, 3 * q - 1
        circle, probes = grouped_pair_circle(q)
        blocks = tuple((2 * j, 2 * j + 1) for j in range(q))
        for real_lam in permutations(range(real)):
            lam_tuple = real_lam + tuple(range(real, total))
            details = {}
            raw, old_nc = packet_case(lam_tuple, probes, circle, details)
            assert old_nc
            assert noncrossing(details["p"], details["circle"])
            assert noncrossing(details["a"], details["circle"])
            lam = dict(enumerate(real_lam))
            h, c, _, kappa, mu, block, cs, columns, expected = block_data(lam, blocks)
            assert total - rational_rank(raw, total) == h - c
            pos = {x: j for j, x in enumerate(details["circle"])}
            si = inverse(details["sigma"])
            actual_rows = []
            for cut in range(q - 1):
                sentinel = real + cut
                lo, hi = pos[0, sentinel, A], pos[0, sentinel, B]
                assert lo < hi
                assert pos[1, sentinel, B] == pos[1, sentinel, A] + 1
                # Every deleted sentinel probe slot was fixed.  The actual two
                # old/new sentinel stars each retain precisely a,b,0.
                assert {x[2] for x in details["sigma"] if x[:2] == (0, sentinel)} == {A, B, 0}
                delta = {}
                for j in range(total):
                    target = (1, j, 0)
                    source = si[target]
                    value = int(lo < pos[source] < hi) - int(lo < pos[target] < hi)
                    delta[j] = value
                    want = int(block[j] > cut) - int(block[lam[j]] > cut) if j < real else 0
                    assert value == want
                potentials = {}
                for cc in cs:
                    root = min(cc)
                    potentials[root] = 0
                    i = root
                    while lam[i] != root:
                        potentials[lam[i]] = potentials[i] + delta[i]
                        i = lam[i]
                    assert potentials[i] + delta[i] == 0
                    assert all(potentials[j] == int(block[root] > cut) - int(block[j] > cut)
                               for j in cc)
                actual_rows.append([potentials[next(i for i in cs[a] if block[i] == b)]
                                    for a, b in columns])
            assert actual_rows == expected
            assert matrix_rank(actual_rows, h - c) == q - kappa
            assert h - c - matrix_rank(actual_rows, h - c) == mu
            checked += 1
    return checked


def unoriented_word(word):
    return min(cyclic_word(word), cyclic_word(tuple(-x for x in reversed(word))))


def graph_ports(vertices, edges):
    ports = [[] for _ in range(vertices)]
    for e, (u, v) in enumerate(edges):
        assert u != v
        ports[u].append(2 * e)
        ports[v].append(2 * e + 1)
    assert all(ports)
    return ports


def partial_matchings(items):
    if not items:
        yield ()
        return
    x, *rest = items
    for tail in partial_matchings(rest):
        yield tail
    for j, y in enumerate(rest):
        for tail in partial_matchings(rest[:j] + rest[j + 1:]):
            yield ((x, y),) + tail


def graph_row(vertices, edges, turns):
    """Compare permutation cycles with a direct turn-by-turn graph walk."""
    ports = graph_ports(vertices, edges)
    owner = {h: v for v, pp in enumerate(ports) for h in pp}
    omega = dict(enumerate(range(2 * len(edges))))
    used = set()
    for a, b in turns:
        assert owner[a] == owner[b] and a != b and a not in used and b not in used
        omega[a], omega[b] = b, a
        used.update((a, b))
    theta = {h: omega[h ^ 1] for h in omega}
    sign = lambda h: (h // 2 + 1) * (1 if h % 2 == 0 else -1)
    raw_cycles = cycles(theta)
    raw_words = [tuple(sign(h) for h in cc) for cc in raw_cycles]
    unseen, paths, closed = set(omega), 0, 0
    while unseen:
        todo, comp = [min(unseen)], set()
        while todo:
            h = todo.pop()
            if h in comp:
                continue
            comp.add(h)
            todo.extend((h ^ 1, omega[h]))
        unseen -= comp
        ends = sorted(h for h in comp if omega[h] == h)
        member_words = [raw_words[i] for i, cc in enumerate(raw_cycles) if cc[0] in comp]
        if ends:
            assert len(ends) == 2 and len(member_words) == 1
            assert not reduce_word(member_words[0])
            paths += 1
        else:
            start, h, traced = min(comp), min(comp), []
            while True:
                traced.append(sign(h))
                arrival = h ^ 1
                h = omega[arrival]
                if h == start:
                    break
                assert len(traced) <= len(comp) // 2
            assert len(traced) == len(comp) // 2
            assert len(member_words) == 2
            forward = cyclic_word(tuple(traced))
            backward = cyclic_word(tuple(-x for x in reversed(traced)))
            assert Counter(map(cyclic_word, member_words)) == Counter((forward, backward))
            closed += 1
    return raw_words, paths, closed


def incidence_rows(vertices, edges):
    rows = [[int(u > cut) - int(v > cut) for u, v in edges]
            for cut in range(vertices - 1)]
    assert matrix_rank(rows, len(edges)) == vertices - 1
    return rows


def cone_tree_tests():
    tested = 0
    for n in range(1, 6):
        for tree in labelled_trees(n):
            # Apex 0; all radial edges precede the base tree edges.
            edges = [(0, i + 1) for i in range(n)]
            edges += [(u + 1, v + 1) for u, v in tree]
            ports = graph_ports(n + 1, edges)
            endpoint = {(v, e): h for v, pp in enumerate(ports) for h in pp for e in [h // 2]}
            raw, probes = [], []
            for j, (u, v) in enumerate(tree):
                e = n + j
                turns = ((endpoint[0, u], endpoint[0, v]),
                         (endpoint[u + 1, u], endpoint[u + 1, e]),
                         (endpoint[v + 1, v], endpoint[v + 1, e]))
                words, _, closed = graph_row(n + 1, edges, turns)
                assert closed == 1
                raw.extend(words)
                probes.append(turns)
                core = [word for word in words if cyclic_word(word)]
                assert len(core) == 2
                assert all(sum(abs(x) == e + 1 for x in word) == 1 for word in core)
            # Literal elimination: base edge uv = radial(u)^-1 radial(v).
            substitution = {i + 1: (i + 1,) for i in range(n)}
            substitution.update({n + j + 1: (-(u + 1), v + 1)
                                 for j, (u, v) in enumerate(tree)})
            for word in raw:
                expanded = []
                for x in word:
                    image = substitution[abs(x)]
                    expanded.extend(image if x > 0 else tuple(-y for y in reversed(image)))
                assert not cyclic_word(tuple(expanded))
            assert len(edges) - rational_rank(raw, len(edges)) == n
            assert rational_rank(raw + [(i + 1,) for i in range(n)], len(edges)) == len(edges)
            inc = incidence_rows(n + 1, edges)
            assert matrix_rank([row[:n] for row in inc], n) == n
            for row in inc:
                assert all(sum(row[abs(x) - 1] * (1 if x > 0 else -1) for x in word) == 0
                           for word in raw)
            # At every vertex, the probe turns form exactly a tree on its ports:
            # T at the apex, a star at each base vertex.  Check the actual row
            # variation as well, with identity before/after the local sequence.
            for pp in ports:
                active = set(pp)
                rows = []
                for turns in probes:
                    p = {h: h for h in pp}
                    for a, b in turns:
                        if a in active:
                            p[a], p[b] = b, a
                    rows.append(p)
                identity = {h: h for h in pp}
                seq = [identity, *rows, identity]
                variation = 0
                for left, right in zip(seq, seq[1:]):
                    li = inverse(left)
                    variation += len(pp) - len(cycles({h: li[right[h]] for h in pp}))
                assert variation == 2 * (len(pp) - 1)
            tested += 1
    return tested


def surface_row_test(vertices, faces, genus):
    edges = sorted({tuple(sorted((a, b))) for face, _ in faces
                    for a, b in zip(face, face[1:] + face[:1])})
    number = {e: j for j, e in enumerate(edges)}
    halfedge = {(u, v): 2 * number[min(u, v), max(u, v)] + int(u > v)
                for u, v in [(a, b) for a, b in edges] + [(b, a) for a, b in edges]}
    turns, boundaries = [[], []], [[], []]
    for face, colour in faces:
        turns[colour].extend((halfedge[v, face[i - 1]], halfedge[v, face[(i + 1) % len(face)]])
                             for i, v in enumerate(face))
        boundaries[colour].append(tuple((number[min(u, v), max(u, v)] + 1) * (1 if u < v else -1)
                                        for u, v in zip(face, face[1:] + face[:1])))
    assert not ({frozenset(t) for t in turns[0]} & {frozenset(t) for t in turns[1]})
    raw = []
    for colour in (0, 1):
        words, paths, closed = graph_row(vertices, edges, turns[colour])
        assert paths == 0 and closed == len(boundaries[colour])
        expected = Counter(unoriented_word(w) for w in boundaries[colour])
        assert Counter(unoriented_word(w) for w in words) == Counter({w: 2 * n for w, n in expected.items()})
        raw.extend(words)
    assert len(edges) - rational_rank(raw, len(edges)) == vertices - 1 + 2 * genus
    assert vertices - len(edges) + len(faces) == 2 - 2 * genus
    inc = incidence_rows(vertices, edges)
    assert all(sum(row[abs(x) - 1] * (1 if x > 0 else -1) for x in word) == 0
               for row in inc for word in raw)
    return vertices, len(edges), len(faces), genus


def graph_checks():
    examples = [
        (2, [(0, 1), (0, 1)]),
        (4, [(0, 1), (1, 2), (2, 3)]),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        (4, [(i, j) for i in range(4) for j in range(i + 1, 4)]),
        (6, [(i, j) for i in range(3) for j in range(3, 6)]),
    ]
    rows = paths = closed = 0
    for vertices, edges in examples:
        ports = graph_ports(vertices, edges)
        options = [tuple(partial_matchings(pp)) for pp in ports]
        for local in product(*options):
            turns = tuple(t for pairs in local for t in pairs)
            _, p, c = graph_row(vertices, edges, turns)
            rows += 1
            paths += p
            closed += c
    cones = cone_tree_tests()
    octahedron = [(tuple((a, 2 + b, 4 + c)), (a + b + c) % 2)
                  for a, b, c in product(range(2), repeat=3)]
    torus = []
    for i, j in product(range(4), repeat=2):
        face = (4 * i + j, 4 * ((i + 1) % 4) + j,
                4 * ((i + 1) % 4) + (j + 1) % 4, 4 * i + (j + 1) % 4)
        torus.append((face, (i + j) % 2))
    surfaces = (surface_row_test(6, octahedron, 0), surface_row_test(16, torus, 1))
    return rows, paths, closed, cones, surfaces


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--abstract-max", type=int, default=5, choices=range(1, 7))
    parser.add_argument("--native-blocks", type=int, default=3, choices=range(1, 4))
    args = parser.parse_args()
    projections, sectors, incidence, mu_profile = abstract_checks(args.abstract_max)
    native = native_lens_checks(args.native_blocks)
    graph_rows, paths, closed, cones, surfaces = graph_checks()
    print(f"PASS projected rows={projections}; certified local sectors={sectors}; "
          f"incidence/suffix cases={incidence}; actual planar packet circles={native}")
    print(f"Residual incidence rank mu distribution: {mu_profile}")
    print(f"Graph rows={graph_rows}: alternating paths={paths}, cycles={closed}; "
          f"cone-tree families={cones}; surface (v,e,f,g) fixtures={surfaces}")
    print("Checks h-c, q-kappa, mu, exact signed word projection and literal sentinel lenses. "
          "No tetrahedron or sphere-recognition claim.")


if __name__ == "__main__":
    main()
