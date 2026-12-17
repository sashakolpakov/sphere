"""Verify the state basis, the disjoint involution caps and the two signed lane addresses."""

from itertools import permutations
from random import Random

from cut_registered_corner_ribbon import cut_normal_ribbon
from verify_fission_table_with_a_square_root import TABLE, right_word
from verify_hidden_full_root_height_clock import build
from verify_mixed_returns_on_the_crossed_height_banks import skip_zero
from verify_reversing_cycle_registrations import cycles, inverse


def moving_phases(q):
    b = len(q)
    assert b % 2 and len(list(cycles(q))) == 1
    n = 3*b
    seam = tuple((q[q[i]]-1) % b for i in range(b))
    v = tuple(3*seam[i//3]+2 if i % 3 == 2 else i for i in range(n))
    k = tuple(3*(i//3)+1-i%3 if i % 3 < 2 else i for i in range(n))
    prev = inverse(q)
    d = [0]*n
    for i in range(b):
        d[3*i], d[3*prev[i]+2], d[3*i+1] = 3*prev[i]+2, 3*i+1, 3*q[i]
    d = tuple(d)
    f = tuple((i+1) % n for i in range(n))
    assert right_word(d, d) == right_word(v, f)
    return {'A': right_word(d, inverse(v), k), 'D': d, 'K': k, 'B': tuple(range(n))}


def entries():
    table = {}
    for square, row in enumerate(TABLE):
        for slot, cell in enumerate((None,) + row):
            if (square, slot) == (14, 2):
                cell = (13, 'K')
            table[square, slot] = cell if isinstance(cell, tuple) else (cell, 'B')
    return table


def movements(q):
    b = len(q)
    n = 3*b
    e = lambda i: (i+1,)
    p = lambda i: (i+b+1,)

    def invert(word):
        return tuple(t if abs(t) <= b else -t for t in reversed(word))

    def reduce_words(*words):
        out = []
        for word in words:
            for t in word:
                if out and (out[-1] == -t or (out[-1] == t and abs(t) <= b)):
                    out.pop()
                else:
                    out.append(t)
        return tuple(out)

    h, z = {}, {}
    for i, previous in enumerate(inverse(q)):
        h[3*i] = h[3*i+1] = e(i)
        h[3*previous+2] = reduce_words(invert(p(i)), invert(p(q[i])))
        z[3*i] = reduce_words(e(i), p(i))
        z[3*previous+2] = reduce_words(p(q[i]), e(i))
        z[3*i+1] = invert(p(q[i]))
    ph = moving_phases(q)
    assert all(reduce_words(z[i], h[j], z[j]) == () for i, j in enumerate(ph['D']))
    values = []
    for i in range(n):
        hi, zi, t = h[i], z[i], h[ph['A'][i]]
        values.append((hi, zi, reduce_words(t, invert(zi)), (), t, zi, reduce_words(hi, zi),
                       (), zi, invert(zi), t, invert(t), zi, hi))
    return ph, values, invert


def frontier(q):
    b = len(q)
    n = 3*b
    half = 60*n
    ph, vals, invert = movements(q)
    table = entries()
    keep = [table[t//(4*n), t%4][0] not in (None, 3, 7) for t in range(half)]
    native, _ = build(ph)
    successor = skip_zero(native, keep)
    darts = sorted(successor)
    index = {d: i for i, d in enumerate(darts)}
    rot = tuple(index[successor[d]] for d in darts)
    partner = tuple(index[(d+half) % (2*half)] for d in darts)

    def state(d):
        s = d % half
        kind, phase = table[s//(4*n), s%4]
        word = vals[ph[phase][s//4 % n]][kind]
        return invert(word) if d < half else word

    words = tuple(state(d) for d in darts)
    ai = inverse(ph['A'])
    def cap_dart(x):
        return index[half + 4*(2*n + ai[x]) + 1]

    caps = [(cap_dart(3*i), cap_dart(3*i+1)) for i in range(b)]
    assert all(words[t] == words[u] == (i+1,) for i, (t,u) in enumerate(caps))
    signs = tuple(1 if i < j else -1 for i, j in enumerate(partner))
    rot, partner, _, sources = cut_normal_ribbon(rot, partner, signs, caps)
    return rot, partner, [darts[t] for t in sources], [words[t] for t in sources]


def lane_addresses(q):
    b = len(q)
    rot, partner, raw, words = frontier(q)
    n = 3*b
    half = 60*n
    disks = sorted(cycles(rot), key=len, reverse=True)
    def gaps(disk, residue):
        marks = []
        for i, t in enumerate(disk):
            s = raw[t] % half
            address = s//4 % n
            if (s//(4*n), s%4, address%3) == (0, 2, residue):
                marks.append((i, address//3))
        assert len(marks) == b
        result = {}
        for k, (i, name) in enumerate(marks):
            old = marks[k-1][0]
            for j in range((i-old) % len(disk)):
                result[disk[(i-j) % len(disk)]] = name
        return result
    u, v = gaps(disks[0], 2), gaps(disks[1], 1)
    seen = set()
    for t, left in u.items():
        word = words[t]
        if partner[t] not in v or len(word) != 1 or abs(word[0]) <= b:
            continue
        right = v[partner[t]]
        i = abs(word[0])-b-1
        previous = inverse(q)[i]
        if word[0] > 0:
            assert (left, right) == (i, previous)
        else:
            assert (left, right) == (previous, (i-1) % b)
        seen.add((i, word[0] > 0))
    assert len(seen) == 2*b


if __name__ == '__main__':
    rng = Random(20261217)
    count = 0
    for b in (3, 5, 7, 9, 13):
        orders = permutations(range(1, b)) if b <= 5 else (
            rng.sample(range(1, b), b-1) for _ in range(12))
        for order in orders:
            cycle = (0, *order)
            q = [0]*b
            for a, z in zip(cycle, cycle[1:]+cycle[:1]):
                q[a] = z
            lane_addresses(q)
            count += 1
    print(f'Checked both signed lane addresses and the native involution caps on {count} cycles.')
