"""Build both star pairs, preserving the old arrays and checking the actual new returns."""

from itertools import combinations

from verify_cycle_restriction_returns import cycles
from verify_factorial_three_corner_registrations import compose, inverse, verify_caps
from verify_modular_corner_returns import cubic_chart
from verify_pairing_triples_in_the_modular_count import then, word_class
from verify_phase_port_cyclic_repair import eliminate_short_rows


def check(partners, forward_shift, backward_shift):
    k = len(partners)
    m = 6 * k
    p, minus, u = verify_caps(partners, separate_banks=True)
    h = compose(p, minus)
    n = len(h)
    e, r, t, labels = cubic_chart((list(range(n)), p, compose(p, inverse(u))), h)

    def site(i, j, local):
        role, index = divmod(local, 6)
        return role * m + 6 * (i if index < 2 else j) + index

    for i, j in enumerate(partners):
        for local, phase in [(17, 1), (22, -1)]:
            v = site(i, j, local)
            for colour in range(3):
                a = 3 * v + colour
                b = 3 * (n + h[v]) + (colour + phase) % 3
                t[a], t[b] = b, a

    opposite, old_return = then(r, t), then(t, e)
    faces = cycles(then(r, e))
    angular = {d: (v, pos) for v, face in enumerate(faces) for pos, d in enumerate(face)}
    assert len(cycles(r)) + len(cycles(e)) + len(faces) == len(e) + 2
    backward = inverse(partners)
    paths, transitions = [], []
    for i, j in enumerate(partners):
        for lane, local_path in enumerate(([-52, 67, 21], [8, 68, -54, -24])):
            path = []
            for signed in local_path:
                local, colour = divmod(abs(signed) - 1, 3)
                dart = 3 * site(i, j, local) + colour
                path.append(dart if signed > 0 else opposite[dart])
            paths.append(path)
            dest = backward[(i + backward_shift) % k] if lane else (j + forward_shift) % k
            transitions.append(2 * dest + lane)

    if k == 1:
        old_words = [[labels[d] for d in orbit] for orbit in cycles(old_return) if labels[orbit[0]] > 0]
        images, remaining = eliminate_short_rows(n, old_words)
        reduced = [[images[abs(labels[d])] * (1 if labels[d] > 0 else -1) for d in path] for path in paths]
        assert remaining == [[14, 18] * 3 + [23, 14] * 3]
        assert reduced == [[-18, 23, 14], [0, 23, -18, -14]]

    starts, ends = [path[0] for path in paths], [opposite[path[-1]] for path in paths]
    assert len({angular[d][0] for d in starts}) == len({angular[d][0] for d in ends}) == 1
    assert angular[starts[0]][0] != angular[ends[0]][0]
    for flags in (starts, ends):
        lanes = [index % 2 for index in sorted(range(len(flags)), key=lambda j: angular[flags[j]][1])]
        assert sum(a != b for a, b in zip(lanes, lanes[1:] + lanes[:1])) == 2

    turns = {}
    first_new = len(e)
    new_darts = 18 * k
    new_e, new_r, new_t = [perm + [-1] * new_darts for perm in (e, r, t)]
    new_labels = labels + [0] * new_darts
    source, target = first_new + 14 * k, first_new + 16 * k
    cursor = first_new
    for channel, path in enumerate(paths):
        strip = [flag for dart in path for flag in (dart, opposite[dart])]
        for index, dart in enumerate(strip):
            slot = cursor + index
            assert new_r[dart] == r[dart]
            new_r[dart], new_r[slot] = slot, r[dart]
            new_t[slot] = cursor + (index ^ 1)
            new_labels[slot] = labels[dart]
        for index in range(1, len(strip) - 1, 2):
            a, b = cursor + index, cursor + index + 1
            new_e[a], new_e[b] = b, a
            face, lo = angular[strip[index]]
            other, hi = angular[strip[index + 1]]
            assert face == other and face not in {angular[starts[0]][0], angular[ends[0]][0]}
            turns.setdefault(face, []).append(tuple(sorted((lo, hi))))
        for a, b in ((cursor, source + channel), (cursor + len(strip) - 1, target + channel)):
            new_e[a], new_e[b] = b, a
        a, b = target + channel, source + transitions[channel]
        new_t[a], new_t[b] = b, a
        new_labels[a], new_labels[b] = n + 1 + channel % 2, -(n + 1 + channel % 2)
        cursor += len(strip)
    assert cursor == source
    for face_turns in turns.values():
        for (a, b), (c, d) in combinations(face_turns, 2):
            assert (a < c < b) == (a < d < b)

    for base, flags in ((source, starts), (target, ends)):
        for lane in (0, 1):
            order = sorted(range(lane, 2 * k, 2), key=lambda j: angular[flags[j]][1], reverse=True)
            for a, b in zip(order, order[1:] + order[:1]):
                new_r[base + a] = base + b
    identity = tuple(range(len(new_e)))
    assert min(new_r + new_t + new_e) >= 0
    assert then(new_e, new_e) == then(new_t, new_t) == identity
    rt = then(new_r, new_t)
    assert then(rt, rt) == identity
    assert len(cycles(new_r)) + len(cycles(new_e)) + len(cycles(then(new_r, new_e))) == len(new_e) + 2
    successor = then(new_t, new_e)
    assert successor[:first_new] == old_return
    actual = [word_class(tuple(new_labels[d] for d in orbit)) for orbit in cycles(successor) if orbit[0] >= first_new]
    expected = []
    for orbit in cycles(transitions):
        word = []
        for channel in orbit:
            word.extend(labels[d] for d in paths[channel])
            word.append(n + 1 + channel % 2)
        expected.append(word_class(tuple(word)))
    assert sorted(actual) == sorted(expected * 2)


if __name__ == "__main__":
    for table in ([0], [1, 0], [2, 0, 3, 1], [3, 2, 0, 4, 1], [3, 5, 4, 0, 2, 1]):
        for a in range(len(table)):
            for b in range(len(table)):
                check(table, a, b)
    print("Verified the independent shifts on both signed channels and all filled return words.")
