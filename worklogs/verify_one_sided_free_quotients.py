"""Native seam words, planar cut-graph quotients, and one-bud map families.

Run: python3 -B worklogs/verify_one_sided_free_quotients.py

Standard library only. The bounded permutation regression checks word maps
and rational cellular ranks; it is NOT a sphere-recognition census. The
Tietze certificate uses exact single-occurrence eliminations, not just
abelianization. Explicit one-bud ribbon maps check the all-size family and
the positive-genus face-word formula independently of the cut-graph map.
No generated files.
"""

from collections import Counter
from itertools import permutations
from math import gcd

from verify_one_sided_shadow_cover import (
    cycles,
    edge_walk,
    inverse,
    orbit_partition,
    rational_rank,
)


def reduce_word(word):
    result = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def invert_word(word):
    return tuple(-x for x in reversed(word))


def cyclic_reduce(word):
    word = reduce_word(word)
    while len(word) >= 2 and word[0] == -word[-1]:
        word = word[1:-1]
    return word


def canonical(word):
    word = cyclic_reduce(word)
    if not word:
        return ()
    return min(w[i:] + w[:i] for w in (word, invert_word(word)) for i in range(len(w)))


def substitute(word, images):
    return reduce_word(
        y
        for x in word
        for y in (images[abs(x)] if x > 0 else invert_word(images[abs(x)]))
    )


def cyclic_certificate(rank, relators):
    """Return (kind, order, pivot count); UNKNOWN is not a group conclusion."""
    original = tuple(map(cyclic_reduce, relators))
    current = list(original)
    alive = set(range(1, rank + 1))
    images = {i: (i,) for i in alive}
    pivots = 0
    while len(alive) > 1:
        candidates = []
        for row, word in enumerate(current):
            counts = Counter(map(abs, word))
            candidates += [(len(word), row, x) for x, n in counts.items() if n == 1]
        if not candidates:
            return "UNKNOWN", None, pivots
        _length, row, x = min(candidates)
        pivot = current.pop(row)
        at = next(i for i, letter in enumerate(pivot) if abs(letter) == x)
        tail = pivot[at + 1 :] + pivot[:at]
        replacement = invert_word(tail) if pivot[at] > 0 else tail
        mapping = {i: (i,) for i in alive}
        mapping[x] = replacement
        assert substitute(pivot, mapping) == ()
        current = [cyclic_reduce(substitute(word, mapping)) for word in current]
        images = {i: substitute(word, mapping) for i, word in images.items()}
        alive.remove(x)
        pivots += 1
    if not alive:
        assert not any(current)
        return "FINITE", 1, pivots
    x = next(iter(alive))
    assert all(abs(y) == x for word in current for y in word)
    exponents = [sum(1 if y > 0 else -1 for y in word) for word in current]
    order = gcd(*exponents) if exponents else 0
    if order:
        return "FINITE", order, pivots
    assert all(substitute(word, images) == () for word in original)
    return "Z", None, pivots


def cut_graph(a, b):
    d, bi = len(a), inverse(b)
    c = tuple(b[a[bi[i]]] for i in range(d))
    w = tuple(c[a[i]] for i in range(d))
    ac = cycles(a)
    component = orbit_partition(a, c)
    vertices = sorted(set(component))
    edge_of = {i: j for j, orbit in enumerate(ac) for i in orbit}
    ends = []
    for orbit in ac:
        source, target = component[orbit[0]], component[b[orbit[0]]]
        assert all((component[i], component[b[i]]) == (source, target) for i in orbit)
        ends.append((source, target))
    parent = {v: v for v in vertices}

    def root(v):
        while parent[v] != v:
            v = parent[v]
        return v

    edge_words, rank = [], 0
    for u, v in ends:
        ru, rv = root(u), root(v)
        if ru != rv:
            parent[ru] = rv
            edge_words.append(())
        else:
            rank += 1
            edge_words.append((rank,))
    assert len({root(v) for v in vertices}) == 1
    genus = len(vertices) + (d - len(cycles(w))) // 2 - len(ac)
    assert genus >= 0 and (d - len(cycles(w))) % 2 == 0
    assert rank == len(ac) - len(vertices) + 1
    return w, genus, rank, component, edge_of, edge_words


