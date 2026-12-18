"""Read every signed return after putting four return channels through one star pair."""

from itertools import combinations

from verify_cycle_restriction_returns import cycles
from verify_factorial_three_corner_registrations import compose, inverse, verify_caps
from verify_modular_corner_returns import cubic_chart
from verify_pairing_triples_in_the_modular_count import then, word_class


def verify_packet_words():
    from verify_phase_port_cyclic_repair import eliminate_short_rows, setup

    phases, _, _, _ = setup([0])
    p, minus, u = verify_caps([0])
    h, x = compose(p, minus), compose(p, inverse(u))
    inverses = [compose(inverse(f), h) for f in [list(range(28)), p, x]]
    successor = []
    for site in range(28):
        for colour in range(3):
            target = (colour + phases[site]) % 3
            successor.append(3 * inverses[target][site] + target)
    ordinary = [[1 + d // 3 for d in orbit] for orbit in cycles(successor)
                if not {2, 8}.intersection(orbit)]
    images, remaining = eliminate_short_rows(28, ordinary)
    assert remaining == []
    a, b, c = images[1], images[2], images[18]
    assert len({abs(a), abs(b), abs(c)}) == 3
    assert set(map(abs, images)) == {0, abs(a), abs(b), abs(c)}
    expected = [[-c, -b, a], [b], [-c, -a, b, c], [-c, -a, -c, -a]]
    site_words = [[-18, -2, -23, -3], [2, 24], [-18, 23, 2, 18], [-18, 23, -18, -8]]
    actual = [[(1 if v > 0 else -1) * images[abs(v)] for v in word] for word in site_words]
    assert [[x for x in word if x] for word in actual] == expected


def check(registration, shift):
    k = len(registration)
    width = 6 * k
    p, minus, u = verify_caps(registration)
    h, x = compose(p, minus), compose(p, inverse(u))
    n = len(p)
    e, r, t, labels = cubic_chart((tuple(range(n)), p, x), h)
    phases = {6 * i + 1 for i in range(k)} | {2 * width + 6 * j + 5 for j in registration}
    for site, endpoint in enumerate(h):
        for colour in range(3):
            left = 3 * site + colour
            right = 3 * (n + endpoint) + (colour + (site in phases)) % 3
            t[left], t[right] = right, left

    b, edge = then(r, e), then(r, t)
    angular = {dart: (face, pos) for face, orbit in enumerate(cycles(b)) for pos, dart in enumerate(orbit)}
    paths = []
    lanes = {}
    for i, j in enumerate(registration):
        pivot, packed = 6 * i, 6 * j
        short = [3 * (pivot + 1) + 1, 3 * (3 * width + packed + 5) + 2]
        long = [edge[3 * (2 * width + packed + 5)], edge[3 * (pivot + 1) + 2],
                edge[3 * (3 * width + packed + 4) + 2], edge[3 * (packed + 2) + 2]]
        pivot_one = [edge[3 * (2 * width + packed + 5)], 3 * (3 * width + packed + 4),
                     3 * (pivot + 1), 3 * (2 * width + packed + 5) + 1]
        pivot_two = [edge[3 * (2 * width + packed + 5)], 3 * (3 * width + packed + 4),
                     edge[3 * (2 * width + packed + 5) + 2], edge[3 * (width + pivot + 1) + 2]]
        paths.extend([long, short, pivot_one, pivot_two])
        for path_index, path, at, order in [(4*i, long, 0, 2), (4*i+2, pivot_one, 0, 1),
                                            (4*i+3, pivot_two, 0, 0), (4*i+2, pivot_one, 1, 0),
                                            (4*i+3, pivot_two, 1, 1)]:
            dart = path[at]
            lanes[path_index, dart] = order if labels[dart] > 0 else -order
            lanes[path_index, edge[dart]] = -lanes[path_index, dart]

    def position(path_index, dart):
        return angular[dart][0], (angular[dart][1], lanes.get((path_index, dart), 0))

    starts = [path[0] for path in paths]
    ends = [edge[path[-1]] for path in paths]
    assert len({angular[d][0] for d in starts}) == len({angular[d][0] for d in ends}) == 1
    assert angular[starts[0]][0] != angular[ends[0]][0]
    turns = {}
    flags = []
    for path_index, path in enumerate(paths):
        strip = [v for d in path for v in (d, edge[d])]
        flags.append(strip)
        for arriving, leaving in zip(strip[1:-1:2], strip[2:-1:2]):
            face, a = position(path_index, arriving)
            other, b_pos = position(path_index, leaving)
            assert face == other and face not in {angular[starts[0]][0], angular[ends[0]][0]}
            turns.setdefault(face, []).append(tuple(sorted((a, b_pos))))
    assert sum(map(len, flags)) == 28 * k
    for pairs in turns.values():
        for (a, b_pos), (c, d) in combinations(pairs, 2):
            assert (a < c < b_pos) == (a < d < b_pos)

    old_size = len(e)
    new_size = old_size + 36 * k
    new_e, new_r, new_t = [row + [-1] * (36 * k) for row in (e, r, t)]
    new_labels = labels + [0] * (36 * k)
    source_star, target_star = old_size + 28 * k, old_size + 32 * k
    cursor = old_size
    transition = []
    inserted = {}
    for channel, strip in enumerate(flags):
        i, lane = divmod(channel, 4)
        for offset, dart in enumerate(strip):
            slot = cursor + offset
            inserted.setdefault(dart, []).append((position(channel, dart)[1], slot))
            new_t[slot] = cursor + (offset ^ 1)
            new_labels[slot] = labels[dart]
        for a, c in zip(range(cursor + 1, cursor + len(strip) - 1, 2),
                        range(cursor + 2, cursor + len(strip) - 1, 2)):
            new_e[a], new_e[c] = c, a
        for a, c in [(cursor, source_star + channel), (cursor + len(strip) - 1, target_star + channel)]:
            new_e[a], new_e[c] = c, a
        cursor += len(strip)
        target_index = registration[i] + int(lane == 1) if lane < 2 else i
        dest = 4 * ((target_index + shift) % k) + lane
        transition.append(dest)
        a, c = target_star + channel, source_star + dest
        new_t[a], new_t[c] = c, a
        new_labels[a], new_labels[c] = n + 1, -(n + 1)

    for dart, slots in inserted.items():
        ordered = [slot for key, slot in sorted(slots)]
        for a, c in zip([dart] + ordered, ordered + [r[dart]]):
            new_r[a] = c

    for base, ports in [(source_star, starts), (target_star, ends)]:
        order = sorted(range(4 * k), key=lambda index: position(index, ports[index])[1], reverse=True)
        for previous, following in zip(order, order[1:] + order[:1]):
            new_r[base + previous] = base + following

    identity = tuple(range(new_size))
    assert min(new_e + new_r + new_t) >= 0
    assert then(new_e, new_e) == then(new_t, new_t) == identity
    rt = then(new_r, new_t)
    assert then(rt, rt) == identity
    assert len(cycles(new_e)) + len(cycles(new_r)) + len(cycles(then(new_r, new_e))) == new_size + 2
    successor = then(new_t, new_e)
    assert successor[:old_size] == then(t, e)
    expected = []
    for orbit in cycles(transition):
        expected.append(word_class(tuple(letter for channel in orbit for letter in
                                         [*(labels[d] for d in paths[channel]), n + 1])))
    actual = [word_class(tuple(new_labels[d] for d in orbit))
              for orbit in cycles(successor) if orbit[0] >= old_size]
    assert sorted(actual) == sorted(expected * 2)


if __name__ == "__main__":
    verify_packet_words()
    for registration in ([0], [1, 0], [2, 0, 3, 1], [3, 2, 0, 4, 1], [3, 5, 4, 0, 2, 1]):
        for shift in range(len(registration)):
            check(registration, shift)
    print("Verified all four return families, angular turns, paired involutions, and Euler equality.")
