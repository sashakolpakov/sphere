"""Read two simultaneously installed cycle families on independent registrations."""

from collections import defaultdict
from itertools import combinations

from verify_detached_sextuple_returns import (
    add_returns, check_action, cyclic_reduce, cycles, detached, eliminate_short_rows, site, then,
)
from verify_pairing_triples_in_the_modular_count import word_class


def reduce_word(word):
    result = []
    for letter in word:
        if not letter:
            continue
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return result


def make_table(pi, sigma, phase=1):
    """Open the common face and match each positive six-cycle to its designated owner."""
    e, r, old_t, labels = add_returns(detached(pi), pi)
    t = old_t[:]
    k = len(pi)
    plus, minus = [], []
    for i in range(k):
        block = 168 * k + 14 * i
        physical = 3 * site(17, i, pi)
        pos = [physical, block + 7, physical + 1, block + 12, block + 4, physical + 2]
        neg = [block + 13, block + 6, old_t[physical + 1], old_t[physical + 2],
               old_t[physical], block + 5]
        assert [r[d] for d in pos] == pos[1:] + pos[:1]
        for n, d in enumerate(neg):
            r[d] = neg[n - 1]
        plus.append(pos)
        minus.append(neg)
    for i, target in enumerate(sigma):
        for number, a in enumerate(plus[i]):
            b = minus[target][(number + phase) % 6]
            t[a], t[b] = b, a
            labels[b] = -labels[a]
    return (e, r, t, labels), old_t, plus, minus


