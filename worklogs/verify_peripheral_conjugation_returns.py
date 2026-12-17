"""Compare actual boundary links, peripheral signed words and the two rank tests."""

from collections import Counter, deque

from regina import engine as regina

from verify_growing_common_power_roots import compose, cycles, inverse
from verify_odd_central_pairing_certificate import binary_rank, binary_test, quartet_rows
from verify_orientation_double_of_half_presentation import quotient_chambers
from verify_plane_edge_pairing_commutator_transfer import edge_pairings, orbit, small_plane_maps


def expression(word):
    value = regina.GroupExpression()
    for x in word:
        value.addTermLast(abs(x) - 1, 1 if x > 0 else -1)
    return value


def boundary_data(rotation, h, krow, labels):
    blocks = cycles(rotation)
    vertex = {i: v for v, slots in enumerate(blocks) for i in slots}
    faces = cycles(krow)
    unseen = set(range(len(h)))
    data = []
    while unseen:
        root = min(unseen)
        host = orbit(root, (rotation, h))
        unseen.difference_update(host)
        chi = len({vertex[i] for i in host}) - len(host) // 2 + sum(z[0] in host for z in faces) // 2
        if chi != 1:
            data.append((chi, ()))
            continue
        start = vertex[root]
        pending = deque([(start, ())])
        visited = {(start, 0)}
        while pending:
            v, word = pending.popleft()
            if v == start and len(word) % 2:
                data.append((chi, word))
                break
            for i in blocks[v]:
                target = vertex[h[i]]
                state = (target, 1 - len(word) % 2)
                if state not in visited:
                    visited.add(state)
                    pending.append((target, (*word, labels[i])))
        else:
            raise AssertionError('missing odd walk on a projective link')
    return data


def free_product_squares(group):
    squares = set()
    for i in range(group.countRelations()):
        terms = list(group.relation(i).terms())
        if len(terms) != 1 or abs(terms[0].exponent) != 2:
            return None
        squares.add(terms[0].generator)
    return squares


def peripheral_class(value, squares):
    word = []
    for t in value.terms():
        i = t.generator
        n = t.exponent % 2 if i in squares else abs(t.exponent)
        z = (i + 1) * (1 if i in squares or t.exponent > 0 else -1)
        for _ in range(n):
            if word and (word[-1] == -z or (i in squares and word[-1] == z)):
                word.pop()
            else:
                word.append(z)
    while len(word) > 1 and (word[-1] == -word[0] or
                             (abs(word[0]) - 1 in squares and word[-1] == word[0])):
        word = word[1:-1]
    assert len(word) == 1 and abs(word[0]) - 1 in squares
    return abs(word[0]) - 1


def check(a, c, h, counts):
    m = len(h) // 4
    words = list(quartet_rows(a, c, h))
    raw = regina.GroupPresentation(m)
    parity_rows = []
    for word in words:
        raw.addRelation(expression(word))
        v = 0
        for x in word:
            v ^= 1 << (abs(x) - 1)
        parity_rows.append(v)
    r = raw.abelianisation().rank()
    s = m - binary_rank(parity_rows)
    labels = {}
    for i in range(4 * m):
        if i not in labels:
            y = len(labels) // 4 + 1
            labels[i] = labels[c[i]] = y
            labels[h[i]] = labels[h[c[i]]] = -y
    krow = compose(h, compose(a, compose(h, inverse(a))))
    data = boundary_data(a, h, krow, labels) + boundary_data(compose(a, c), h, krow, labels)
    _, actual = quotient_chambers(a, c, h)
    assert sorted(z for z, _ in data if z != 2) == sorted(
        v.linkEulerChar() for v in actual.vertices() if v.linkEulerChar() != 2)
    hits = [expression(w) for z, w in data if z == 1]
    assert len(hits) >= 2 - 2 * r + sum(max(0, -z) for z, _ in data)
    assert 2 * s >= sum(2 - z for z, _ in data)
    assert binary_test(words, m) == (r == 0 and s == 1)
    if r == 0:
        counts['rational_rank_zero'] += 1
        assert len(hits) >= 2
    if r == 0 and s == 1:
        assert len(hits) == 2 and min(z for z, _ in data) == 1
    change = raw.simplify()
    factors = free_product_squares(raw)
    if factors is not None:
        classes = Counter(peripheral_class(change.evaluate(w) if change else w, factors) for w in hits)
        assert all(n <= 2 for n in classes.values())
        counts['tested_projective_words'] += len(hits)
        pairs = sum(n == 2 for n in classes.values())
        counts['paired_classes'] += pairs
        if raw.countGenerators() > 1:
            counts['paired_classes_with_nontrivial_complement'] += pairs
    counts['inputs'] += 1


if __name__ == '__main__':
    counts = Counter()
    for n, maps in small_plane_maps(4):
        c = tuple(i ^ 1 for i in range(n))
        for a in maps:
            for h in edge_pairings(c):
                check(a, c, h, counts)
    print(dict(sorted(counts.items())))