def trace(a, b, start, word, b_images):
    """Actual directed rose edges, original exponent row, and projected word."""
    ai, bi, d = inverse(a), inverse(b), len(a)
    sheet, letters, row = start, [], [0] * (2 * d)
    for letter in word:
        family, sign = abs(letter), 1 if letter > 0 else -1
        action, backwards = (a, ai) if family == 1 else (b, bi)
        edge = sheet if sign > 0 else backwards[sheet]
        row[(family - 1) * d + edge] += sign
        if family == 2:
            image = b_images[edge]
            letters.extend(image if sign > 0 else invert_word(image))
        sheet = action[sheet] if sign > 0 else backwards[sheet]
    assert sheet == start
    return row, reduce_word(letters)


def analyse(a, b):
    d = len(a)
    assert len(set(orbit_partition(a, b))) == 1
    w, genus, rank, component, edge_of, edge_words = cut_graph(a, b)
    images = [edge_words[edge_of[i]] for i in range(d)]
    base_rows, even_rows, projected = [], [], []
    for action, edge, face, family in (
        (a, (2, 3), 0, "a"),
        (w, (1, 2), 0, "w"),
        (b, (0, 1), 2, "b"),
    ):
        for orbit in cycles(action):
            _germs, word, twisted = edge_walk(a, b, orbit[0], edge, face)
            assert twisted == (family == "b" and len(orbit) % 2 == 1)
            row, image = trace(a, b, orbit[0], word, images)
            if family != "b":
                assert image == ()
                base_rows.append(row)
            else:
                direct = tuple(x for i in orbit for x in images[i])
                assert image == direct
                for i in orbit:
                    assert component[b[i]] == component[b[a[i]]]
                if len(orbit) % 2 == 0:
                    even_rows.append(row)
                    projected.append(image)
    assert d + 1 - rational_rank(base_rows) == 2 * genus + rank
    original_betti = d + 1 - rational_rank(base_rows + even_rows)
    if genus == 0:
        exponent_rows = [
            [
                sum((1 if x > 0 else -1) for x in word if abs(x) == i)
                for i in range(1, rank + 1)
            ]
            for word in projected
        ]
        assert original_betti == rank - rational_rank(exponent_rows)
    return genus, rank, projected, original_betti


def bud_map(edges, rotations, vertex=0, gap=0):
    """Darts 2e,2e+1 are the two ends of edge e; one extra B-fixed dart."""
    e = len(edges)
    a, b = list(range(2 * e + 1)), list(range(2 * e + 1))
    orders = [list(row) for row in rotations]
    for i in range(e):
        b[2 * i], b[2 * i + 1] = 2 * i + 1, 2 * i
    orders[vertex].insert(gap, 2 * e)
    for row in orders:
        for x, y in zip(row, row[1:] + row[:1]):
            a[x] = y
    assert sorted(x for row in orders for x in row) == list(range(2 * e + 1))
    return tuple(a), tuple(b)


def rotations_from_edges(edges, vertices):
    rows = [[] for _ in range(vertices)]
    for i, (u, v) in enumerate(edges):
        rows[u].append(2 * i)
        rows[v].append(2 * i + 1)
    return rows


def check_bud_words(edges, rotations, vertex=0, gap=0):
    a, b = bud_map(edges, rotations, vertex, gap)
    d, e, bud = len(a), len(edges), 2 * len(edges)
    face = tuple(b[a[i]] for i in range(d))
    face_cycles = cycles(face)
    genus_twice = 2 - (len(rotations) - e + len(face_cycles))
    assert genus_twice >= 0 and genus_twice % 2 == 0
    genus = genus_twice // 2
    # A second, different graph quotient: kill vertex a-loops and even b bigons.
    parent = list(range(len(rotations)))

    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x

    images, rank = [()] * d, 0
    for i, (u, v) in enumerate(edges):
        ru, rv = root(u), root(v)
        if ru != rv:
            parent[ru] = rv
        else:
            rank += 1
            images[2 * i], images[2 * i + 1] = (rank,), (-rank,)
    z = rank + 1
    images[bud] = (z,)
    w = tuple(face[face[i]] for i in range(d))
    for cycle in face_cycles:
        has_bud = any(a[i] == bud for i in cycle)
        if has_bud:
            at = next(j for j, i in enumerate(cycle) if a[i] == bud)
            cycle = cycle[at:] + cycle[:at]
            boundary = tuple(x for i in cycle[1:] for x in images[a[i]])
            expected = (
                [(-z,) + boundary + (z,) + boundary]
                if len(cycle) % 2
                else [(-z,) + boundary, (z,) + boundary]
            )
        else:
            boundary = tuple(x for i in cycle for x in images[a[i]])
            expected = [boundary + boundary] if len(cycle) % 2 else [boundary, boundary]
        actual = []
        for orbit in cycles(w):
            if orbit[0] not in cycle:
                continue
            _germs, word, _twist = edge_walk(a, b, orbit[0], (1, 2), 0)
            _row, projected = trace(a, b, orbit[0], word, images)
            actual.append(projected)
        assert Counter(map(canonical, actual)) == Counter(map(canonical, expected))
    g_cut, free_rank, relators, betti = analyse(a, b)
    assert free_rank == len(rotations)  # The B-fixed dart forces h=1.
    odd_after = sum(len(cycle) % 2 for cycle in face_cycles)
    bud_face = next(cycle for cycle in face_cycles if bud in cycle)
    bud_was_odd = (len(bud_face) - 1) % 2
    assert g_cut == 2 * genus + (odd_after - 1) // 2
    assert betti == 2 * genus + 1 - bud_was_odd
    if genus == 0 and g_cut == 0:
        result = cyclic_certificate(free_rank, relators)
        assert result[0] in ("Z", "FINITE")
    else:
        result = None
    return genus, g_cut, betti, result


