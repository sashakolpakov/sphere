"""Verify a shared conjugating chart, its private gap choices, and its residual tail."""
from itertools import permutations
from unittest.mock import patch
import verify_two_face_portal_word_certificates as portals
from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_multiband_green_paths import ordered_slots
from verify_single_use_donor_prefixes import donor_words
from verify_two_face_portal_word_certificates import compile_certificate


def selected_face(order, rows, words, marks, initial_corner):
    """Pair the literal boundary stream and count the separating paired chords."""
    stack, pairs, coordinates, marked = [], [], {}, []
    position = 0
    if initial_corner:
        marked.append(position)
        position += 1
    for b in order:
        for k in range(len(words[b]) + 1):
            if k == marks[b]:
                marked.append(position)
                position += 1
            if k < len(words[b]):
                index = rows[b][k]
                letter = words[b][k]
                coordinates[index] = position
                position += 1
                if stack and stack[-1][0] == -letter:
                    pairs.append((stack.pop()[1], index))
                else:
                    stack.append((letter, index))
    assert not stack
    total = 0
    for u, v in pairs:
        a, b = coordinates[u], coordinates[v]
        between = sum(a < k < b for k in marked)
        total += 0 < between < len(marked)
    return pairs, total


def check(p, physical=False):
    n = len(p)
    outer, original, names, prefixes = donor_words(n, p)
    lower = [tuple(names[s] for s in sorted(range(t), key=lambda s: -p[s]) if p[s] < v)
             for t, v in enumerate(p)]
    images = {i: (i,) for i in range(1, len(outer) + 1)}
    for t, z in enumerate(names):
        k = lower[t]
        images[z] = multiply(inverse(k), (z,), k)
        later = lower[t+1] if t+1<n else ()
        images[z+1] = multiply(inverse(k), (z+1,), later)
    words = {b: evaluate(w, images) for b, w in original.items()}
    assert all(evaluate(q, images) == k for q, k in zip(prefixes, lower))
    assert len(words[0]) == 4*n
    forward, backward = ordered_slots(tuple(range(1, len(outer) + 1)), tuple(i+1 for i in outer))
    assert not multiply(*(words[b] for b in forward))
    assert not multiply(*(tuple(reversed(words[b])) for b in backward))
    marks = {b: 0 for b in words}
    for t, z in enumerate(names):
        k = lower[t]
        a = next(b for b, w in original.items() if b % 2 and w == (z,))
        b = next(j for j, w in original.items() if j % 2 and w == (z+1,))
        marks[a] = marks[b-1] = marks[b] = len(k)
        marks[a-1], marks[a+1] = 0, len(words[a+1])
        if not t:
            start = forward.index(b-1)
        assert words[a-1] == k
        assert words[a+1] == multiply(inverse(k), (-z,))
        assert words[b-1] == words[a]
        assert words[a] == multiply(inverse(k), (z,), k)
        assert not multiply(words[a-1], words[a], words[a+1])
        assert multiply(words[a-1], words[a+1]) == (-z,)
        assert forward[forward.index(a)+1] == b
        # The unit at the gap of the private b is surrounded by matched arms.
        later = lower[t+1] if t+1<n else ()
        assert multiply(words[a], words[b]) == multiply(inverse(k), (z, z+1), later)
    # Higher ranks distinct: the terminal y words insert each new z into its rank order.
    pending = ()
    for t, z in enumerate(names):
        pending = multiply(pending, images[z])
        assert pending == tuple(names[s] for s in sorted(range(t+1), key=lambda s: -p[s]))
    rows = {}
    size = 0
    for band, word in words.items():
        rows[band] = list(range(size, size + len(word)))
        size += len(word)
    first, cost_first = selected_face(forward[start:] + forward[:start], rows, words, marks, True)
    second, cost_second = selected_face(list(reversed(backward)), rows, words, marks, False)
    travel = sum(sum(min(p[t:t+2]) < v < max(p[t:t+2]) for v in p[:t])
                 for t in range(n-1))
    assert cost_first <= 10 * n + travel
    assert cost_second <= 10 * n
    if physical:
        with patch.object(portals, 'fill_faces', return_value=(rows, [first, second])):
            compile_certificate(tuple(i+1 for i in outer), words)
    return (forward, backward), rows, (first, second)


if __name__ == '__main__':
    count = physical = 0
    for n in range(1, 6):
        for p in permutations(range(n)):
            compile_case = n <= 3
            check(p, compile_case)
            count += 1
            physical += compile_case
    print(f'{count} charts checked in both face orders, including {physical} native compilations')
