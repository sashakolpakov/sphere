"""Choose a simultaneous B tree and read the three rows back from short words."""

from collections import Counter
from itertools import chain
from random import Random

from verify_common_flag_forest import graph, intersect, path
from verify_flag_origami_realization import decode_triangulation, flag_matchings, regina
from verify_positive_tree_branch_extension import invert_word
from verify_two_interval_substitutions import rank
from verify_universal_order_three_pin import components, cycles, iv, mul


def choose(a, b, c):
    n = len(a)
    t, e = components(a, b), components(b, c)
    v = components(mul(iv(a), b))
    assert len(set(t)) == n // 12 and len(set(e)) == n // 12 + 1
    assert len(set(components(mul(iv(a), b), mul(iv(a), c)))) == 1
    edges = [((i, j), (t[i], n + e[i]), (v[i], v[j])) for i, j in cycles(b)]
    matrix = Counter()
    for _, (x, y), (i, j) in edges:
        matrix[i] ^= (1 << x) ^ (1 << y)
        matrix[j] ^= (1 << x) ^ (1 << y)
    assert rank(matrix.values()) == n // 6
    tree = intersect(edges, n // 6)
    pins = {i for ij, _, _ in tree for i in ij}
    adj = graph(tree, 1)
    assert all(path(adj, *edge[1]) is not None for edge in edges)
    return pins


def odd_matching(rows):
    partners = {}

    def augment(i, seen):
        for letter, count in Counter(abs(k) for k in rows[i]).items():
            if count % 2 == 0 or letter in seen:
                continue
            seen.add(letter)
            if letter not in partners or augment(partners[letter], seen):
                partners[letter] = i
                return True
        return False

    for i in range(len(rows)):
        assert augment(i, set())
    return {i: k for k, i in partners.items()}


def check(tri, rng):
    a, b, c = flag_matchings(tri)
    n = len(a)
    pins = choose(a, b, c)
    assert len(pins) == n // 3
    named = components(b)
    order = rng.sample(range(1, n // 3 + 1), n // 3)
    names = {i: order.pop() for i in set(named) if i not in pins}
    letters = [names.get(j, 0) for j in named]
    rows = []
    sites = []
    masks = []
    unused = set(range(n))
    while unused:
        i = next(j for j in sorted(unused) if letters[j])
        face = (i, a[i], a[a[i]])
        assert c[i] not in face
        slots = face + tuple(c[j] for j in face)
        assert all(j in unused for j in slots)
        unused.difference_update(slots)
        sites.extend(slots)
        data = tuple(letters[j] for j in slots)
        masks.append([bool(j) for j in data])
        for j in face[1:]:
            word = (letters[i], -letters[c[i]], letters[c[j]], -letters[j])
            rows.append(tuple(q for q in word if q))

        # Eliminate the two old triangle words of each paired slot.
        def term(j):
            return tuple(k for k in (letters[j], -letters[c[j]]) if k)

        for j in (1, 2):
            assert rows[-3 + j] == term(i) + invert_word(term(face[j]))
    assert len(rows) == n // 3
    degrees = Counter(abs(j) for row in rows for j in row)
    assert min(degrees.values()) >= 2 and max(degrees.values()) <= 4
    pivot = odd_matching(rows)
    arrows = {}
    for i, row in enumerate(rows):
        seq = list(map(abs, row))
        seq.remove(pivot[i])
        arrows[pivot[i]] = seq
    assert all(len(t) <= 3 for t in arrows.values())
    assert Counter(chain.from_iterable(arrows.values())) == degrees - Counter(
        pivot.values()
    )

    # Take rows in their paired order, with incidence slots restored.
    recovered = []
    for i, mask in enumerate(masks):
        p, q = rows[2 * i : 2 * i + 2]
        choices = [
            r
            for r, z in enumerate(rows)
            if r != 2 * i and set(map(abs, p)) & set(map(abs, z))
        ]
        assert 2 * i + 1 in choices and len(choices) <= 12
        data = [0] * 6
        for word, positions in [(p, (0, 3, 4, 1)), (q, (0, 3, 5, 2))]:
            seq = iter(word)
            for k in positions:
                if mask[k]:
                    data[k] = abs(next(seq))
            assert next(seq, None) is None
        recovered.extend(data)
    assert recovered == [letters[i] for i in sites]
    a0 = tuple(6 * j + k for j in range(n // 6) for k in (1, 2, 0, 5, 3, 4))
    c0 = tuple(6 * j + k for j in range(n // 6) for k in (3, 4, 5, 0, 1, 2))
    b0 = list(range(n))
    for k in degrees:
        i, j = [i for i, z in enumerate(recovered) if z == k]
        b0[i], b0[j] = j, i
    local = components(a0, b0)
    assert set(Counter(local).values()) == {12}
    index = iv(sites)
    for i, z in enumerate(recovered):
        if not z:
            j = index[b[sites[i]]]
            assert local[i] == local[j]
            b0[i] = j
    for row, reading in zip((a, b, c), (a0, b0, c0)):
        assert mul(sites, reading) == mul(row, sites)
    assert decode_triangulation([a0, tuple(b0), c0]).isoSig() == tri.isoSig()
    return len(rows), max(map(len, rows))


if __name__ == "__main__":
    rng = Random(453)
    ex = regina.Example3
    for tri in (ex.threeSphere(), ex.lens(5, 2), ex.lens(7, 2), ex.poincare()):
        print("Verified square rows and maximum length", check(tri, rng))
