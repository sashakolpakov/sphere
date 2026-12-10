"""Check the literal triangular certificate for planar matching covers.

Run: python3 -B worklogs/verify_planar_matching_shadow_fillings.py

Standard library only. This checks physical-handle incidence words and
their cancellation order, not a Dehn-filling or sphere-recognition census.
"""

from collections import Counter
from itertools import combinations, permutations
from random import Random

from verify_one_sided_shadow_cover import (
    FACE_MAPS,
    FACE_MATES,
    cycles,
    inverse,
    orbit_partition,
)


def reduce_word(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    while len(stack) > 1 and stack[0] == -stack[-1]:
        stack = stack[1:-1]
    return stack


def eliminate(word, pivot, replacement):
    reverse = [-x for x in reversed(replacement)]
    return reduce_word(
        [
            x
            for letter in word
            for x in (
                replacement
                if letter == pivot
                else reverse
                if letter == -pivot
                else [letter]
            )
        ]
    )


def check(b):
    size = len(b)
    a = tuple(i ^ 1 for i in range(size))
    if len(set(orbit_partition(a, b))) != 1:
        return None
    bi = inverse(b)
    b_cycles = cycles(b)
    vertex = {x: j for j, orbit in enumerate(b_cycles) for x in orbit}
    w = tuple(b[a[bi[a[i]]]] for i in range(size))
    w_cycles = cycles(w)
    paired = set()
    faces = []
    for orbit in w_cycles:
        if orbit[0] in paired:
            continue
        other = {a[x] for x in orbit}
        assert set(orbit).isdisjoint(other)
        assert any(set(candidate) == other for candidate in w_cycles)
        paired.update(orbit)
        paired.update(other)
        faces.append(orbit)
    assert len(faces) * 2 == len(w_cycles)
    if len(b_cycles) - size // 2 + len(faces) != 2:
        return False

    # The signed sphere map has a bipartite underlying graph.
    colours = {0: 0}
    while len(colours) < len(b_cycles):
        for edge in range(size // 2):
            u, v = vertex[2 * edge], vertex[2 * edge + 1]
            if u in colours and v not in colours:
                colours[v] = 1 - colours[u]
            elif v in colours and u not in colours:
                colours[u] = 1 - colours[v]
    assert all(
        colours[vertex[2 * edge]] != colours[vertex[2 * edge + 1]]
        for edge in range(size // 2)
    )

    # Open every B cycle and add a primal spanning tree of A handles.
    reached = {0}
    tree = set()
    while len(reached) < len(b_cycles):
        edge = next(
            e
            for e in range(size // 2)
            if (vertex[2 * e] in reached) != (vertex[2 * e + 1] in reached)
        )
        tree.add(edge)
        reached.update((vertex[2 * edge], vertex[2 * edge + 1]))
    face_edges = []
    for orbit in faces:
        edges = []
        for i in orbit:
            edges.extend((i // 2, bi[a[i]] // 2))
        face_edges.append(edges)
    incidence = {
        edge: [f for f, edges in enumerate(face_edges) for x in edges if x == edge]
        for edge in range(size // 2)
        if edge not in tree
    }
    assert all(len(fs) == 2 and fs[0] != fs[1] for fs in incidence.values())

    # Root the dual tree at face zero, then process OUTWARD from that root.
    reached = {0}
    order = []
    while len(reached) < len(faces):
        edge, adjacent = next(
            (edge, adjacent)
            for edge, adjacent in incidence.items()
            if (adjacent[0] in reached) != (adjacent[1] in reached)
        )
        face = next(x for x in adjacent if x not in reached)
        reached.add(face)
        order.append((face, edge))
    assert len(order) == len(faces) - 1 == size // 2 - len(b_cycles) + 1

    # Literal a-bigons identify the odd a-handle with the inverse even one.
    # Only the final handle of each opened B cycle is a b pivot.
    b_pivots = {orbit[-1]: size // 2 + j + 1 for j, orbit in enumerate(b_cycles)}

    def a_word(i):
        return [] if i // 2 in tree else [(i // 2 + 1) * (1 if i % 2 == 0 else -1)]

    def b_word(i):
        return [b_pivots[i]] if i in b_pivots else []

    b_words = [[x for i in orbit for x in b_word(i)] for orbit in b_cycles]
    assert b_words == [[b_pivots[orbit[-1]]] for orbit in b_cycles]
    words = []
    for face, edge in order:
        word = []
        for i in faces[face]:
            j = bi[a[i]]
            word += a_word(i)
            word += [-x for x in reversed(b_word(j))]
            word += a_word(j)
            word += b_word(a[j])
        # Count BEFORE any free reduction, as required for physical cancellation.
        assert sum(abs(x) == edge + 1 for x in word) == 1
        words.append(word)
    for j, (_face, edge) in enumerate(order):
        assert all(edge + 1 not in map(abs, word) for word in words[j + 1 :] + b_words)

    # A separate explicit elimination verifies the residual b basis.
    remaining = [list(word) for word in words]
    for _face, edge in order:
        word = remaining.pop(0)
        pivot = edge + 1
        i = next(i for i, x in enumerate(word) if abs(x) == pivot)
        replacement = [-x for x in reversed(word[i + 1 :] + word[:i])]
        if word[i] < 0:
            replacement = [-x for x in reversed(replacement)]
        remaining = [eliminate(w, pivot, replacement) for w in remaining]
        b_words = [eliminate(w, pivot, replacement) for w in b_words]
    assert not remaining
    assert b_words == [[b_pivots[orbit[-1]]] for orbit in b_cycles]
    odd = sum(len(orbit) % 2 for orbit in b_cycles)
    assert odd % 2 == 0
    assert size // 2 + len(order) + len(b_cycles) - odd == size + 1 - odd
    return True


def action_data(a, b):
    bi = inverse(b)
    c = tuple(b[a[bi[i]]] for i in range(len(a)))
    w = tuple(c[a[i]] for i in range(len(a)))
    components = orbit_partition(a, c)
    genus = 0
    for component in set(components):
        sheets = sum(x == component for x in components)
        boundaries = sum(
            components[orbit[0]] == component
            for action in (a, c, w)
            for orbit in cycles(action)
        )
        twice_genus = 2 + sheets - boundaries
        assert twice_genus >= 0 and twice_genus % 2 == 0
        genus += twice_genus // 2
    return c, w, components, genus


def insert(a, b, x):
    z = len(a)
    new_a = list(a) + [a[x]]
    new_a[x] = z
    return tuple(new_a), b + (z,)


def canonical_word(word):
    word = reduce_word(word)
    if not word:
        return ()
    backward = [-x for x in reversed(word)]
    return min(
        tuple(candidate[i:] + candidate[:i])
        for candidate in (word, backward)
        for i in range(len(candidate))
    )


def mixed_word(a, b, orbit, inserted_x=None):
    """Read literal seams after contracting only the first new a passage."""
    old_size = len(a) if inserted_x is None else len(a) - 1
    bi = inverse(b)

    def a_passage(i):
        if inserted_x is None:
            return [i + 1]
        if i == inserted_x:
            return []
        if i == old_size:
            return [inserted_x + 1]
        return [i + 1]

    def b_passage(i):
        return old_size + i + 1 if i < old_size else 2 * old_size + 1

    word = []
    for i in orbit:
        j = bi[a[i]]
        word += a_passage(i)
        word.append(-b_passage(j))
        word += a_passage(j)
        word.append(b_passage(a[j]))
    return word


def check_split_stabilization(a, b, x):
    size = len(a)
    _c, w, _components, _genus = action_data(a, b)
    aa, bb = insert(a, b, x)
    _cc, ww, _new_components, _new_genus = action_data(aa, bb)
    old_orbit = next(orbit for orbit in cycles(w) if x in orbit)
    first = next(orbit for orbit in cycles(ww) if x in orbit)
    second = next(orbit for orbit in cycles(ww) if size in orbit)
    assert first != second
    daughter_a = mixed_word(aa, bb, first, x)
    daughter_b = mixed_word(aa, bb, second, x)
    pivot = 2 * size + 1
    for daughter in (daughter_a, daughter_b):
        assert sum(abs(letter) == pivot for letter in daughter) == 1
        assert sum(size < abs(letter) < pivot for letter in daughter) % 2 == 1
    i = next(i for i, letter in enumerate(daughter_a) if abs(letter) == pivot)
    rest = daughter_a[i + 1 :] + daughter_a[:i]
    replacement = [-letter for letter in reversed(rest)] if daughter_a[i] > 0 else rest
    restored = eliminate(daughter_b, pivot, replacement)
    assert canonical_word(restored) == canonical_word(mixed_word(a, b, old_orbit))
    for orbit in cycles(w):
        if x not in orbit:
            assert orbit in cycles(ww)
            assert mixed_word(a, b, orbit) == mixed_word(aa, bb, orbit, x)


def check_native_ports():
    """Trace the open module before either external face is glued."""
    result = {}
    for original in ((2, 3), (1, 2), (1, 3)):
        edge, incoming = original, 0
        passages = []
        while True:
            outgoing = next(i for i in range(4) if i not in edge and i != incoming)
            if outgoing == 1:
                result[original] = edge, tuple(passages)
                break
            assert outgoing in (2, 3)
            passages.append(1 if outgoing == 2 else -1)
            edge = tuple(sorted(FACE_MAPS[outgoing][i] for i in edge))
            incoming = FACE_MATES[outgoing]
            assert len(passages) <= 1
    assert result == {
        (2, 3): ((2, 3), ()),
        (1, 2): ((0, 3), (-1,)),
        (1, 3): ((0, 2), (1,)),
    }
    assert {1, 2} & {1, 3} == {1}
    assert {0, 3} & {0, 2} == {0}
    assert FACE_MAPS[0][1] == 0
    assert {1}.isdisjoint((2, 3)) and {0}.isdisjoint((2, 3))


def check_insertion(a, b, x):
    size = len(a)
    c, w, components, genus = action_data(a, b)
    aa, bb = insert(a, b, x)
    cc, ww, new_components, new_genus = action_data(aa, bb)
    u = inverse(a)[b[x]]
    expected = list(w) + [size]
    if u != x:
        expected[x], expected[u], expected[size] = w[u], size, w[x]
    assert ww == tuple(expected)
    expected_c = list(c) + [c[b[x]]]
    expected_c[b[x]] = size
    assert cc == tuple(expected_c)
    assert len(cycles(aa)) == len(cycles(a))
    merge = int(components[x] != components[b[x]])
    assert len(set(new_components)) == len(set(components)) - merge
    locations = {i: j for j, orbit in enumerate(cycles(w)) for i in orbit}
    delta = 1 if locations[x] == locations[u] else -1
    assert len(cycles(ww)) - len(cycles(w)) == delta
    assert new_genus == genus - merge + (1 - delta) // 2
    if delta == 1 and genus == 0:
        assert new_genus == 0 and merge == 0
    if delta == 1:
        check_split_stabilization(a, b, x)
    return delta


def noncrossing_batch(a, b, chosen):
    _c, w, _components, _genus = action_data(a, b)
    ai = inverse(a)
    locations = {
        i: (j, index)
        for j, orbit in enumerate(cycles(w))
        for index, i in enumerate(orbit)
    }
    chords = [(x, ai[b[x]]) for x in chosen]
    ends = [x for chord in chords for x in chord]
    if len(set(ends)) != len(ends):
        return False
    if any(locations[x][0] != locations[u][0] for x, u in chords):
        return False
    for (x, u), (y, v) in combinations(chords, 2):
        if locations[x][0] != locations[y][0]:
            continue
        lo, hi = sorted((locations[x][1], locations[u][1]))
        if (lo < locations[y][1] < hi) != (lo < locations[v][1] < hi):
            return False
    return True


def check_batch(a, b, chosen):
    assert noncrossing_batch(a, b, chosen)
    size = len(a)
    endpoint = None
    schedules = 0
    for schedule in permutations(chosen):
        aa, bb = a, b
        newborn = {}
        for x in schedule:
            assert check_insertion(aa, bb, x) == 1
            newborn[x] = len(aa)
            aa, bb = insert(aa, bb, x)
        rename = list(range(len(aa)))
        for i, x in enumerate(sorted(chosen)):
            rename[newborn[x]] = size + i
        normal_a = [0] * len(aa)
        normal_b = [0] * len(bb)
        for i in range(len(aa)):
            normal_a[rename[i]] = rename[aa[i]]
            normal_b[rename[i]] = rename[bb[i]]
        normal = tuple(normal_a), tuple(normal_b)
        if endpoint is None:
            endpoint = normal
        assert normal == endpoint
        if all(b[i] != i for i in range(size)):
            assert {i for i in range(len(bb)) if bb[i] != i} == set(range(size))
            recovered = []
            for i in range(size):
                target = aa[i]
                while target >= size:
                    target = aa[target]
                recovered.append(target)
            assert tuple(recovered) == a
        schedules += 1
    return schedules


def insertion_fixtures():
    actions = []
    for size in range(1, 5):
        ps = list(permutations(range(size)))
        actions.extend(
            (a, b) for a in ps for b in ps if len(set(orbit_partition(a, b))) == 1
        )
    random = Random(80451)
    for size in (6, 8, 10, 12):
        for _ in range(30):
            a, b = list(range(size)), list(range(size))
            random.shuffle(a)
            random.shuffle(b)
            a, b = tuple(a), tuple(b)
            if len(set(orbit_partition(a, b))) == 1:
                actions.append((a, b))
    single_count = 0
    split_count = 0
    batch_count = 0
    schedules = 0
    for a, b in actions:
        for x in range(len(a)):
            split_count += check_insertion(a, b, x) == 1
            single_count += 1
        for width in (2, 3):
            accepted = 0
            for chosen in combinations(range(len(a)), width):
                if noncrossing_batch(a, b, chosen):
                    schedules += check_batch(a, b, chosen)
                    batch_count += 1
                    accepted += 1
                    if accepted == 3:
                        break
    print(f"PASS {single_count} insertion identities and genus changes")
    print(f"PASS {split_count} literal split-seam elimination and parity checks")
    print(f"PASS {batch_count} noncrossing batches in all {schedules} orders")


def main():
    check_native_ports()
    print("PASS native open-module strip pairing and clear corner gaps")
    counts = Counter()
    for size in (2, 4, 6):
        for b in permutations(range(size)):
            result = check(b)
            if result is not None:
                counts[size, result] += 1
    random = Random(1075)
    for size in (8, 10, 12):
        for _ in range(100):
            b = list(range(size))
            random.shuffle(b)
            result = check(tuple(b))
            if result is not None:
                counts[size, result] += 1
    positive = sum(count for (_degree, planar), count in counts.items() if planar)
    print(f"PASS literal triangular certificate on {positive} planar actions")
    print(f"PASS face pairing on {sum(counts.values())} transitive actions")
    print(f"Degree, planar: {dict(sorted(counts.items()))}")
    insertion_fixtures()


if __name__ == "__main__":
    main()
