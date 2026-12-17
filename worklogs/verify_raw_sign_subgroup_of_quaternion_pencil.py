"""Fold the raw and aligned signed coordinate words in the two-face pencil."""

from verify_quaternion_neighbour_presentation import free, rev


def coordinates(a, b):
    p, q = free(rev(b), a), free(a, rev(b))
    t = free(rev(a), rev(a), rev(b), rev(b))
    d = free(rev(a), rev(a), p, p)
    e = free(rev(q), rev(q), a, a)
    return t, d, e


def conjugate(left, word):
    return free(left, word, rev(left))


def fold(words):
    # Build a bouquet of named loops, then repeatedly fold equal outgoing letters.
    count = 1
    edges = []
    for word in words:
        at = 0
        for j, x in enumerate(word):
            end = 0
            if j + 1 < len(word):
                end = count
                count += 1
            edges.extend([(at, x, end), (end, -x, at)])
            at = end
    parent = list(range(count))

    def find(at):
        while at != parent[at]:
            parent[at] = parent[parent[at]]
            at = parent[at]
        return at

    while True:
        changed = False
        arrows = {}
        for at, x, end in edges:
            at, end = find(at), find(end)
            old = find(arrows.setdefault((at, x), end))
            if old != end:
                parent[max(end, old)] = min(end, old)
                changed = True
        if not changed:
            break
    vertices, number = [0], {0: 0}
    output = []
    for at in vertices:
        row = []
        for x in (1, -1, 2, -2):
            end = arrows.get((at, x))
            if end is not None and end not in number:
                number[end] = len(vertices)
                vertices.append(end)
            row.append(number.get(end))
        output.append(tuple(row))
    return output


if __name__ == '__main__':
    from itertools import combinations, product

    a, b = (1,), (2,)
    t, d, e = coordinates(a, b)
    p = free(rev(b), a)
    alpha = free(a, a)
    align = rev(free(alpha, p))
    signed_t, signed_d, signed_e = coordinates(rev(a), b)
    assert conjugate(align, signed_t) == free(rev(e), rev(t), d)
    assert conjugate(align, signed_d) == d
    assert conjugate(align, signed_e) == free(rev(d), t, e, rev(t), d)
    signed = [coordinates((i,), (2*j,)) for i, j in product((1, -1), repeat=2)]
    covers = [fold(sum(charts, ())) for charts in combinations(signed, 3)]
    assert all(cover == covers[0] for cover in covers)
    assert len(covers[0]) == 8 and all(None not in row for row in covers[0])
    print('single chart:', fold((t, d, e)))
    print('three raw charts:', covers[0])

    cubic = [(3, 1, 2, 3), (0, 3, 4, 5), (4, 5, 3, 0),
             (1, 0, 0, 2), (5, 2, 5, 1), (2, 4, 1, 4)]
    single = fold((t, d, e))
    assert all(x is None or x == y for old, new in zip(single, cubic)
               for x, y in zip(old, new))
    for col in (0, 2):
        assert all(cubic[cubic[cubic[i][col]][col]][col] == i for i in range(6))
    raw_two = fold((t, d, e, signed_t, signed_d, signed_e))
    assert raw_two == [(1, 2, 3, None), (4, 0, 5, 6), (0, 4, 6, 5),
                       (6, 5, 4, 0), (2, 1, None, 3), (3, None, 2, 1),
                       (None, 3, 1, 2)]
    classes = (0, 1, 1, 2, 0, 3, 3)
    assert all(len({classes[raw_two[i][col]] for i in range(7)
                    if classes[i] == source and raw_two[i][col] is not None}) == 1
               for source in range(4) for col in range(4))

    def unoriented(word):
        word = free(word)
        while word and word[0] == -word[-1]:
            word = word[1:-1]
        return min((w[i:] + w[:i] for w in (word, rev(word))
                    for i in range(len(w))), default=())

    u, v = (1, -2, -1, -2), (2, -1, -2, -1)
    expected = [
        [(-3,), (-2,)], [(-2, 1), (-5, 4, -1, 2)], [(-6,), ()],
        [(), (-3, 1)], [(-5, 2), (-5,)], [(-5, 4), (-6, 4)],
        [(), ()], [(-6, 4, -1, 3), (-6, 3)],
    ]
    for start, row in enumerate(expected):
        for word, signature in zip((u, v), row):
            at, projected, circuit = start, [], [start]
            for x in word:
                end = covers[0][at][(1, -1, 2, -2).index(x)]
                for hub, offset in ((1, 0), (4, 3)):
                    if at == hub and end >= 5:
                        projected.append(end - 4 + offset)
                    if end == hub and at >= 5:
                        projected.append(4 - at - offset)
                at = end
                circuit.append(end)
            assert at == start and unoriented(projected) == signature
            assert bool(signature) == bool({1, 4}.intersection(circuit))
