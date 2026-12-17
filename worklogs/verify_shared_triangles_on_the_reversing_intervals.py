"""Check the actual reversing intervals and two simultaneous comparisons on their stations."""
from fractions import Fraction
from itertools import permutations
from random import Random

from verify_doubled_station_quaternion_registers import comp, defect
from verify_three_cycle_two_registers import cycles, inverse


def packet(s, length):
    d = len(s)
    c = tuple((j+1) % d for j in range(d))
    s_inv = inverse(s)
    total = sum(length)
    p = []
    offsets = []
    start = 0
    for j, size in enumerate(length):
        assert size % 2 == 1 and size == length[s[j]]
        offsets.append(start)
        start += size
        p_j = j
        for _ in range(size):
            p_j = s[p_j]
        p.append(p_j)
    w = comp(s, inverse(c), s_inv, inverse(c))
    v = comp(c, inverse(p), inverse(c), inverse(p))
    a = tuple(offsets[s[j]]+length[j]-1-t for j in range(d) for t in range(length[j]))
    b = tuple((i+1) % total for i in range(total))
    u0 = comp(a, inverse(b), inverse(a), inverse(b))
    v0 = comp(b, inverse(a), inverse(b), inverse(a))
    assert cycles(u0) == total-d+cycles(w) and cycles(v0) == cycles(v)
    assert cycles(comp(v0, u0)) == cycles(comp(v, w))
    return w, v, a, b


def rational_nullity(a, b):
    m = len(a)
    pivots = {}
    for r, t in enumerate((a, b, comp(b, a))):
        for i in range(m):
            row = {r*m+i: Fraction(1), ((r+1) % 3)*m+t[i]: Fraction(1),
                   ((r-1) % 3)*m+i: Fraction(-1)}
            while row:
                j = min(row)
                cf = row[j]
                if j not in pivots:
                    pivots[j] = {l: val/cf for l, val in row.items()}
                    break
                for l, val in pivots[j].items():
                    curr = row.get(l, 0)-cf*val
                    if curr:
                        row[l] = curr
                    else:
                        row.pop(l, None)
    return 3*m-len(pivots)


def hypertree(pi, check_rational=False):
    g = len(pi)
    k = 4*g+1
    R = tuple((-j) % k for j in range(k))
    z = tuple((i+1) % k for i in range(k))
    A = list(range(k))
    for i in range(g):
        s, t = 2*i+1, 2*(pi[i]+1)
        A[s], A[-s], A[t] = (-s) % k, t, s
    p = comp(R, A)
    q = comp(p, R, p)
    s = tuple(3*s_r[j]+r for j in range(k) for r, s_r in enumerate((p, q, p)))
    length = tuple(3 if r in (0, 2) and p[j] != j else 1 for j in range(k) for r in range(3))
    w, v, a, b = packet(s, length)
    assert len(a) == 24*g+3
    assert cycles(w) == k and defect(v) == k-1
    cube = comp(v, w, v, w, v, w)
    expected = comp(A, z, A, inverse(z))
    assert all(cube[3*j] == 3*expected[j] for j in range(k))
    full = cycles(comp(v, w)) == 1
    if all(pi[pi[i]] == i for i in range(g)):
        assert full
    if full and check_rational:
        rank = rational_nullity(a, b)
        assert rank >= 2*g
        return rank
    return None


def live_comparison(s, t, l1):
    k = len(s)
    z = tuple((i+1) % k for i in range(k))
    s2 = comp(inverse(z), s, z)
    sigma = tuple(3*s_r[j]+r for j in range(k) for r, s_r in enumerate((s, t, s2)))
    assert all(t[j] == j or l1[j] == l1[t[j]] for j in range(k))
    length = tuple((1, l1[j], 5)[r] for j in range(k) for r in range(3))
    w, v, _, _ = packet(sigma, length)
    M = []
    for j, power in enumerate(l1):
        p = j
        for _ in range(power):
            p = t[p]
        M.append(p)
    d1 = defect(comp(s, M))
    d2 = defect(comp(inverse(s), z, M, inverse(z)))
    gap = defect(comp(M, z, M, inverse(z)))
    F = comp(inverse(t), inverse(z), t, inverse(z))
    G = comp(inverse(t), inverse(M), inverse(z), inverse(M), t, inverse(z))
    assert cycles(w) == cycles(F) and cycles(comp(v, w)) == cycles(G)
    assert defect(v) == d1+d2
    assert gap == defect(comp(inverse(F), G))
    if cycles(G) == 1 and defect(w)+defect(v) == 3*k-1:
        assert d1+d2 == gap


if __name__ == '__main__':
    for g in range(1, 7):
        for pi in permutations(range(g)):
            hypertree(pi)
    for pi in ((0,), (1, 0), (2, 1, 0), (0, 3, 2, 1)):
        print(f'width {len(pi)}, native rational rank {hypertree(pi, True)}')
    rng = Random(318)
    for k in (3, 5, 7, 9):
        for _ in range(64):
            shuffled = rng.sample(range(k), k)
            s = list(range(k))
            for i in range(0, k-2, 3):
                x, y, l = shuffled[i:i+3]
                s[x], s[y], s[l] = y, l, x
            t = tuple(rng.sample(range(k), k))
            lengths = [0]*k
            for i in range(k):
                if lengths[i]:
                    continue
                value = rng.choice((1, 3, 5))
                j = i
                while not lengths[j]:
                    lengths[j] = value
                    j = t[j]
            live_comparison(s, t, lengths)
    print('All permutation, interval and geodesic identities passed.')