def check_visit_rotations(pi, table):
    e, r, _, _ = table
    k = len(pi)
    n = 28*k
    pieces = defaultdict(list)
    visit = {}
    for orbit in cycles(r):
        original = next(d for d in orbit if d < 6*n)
        physical = (original // 3) % n
        if physical < 24*k:
            index, offset = divmod(physical % (6*k), 6)
            owner = 2*index + int(offset >= 2)
        else:
            owner = 2*((physical - 24*k) // 4) + 1
        pieces[owner].append(orbit)
        visit.update({d: owner for d in orbit})
    for v, orbits in pieces.items():
        slots = [d for orbit in orbits for d in orbit]
        external = {d for d in slots if visit[e[d]] != v}
        assert len(external) == 2
        unseen = set(slots)
        faces = 0
        exposed = []
        while unseen:
            d = next(iter(unseen))
            face = []
            while d in unseen:
                unseen.remove(d)
                face.append(d)
                next_slot = r[d]
                d = next_slot if next_slot in external else e[next_slot]
            faces += 1
            if external.intersection(face):
                exposed.append(len(face))
        if v == 0:
            assert (len(slots), len(orbits), faces, sorted(exposed)) == (54, 17, 13, [1, 9])
        elif v % 2 == 0:
            assert (len(slots), len(orbits), faces, exposed) == (54, 16, 12, [10])
        else:
            marked = int(v == 2*pi[0] + 1)
            assert (len(slots), len(orbits), faces, exposed) == (128, 40+marked, 25-marked, [20])


def reduction_away_from_the_six_ports(pi, table, plus, minus):
    e, _, t, labels = table
    special = {d for side in (plus, minus) for packet in side for d in packet}
    untouched = [[labels[d] for d in orbit] for orbit in cycles(then(t, e))
                 if special.isdisjoint(orbit)]
    images, further = eliminate_short_rows(max(labels), untouched)
    assert not further
    formal = {}
    for i in range(len(pi)):
        for local, letter in [(0, 3*i + 1), (1, 3*i + 2), (17, 3*i + 3)]:
            image = images[1 + site(local, i, pi)]
            assert image and image not in formal and -image not in formal
            formal[image], formal[-image] = letter, -letter
    pivot = images[-1]
    assert pivot and pivot not in formal and -pivot not in formal
    formal[pivot], formal[-pivot] = 3*len(pi) + 1, -3*len(pi) - 1
    formal[0] = 0
    return {label: formal[images[abs(label)] * (1 if label > 0 else -1)]
            for label in labels}


def check_native_segments(pi, table, plus, minus, rename):
    e, _, t, labels = table
    k = len(pi)
    mark = 3*k + 1
    sites = {(i, j, sign): dart
             for sign, side in ((1, plus), (-1, minus))
             for i, packet in enumerate(side)
             for j, dart in enumerate(packet)}
    endpoints = {d: data for data, d in sites.items()}
    for i in range(k):
        a, b = 3*i + 1, 3*i + 2
        following = (i+1) % k
        step_word = [3*following + 1] if following else [mark]
        intervals = [
            ((i, 0, 1), (i, 3, -1), [-a]),
            ((i, 0, -1), (i, 1, -1), []),
            ((i, 1, 1), (i, 3, 1), [-a, b]),
            ((i, 2, 1), (i, 4, -1), [-b, a, -b, a, -b]),
            ((i, 2, -1), (following, 5, 1), step_word),
            ((i, 4, 1), (i, 5, -1), [-a]),
        ]
        for left, right, expected in intervals:
            for start, end, word in ((left, right, expected),
                                     (right, left, [-l for l in reversed(expected)])):
                d = e[sites[start]]
                path = []
                while d not in endpoints:
                    path.append(rename[labels[d]])
                    d = e[t[d]]
                assert endpoints[d] == end and reduce_word(path) == word



def track_records(pi, sigma, table, old_t):
    _, r, t, _ = table
    j = then(r, t)
    k = len(pi)

    def read(owner, flag):
        if len(flag) == 1:
            return 168*k + 14*owner + flag[0]
        sign, role, colour = flag
        d = 3*site(role, owner, pi) + colour
        return d if sign > 0 else old_t[d]

    def reverse(darts):
        return [j[d] for d in reversed(darts)]

    tracks = [[], []]
    for i, other in enumerate(sigma):
        start = [read(i, flag) for flag in [(1, 0, 1), (1, 20, 1), (4,)]]
        through = read(other, (-1, 17, 1))
        a_tail = [read(i, flag) for flag in [
            (1, 2, 2), (-1, 1, 2), (-1, 14, 2), (1, 8, 1), (-1, 1, 1), (1, 7, 0)]]
        c_tail = [read(i, flag) for flag in [(1, 2, 2), (1, 22, 2), (1, 1, 2)]]
        tracks[0].append(start + [through] + reverse(a_tail))
        tracks[1].append([read(other, (-1, 17, 2))] + reverse(c_tail))
    return tracks


def add_tracks(table, tracks, pi, sigma):
    base_e, base_r, base_t, base_labels = table
    e, r, t, labels = [row[:] for row in table]
    j = then(base_r, base_t)
    pos = {d: (v, index) for v, orbit in enumerate(cycles(then(base_r, base_e)))
           for index, d in enumerate(orbit)}
    slots = defaultdict(list)
    inverse = {x: i for i, x in enumerate(sigma)}
    turns = defaultdict(list)
    for lane, permutation in enumerate((pi, [inverse[j] for j in pi])):
        for orbit in cycles(permutation):
            path = [d for i in orbit for d in tracks[lane][i]]
            start = len(r)
            for d in path:
                a = len(r)
                for offset, orig in enumerate((d, j[d])):
                    # At the common positive packed corner, the C track precedes the A track.
                    order = (1-lane) * (1 if base_labels[orig] > 0 else -1)
                    slots[orig].append((order, a+offset))
                    labels.append(base_labels[orig])
                e.extend((None, None))
                r.extend((None, None))
                t.extend((a+1, a))
            end = len(r)
            for p in range(start+1, end, 2):
                q = p+1 if p+1 < end else start
                e[p], e[q] = q, p
            for a, d in zip(path[-1:] + path[:-1], path):
                u = j[a]
                v, x = pos[u]
                w, y = pos[d]
                assert v == w
                left = x, (1-lane) * (1 if base_labels[u] > 0 else -1)
                right = y, (1-lane) * (1 if base_labels[d] > 0 else -1)
                turns[v].append(sorted((left, right)))
    for chords in turns.values():
        for (a, b), (c, d) in combinations(chords, 2):
            assert len({a, b, c, d}) == 4 and (a < c < b) == (a < d < b)
    for d, items in slots.items():
        ordered = [slot for rank, slot in sorted(items)]
        for a, b in zip([d] + ordered, ordered + [base_r[d]]):
            r[a] = b
    return e, r, t, labels


def check(pi, sigma):
    table, old_t, plus, minus = make_table(pi, sigma)
    e, r, t, labels = table
    k = len(pi)
    check_action(table)
    check_visit_rotations(pi, table)
    faces = cycles(then(r, e))
    assert max(map(len, faces)) == 30*k
    rename = reduction_away_from_the_six_ports(pi, table, plus, minus)
    check_native_segments(pi, table, plus, minus, rename)
    paths = track_records(pi, sigma, table, old_t)
    expected = []
    inverse = {x: i for i, x in enumerate(sigma)}
    for role, step in enumerate((pi, [inverse[x] for x in pi])):
        words = []
        for i, path in enumerate(paths[role]):
            a, b, c = 3*i+1, 3*i+2, 3*i+3
            word = [b, -a, b]
            if role:
                word = [-c, -b, a]
            assert reduce_word(rename[labels[d]] for d in path) == word
            words.append(word)
        expected.extend(word_class(tuple(cyclic_reduce(x for i in orb for x in words[i]))) for orb in cycles(step))
    final = add_tracks(table, paths, pi, sigma)
    check_action(final)
    e2, r2, t2, labels2 = final
    assert len(e2) == 210*k and then(t2, e2)[:len(e)] == then(t, e)
    new_words = [word_class(tuple(cyclic_reduce(rename[labels2[d]] for d in orb)))
                 for orb in cycles(then(t2, e2)) if orb[0] >= len(e)]
    assert sorted(new_words) == sorted(expected * 2)


if __name__ == "__main__":
    for pi, sigma in [([0], [0]), ([1, 0], [0, 1]), ([2, 3, 1, 0], [1, 0, 3, 2]),
                      ([4, 0, 3, 2, 1], [3, 2, 4, 0, 1]),
                      ([1, 0, 5, 4, 3, 2], [5, 3, 0, 1, 4, 2])]:
        check(pi, sigma)
    print("Verified the complete mother actions, all lane turns, and both registered word families.")
