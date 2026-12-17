"""Check the cactus invariants and forest recognition on literal square rows."""

from collections import Counter
from itertools import permutations

from verify_reversing_cycle_registrations import (
    compose,
    cycles,
    group_from_words,
    inverse,
)
from verify_tree_square_groups_for_the_four_letter_test import rooted_trees


def orbit_partition(*actions):
    names = [-1] * len(actions[0])
    parts = []
    for i, name in enumerate(names):
        if name >= 0:
            continue
        stack = [i]
        part = []
        names[i] = len(parts)
        while stack:
            site = stack.pop()
            part.append(site)
            for action in actions:
                nxt = action[site]
                if names[nxt] < 0:
                    names[nxt] = names[i]
                    stack.append(nxt)
        parts.append(part)
    return parts, names


def binary_rank(words):
    pivots = {}
    for word in words:
        bits = 0
        for letter in word:
            if letter:
                bits ^= 1 << (abs(letter) - 1)
        while bits and bits.bit_length() in pivots:
            bits ^= pivots[bits.bit_length()]
        if bits:
            pivots[bits.bit_length()] = bits
    return len(pivots)


def check(s, t, p, q):
    m = len(s)
    c, d = compose(s, q), compose(p, t)
    if compose(c, p) != compose(p, c) or compose(d, q) != compose(q, d):
        return None
    x, y = [0] * m, [0] * m
    letters = 0
    for action, names in ((p, x), (q, y)):
        for i, j in enumerate(action):
            if i < j:
                letters += 1
                names[i], names[j] = letters, -letters
    words = [[x[i], y[p[i]], -x[c[i]], -y[i]] for i in range(m)]
    words += [[y[i], x[t[q[i]]], -y[d[i]], -x[t[i]]] for i in range(m)]
    native_betti = letters - binary_rank(words)

    pq = compose(p, q)
    k = compose(pq, pq)
    black = compose(p, compose(inverse(s), p))
    white = compose(q, compose(inverse(t), q))
    assert compose(black, s) == k == compose(t, white)
    face_parts, face = orbit_partition(k)
    bparts, bn = orbit_partition(s, black)
    wparts, wn = orbit_partition(t, white)
    assert 2 * len(list(cycles(s))) + len(face_parts) == m + 2 * len(bparts)
    assert 2 * len(list(cycles(t))) + len(face_parts) == m + 2 * len(wparts)
    assert len(bparts) + len(wparts) == len(face_parts) + 1
    swapped = sum(bn[p[part[0]]] > index for index, part in enumerate(bparts))
    swapped += sum(wn[q[part[0]]] > index for index, part in enumerate(wparts))
    bp, bv = orbit_partition(s, p)
    wp, wv = orbit_partition(t, q)
    closed = sum(all(p[i] != i for i in a) for a in bp)
    closed += sum(all(q[i] != i for i in a) for a in wp)
    assert len(bp) + len(wp) + swapped == len(face_parts) + 1

    circuits = []
    components, _ = orbit_partition(p, q)
    for part in components:
        if any(i == p[i] or i == q[i] for i in part):
            continue
        point = part[0]
        word = []
        circuit = []
        while not circuit or point != part[0]:
            assert len(circuit) < m
            circuit.extend([point, p[point]])
            word.extend([x[point], y[p[point]]])
            point = q[p[point]]
        assert set(circuit) == set(part)
        faces = list(dict.fromkeys(face[i] for i in circuit))
        assert len(faces) == (4 if len(part) % 4 == 0 else 2)
        face_walk = [face[i] for i in circuit[:len(faces)]]
        assert len(set(face_walk)) == len(faces)
        for j, (left, right) in enumerate(zip(face_walk, face_walk[1:] + face_walk[:1])):
            endpoint = bv if j % 2 == 0 else wv
            assert endpoint[face_parts[left][0]] == endpoint[face_parts[right][0]]
        circuits.append(word)

    quotient_betti = letters - binary_rank(words + circuits)
    assert quotient_betti == closed - len(circuits)
    assert len(circuits) <= swapped <= closed <= len(circuits) + native_betti
    if not circuits and not closed:
        real_words = [[letter for letter in word if letter] for word in words]
        assert group_from_words(letters, real_words).countGenerators() == 0
    return bool(circuits), not native_betti


if __name__ == '__main__':
    for m in range(1, 7):
        involutions = [p for p in permutations(range(m)) if inverse(p) == p]
        results = Counter()
        for a, t in rooted_trees(m):
            s = inverse(a)
            for p in involutions:
                for q in involutions:
                    outcome = check(s, t, p, q)
                    if outcome is not None:
                        results[outcome] += 1
        print(m, dict(results))