def family_checks():
    planar, finite, high = 0, 0, 0
    for n in range(2, 8):
        # All path/star rotations below are plane and bipartite.
        for edges in (
            [(i, i + 1) for i in range(n - 1)],
            [(0, i) for i in range(1, n)],
        ):
            rows = rotations_from_edges(edges, n)
            for vertex in (0, n - 1):
                genus, cut, betti, result = check_bud_words(edges, rows, vertex)
                assert (genus, cut, betti, result[:2]) == (0, 0, 1, ("Z", None))
                planar += 1
    for length in range(3, 9):
        edges = [(i, (i + 1) % length) for i in range(length)]
        rows = rotations_from_edges(edges, length)
        genus, cut, betti, result = check_bud_words(edges, rows)
        assert genus == cut == 0
        if length % 2:
            assert betti == 0 and result[:2] == ("FINITE", 2)
            finite += 1
        else:
            assert betti == 1 and result[:2] == ("Z", None)
            planar += 1
    for e in range(1, 8):
        edges = [(0, 1)] * e
        rows = rotations_from_edges(edges, 2)
        rows[1].reverse()
        genus, cut, betti, result = check_bud_words(edges, rows)
        assert (genus, cut, betti, result[:2]) == (0, 0, 1, ("Z", None))
        planar += 1
        if e >= 3 and e % 2:
            rows[1].reverse()
            genus, cut, betti, _result = check_bud_words(edges, rows)
            assert genus == (e - 1) // 2 and cut == 2 * genus and betti == 2 * genus + 1
            high += 1
    # A plane tetrahedral map has four odd faces. Its one-bud Q has finite
    # abelianization but is an infinite four-order-two orbifold group. The
    # script checks the actual words and rank, not a group recognizer.
    tetra_edges = [(0, 1), (1, 2), (2, 0), (0, 3), (1, 3), (2, 3)]
    tetra_rows = [[0, 6, 5], [2, 8, 1], [4, 10, 3], [7, 9, 11]]
    genus, cut, betti, result = check_bud_words(tetra_edges, tetra_rows)
    assert (genus, cut, betti, result) == (0, 1, 0, None)
    return planar, finite, high


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert cyclic_certificate(2, [(1, 2)])[:2] == ("Z", None)
    assert cyclic_certificate(3, [(1, 2, 3), (2, 3)])[:2] == ("Z", None)
    assert cyclic_certificate(2, [(1, 1), (1, 2)])[:2] == ("FINITE", 2)
    assert cyclic_certificate(2, [(1, 2, 1, 2)])[0] == "UNKNOWN"
    tested, planar, certified = 0, 0, 0
    for d in range(1, 5):
        ps = list(permutations(range(d)))
        for a in ps:
            for b in ps:
                if len(set(orbit_partition(a, b))) != 1:
                    continue
                genus, rank, relators, _betti = analyse(a, b)
                tested += 1
                if genus == 0:
                    planar += 1
                    if any(len(cycle) % 2 for cycle in cycles(b)):
                        certified += cyclic_certificate(rank, relators)[0] == "Z"
    families = family_checks()
    print("Native projection/rank cases through degree four:", tested)
    print(
        "Planar cut cases:",
        planar,
        "; exact cyclic certificates with an odd b seam:",
        certified,
    )
    print("One-bud fixtures (bipartite plane, finite C2, positive genus):", families)
    print("All native face-word identities and exact Tietze checks passed.")


if __name__ == "__main__":
    main()
