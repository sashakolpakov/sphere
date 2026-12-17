"""Verify the extra disjoint pair returns on the ordered even-address arc."""
from random import Random

from verify_prism_registrations_from_trivalent_maps import signature
from verify_reversing_cycle_registrations import compose, inverse, signed_words
from verify_shifted_rim_centre_comparisons import verify


def opening_order(sigma):
    n = len(sigma)
    k = 2*n
    cycle = tuple(range(1, k)) + (0,)
    permutation = []
    for t in range(n):
        permutation.extend((2*((t+1) % n), 2*sigma[t]+1))
    phase_order = compose(inverse(cycle), permutation)
    order = [-1]*k
    x = 0
    for j in range(k):
        order[x] = j
        x = phase_order[x]
    assert x == 0 and min(order) == 0
    return order


def binary_relation_rank(words):
    basis = {}
    for w in words:
        v = 0
        for x in w:
            v ^= 1 << (abs(x)-1)
        while v:
            i = v.bit_length()
            if i not in basis:
                basis[i] = v
                break
            v ^= basis[i]
    return len(basis)


def check(sigma):
    order = opening_order(sigma)
    rho, tau, r, b, p, q, lab, faces, c = verify(order, False)
    k = len(order)
    n = k//2
    m = 3*k
    slots = 4*m
    original = signed_words(b, p, lab)
    rank = binary_relation_rank([*original, *signed_words(c, q, lab)])

    def join(x, y):
        assert x != y and c[x] == x and c[y] == y
        c[x], c[y] = y, x

    def diagonal(s):
        _, rt, _, bb = faces[s]
        join(rt, bb)

    def cap(bank, x, y):
        join(3*(bank*slots+x)+2, 3*(bank*slots+y)+2)

    for i in range(k):
        diagonal(3*m+i)
        diagonal(2*m+i)
    for u in range(1, k):
        diagonal(m+u-1)
        cap(1, 3*m+u, u)
        if u % 2:
            cap(0, 2*m+u-1, 3*m+2*k+u-1)
    for t in range(1, n-1):
        u = 2*t
        cap(0, 3*m+2*k+u+1, 2*m+u-1)

    for face in faces:
        pos = {v: i for i, v in enumerate(face)}
        stack = []
        for i, x in enumerate(face):
            j = pos[c[x]]
            if i < j:
                stack.append(j)
            elif i > j:
                assert stack.pop() == i
        assert not stack

    def segment(u):
        dl = 3*m+2*k+u+1
        return [dl, u+1, dl, -(m+u+1), -(2*m+u)]

    for t in range(1, n-1):
        u = 2*t
        start = 3*(3*m+2*k+u+1)+2
        x = start
        raw = []
        while True:
            raw.append(lab[x])
            y = q[x]
            assert c[y] != y
            x = c[y]
            if x == start:
                break
        assert signature(raw) == signature([*segment(u+1), *segment(u)])
    assert binary_relation_rank([*original, *signed_words(c, q, lab)]) == rank+n-2


if __name__ == '__main__':
    rng = Random(161217)
    count = 0
    for n in (4, 6, 8, 10, 12, 16):
        for trial in range(4):
            row = list(range(n))
            rng.shuffle(row)
            sigma = list(range(n))
            for u, v in zip(row, row[1:]+row[:1]):
                sigma[u] = v
            check(sigma)
            count += 1
    print(f"Checked physical words, chord disjointness and binary rank gain on {count} ordered-arc charts.")
