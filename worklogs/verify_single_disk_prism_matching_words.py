"""Compare all signed return words of the single-disk terminal-prism chart."""

from collections import Counter
from random import Random

from verify_free_cotree_prism_terminal import ordinary_chart, terminal_chart
from verify_prism_matching_cap_switch import close_last_pair, switch
from verify_reversing_cycle_registrations import cycles, group_from_words, signed_words


class InternalMatching:
    def __init__(self, matching):
        self.matching = matching

    def shuffle(self, free):
        p = self.matching
        m = 3*(len(p)+4)
        free[:] = [5, 8]+[3*j+11 for i in range(len(p)) if i < p[i] for j in (i, p[i])]
        free.extend((1, 2, m-3, m-1))


def disk_chart(matching, split=False):
    h = len(matching)+4
    m = 3*h
    pi, _, r, b, q, labels, old, corner = terminal_chart(h, InternalMatching(matching))
    n = len(r)

    def top(i):
        return 3*i+2

    def lower_cap(i, j):
        x, y = top(n+i), top(n+j)
        assert corner[x] == x and corner[y] == y
        corner[x], corner[y] = y, x

    def open_top(i):
        x = top(i)
        y = corner[x]
        corner[x], corner[y] = x, y

    switch(corner, r, 5, 8)
    for root in range(2, h-1):
        i = 3*root
        k = i+4
        lower_cap(2*m+i, 3*m+i+2)
        lower_cap(k, 3*m+k)

    physical = [[] for _ in range(6 if split else 4)]
    for j in range(11, m-3, 3):
        i, k = j-5, j-1
        open_top(2*m+i)
        open_top(j)
        sq = 3*m+j
        t, rt, rb, bb = 3*sq+1, 3*r[sq], 3*(n+r[sq])+1, 3*(n+sq)
        assert corner[t] == bb and corner[rt] == rb
        corner[t], corner[rt], corner[rb], corner[bb] = rt, t, bb, rb
        positions = (j, 3*m+k, 2*m+j, 2*m+i)
        if split:
            x, y = top(n+j), top(n+2*m+j)
            assert corner[x] == y
            corner[x], corner[y] = x, y
            lower_cap(j, j-2)
            lower_cap(2*m+j, 3*m+j-2)
            positions = (j, 3*m+k, j-2, 2*m+i, 2*m+j, 3*m+j-2)
        for arc, pos in zip(physical, positions):
            arc.append(top(pos))
    close_last_pair(corner, r, pi)
    return r, b, q, labels, old, corner, tuple(x for arc in physical for x in arc)


def reduce_word(w):
    result = []
    for x in w:
        if x:
            if result and result[-1] == -x:
                result.pop()
            else:
                result.append(x)
    return result


def cyclic_word(w):
    s = reduce_word(w)
    while s and s[0] == -s[-1]:
        s = s[1:-1]
    if not s:
        return ()
    return min(tuple(v[i:]+v[:i]) for v in (s, [-x for x in reversed(s)]) for i in range(len(s)))


def ledger(ws):
    return Counter(key for w in ws if (key := cyclic_word(w)))


def predicted(p, caps, split):
    k = len(p)
    native = [0]*len(caps)
    words = [None]*len(caps)
    for i, j in enumerate(p):
        strands = [(i, k+j, (i+1,))]
        if split:
            strands.extend(((2*k+i, 3*k+j, (i+1,)), (4*k+i, 5*k+i, (i+1, j+1))))
        else:
            strands.append((2*k+i, 3*k+j, (i+1, j+1, i+1)))
        for a, b, word in strands:
            native[a], native[b] = b, a
            words[a] = word
            words[b] = tuple(-v for v in reversed(word))
    return [[v for t in face for v in words[t]]
            for face in cycles(tuple(caps[native[t]] for t in range(len(caps))))]


def project(k, mu, original_words):
    m = 3*(k+4)
    def term(label):
        role, j = divmod(abs(label)-1, m)
        if j % 3 != 2 or j < 11 or j >= m-3 or role not in (1, 2):
            return 0
        digit = (j-11)//3
        letter = digit+1 if role == 2 else -mu[digit]-1
        return letter if label > 0 else -letter
    return [[term(v) for v in w] for w in original_words]


def boundary_order(k, split):
    if split:
        return ([index for j in range(k) for index in (3*k+j, 5*k+j, 2*k+j)]+
                [index for j in reversed(range(k)) for index in (j, 4*k+j, k+j)])
    return (list(range(3*k, 4*k))+
            [index for j in reversed(range(k)) for index in (j, 2*k+j, k+j)])


def check(rng, k, split):
    shuffled = rng.sample(range(k), k)
    mu = [0]*k
    for a, b in zip(shuffled[::2], shuffled[1::2]):
        mu[a], mu[b] = b, a
    r, b, q, labels, old, corner, physical = disk_chart(mu, split)
    n = len(r)
    base = group_from_words(n, [*old, *signed_words(corner, q, labels)])
    assert base.countGenerators() == k and base.countRelations() == 0
    assert ordinary_chart(b, corner) == (True, 2)
    rot = tuple(3*r[i]+2 for i in range(n))
    live, inverse_port = set(physical), {v: i for i, v in enumerate(physical)}
    v = physical[3*k]
    contour = []
    while not contour or v != physical[3*k]:
        contour.append(inverse_port[v])
        v = rot[(v-2)//3]
        while v not in live:
            pair = corner[v]
            # The modified terminal has one bridge into the separate one-square component.
            if pair < 3*n and pair % 3 == 2:
                v = pair
            v = rot[(v-2)//3]
    assert contour == boundary_order(k, split)
    for planar in (True, False):
        order = contour[:] if planar else rng.sample(range(len(contour)), len(contour))
        caps = list(range(len(contour)))
        current = corner[:]
        while len(order) > 1:
            j = rng.randrange(len(order))
            a = order.pop(j)
            if rng.randrange(5):
                c = order.pop(j % len(order))
                s, t = physical[a], physical[c]
                current[s], current[t] = t, s
                caps[a], caps[c] = c, a
        if planar:
            assert ordinary_chart(b, current) == (True, 2)
        actual = [*old, *signed_words(current, q, labels)]
        wanted = predicted(mu, caps, split)
        assert ledger(project(k, mu, actual)) == ledger(wanted)
        full, small = group_from_words(n, actual), group_from_words(k, wanted)
        assert full.abelianisation() == small.abelianisation()
        if not small.countGenerators():
            assert not full.countGenerators()


if __name__ == '__main__':
    rng = Random(944120)
    for number in (2, 4, 6, 8):
        for _ in range(6):
            for split in (False, True):
                check(rng, number, split)
    print('96 four- and six-port matchings with exact native cycle words, including 48 planar caps.')
