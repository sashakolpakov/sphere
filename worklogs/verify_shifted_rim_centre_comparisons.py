"""Check the shifted two-rim stars and the actual disjoint centre comparisons."""
from itertools import permutations
from random import Random

from verify_prism_registrations_from_trivalent_maps import signature
from verify_reversing_cycle_registrations import compose, cycles, group_from_words, signed_words
from verify_two_rim_triangle_returns import rim_chart


def shifted_rims(order):
    k = len(order)
    m = 3*k
    n = 4*m
    rho = tuple(range(1, 2*k)) + (0,) + tuple(range(2*k, m))
    tau = list(range(m))
    for i, target in enumerate(order):
        j, l = k + target, 2*k + i
        tau[i], tau[j], tau[l] = j, l, i
    r, b, _, _, labels = rim_chart(tau, rho)
    sigma = (
        tuple(2*m + i for i in range(m)) + tuple(range(m))
        + tuple(m + i for i in range(m)) + tuple(3*m + t for t in tau)
    )
    p = [-1]*(6*n)
    q = p[:]
    for i, j in enumerate(sigma):
        phase = int(i < k)
        for t in range(3):
            x = 3*i + t
            for partner, shift in ((p, 0), (q, 1)):
                y = 3*(n+j) + (phase-t-shift) % 3
                partner[x], partner[y] = y, x
    return rho, tau, r, b, p, q, labels


def square_faces(r):
    n = len(r)
    faces = [[3*s+1, 3*r[s], 3*(n+r[s])+1, 3*(n+s)] for s in range(n)]
    for bank in (0, n):
        for orbit in cycles(r):
            faces.append([3*(bank+s)+2 for s in orbit])
    return faces


def inherited_labels(q, p, n):
    # All three directions from a top site carry its letter.  Shifts at A
    # permute the three copies of that same letter over its bottom site.
    lab = [0]*(6*n)
    for x in range(3*n):
        s = x//3 + 1
        lab[x], lab[p[x]] = s, -s
        assert q[x]//3 == p[x]//3
    return lab


def all_face_rows(q, labels, faces):
    owner = {x: i for i, face in enumerate(faces) for x in face}
    adj = [[] for _ in faces]
    for x, y in enumerate(q):
        if x < y:
            f, h = owner[x], owner[y]
            adj[f].append((h, labels[x]))
            adj[h].append((f, -labels[x]))
    rows = []
    at = {}
    for f in range(len(faces)):
        if f in at:
            continue
        at[f] = ()
        stack = [f]
        while stack:
            h = stack.pop()
            for j, w in adj[h]:
                if j in at:
                    rows.append((*at[h], w, *(-v for v in reversed(at[j]))))
                else:
                    at[j] = (*at[h], w)
                    stack.append(j)
    return rows


def verify(order, group_check):
    rho, tau, r, b, p, q, supplied = shifted_rims(order)
    k = len(order)
    m = 3*k
    n = 4*m
    assert len(list(cycles(compose(rho, tau)))) == 1
    lab = inherited_labels(q, p, n)
    assert supplied == lab
    faces = square_faces(r)
    c = list(range(6*n))

    def join(x, y):
        assert x != y and c[x] == x and c[y] == y
        c[x], c[y] = y, x

    def square(s, horizontal):
        t, rt, rb, bb = faces[s]
        if horizontal:
            join(t, rt)
            join(bb, rb)
        else:
            join(rt, bb)

    def cap(bank, u, v):
        join(3*(bank*n+u)+2, 3*(bank*n+v)+2)

    for i in range(k):
        j = tau[i]
        square(i, True)
        square(j, False)
        square(m+j, False)
        if i:
            cap(0, i, 2*m+j)
            cap(1, rho[j], 2*m+i-1)
    for i in range(3, k-1):
        s = 2*k-1-i
        cap(0, m+i, m+s)
        cap(1, m+i-3, m+s-1)

    for face in faces:
        pos = {x: i for i, x in enumerate(face)}
        stack = []
        for i, x in enumerate(face):
            j = pos[c[x]]
            if i < j:
                stack.append(j)
            if i > j:
                assert stack.pop() == i
        assert not stack

    def read(x):
        start = x
        raw = []
        while True:
            raw.append(lab[x])
            y = q[x]
            assert c[y] != y
            x = c[y]
            if x == start:
                return raw

    for i in range(3, k-1):
        s = 2*k-1-i
        j = tau[i-1]
        # The end path through the W diagonal of B_j has word c_j b_rho(j).
        expected = (m+i+1, -i, 2*m+j+1, m+rho[j]+1, -(i-1),
                    2*m+i-2, -(2*m+s), -(m+s+1))
        assert signature(read(3*(m+i)+2)) == signature(expected)

    if group_check:
        raw = signed_words(b, p, lab)
        roots = [(m+1,)] + [(m+2*k+i+1,) for i in range(k)]
        group = group_from_words(n, [*raw, *roots, *all_face_rows(q, lab, faces)])
        homology = group.abelianisation()
        assert homology.rank() == 0 and homology.countInvariantFactors() <= 2
        assert all(homology.invariantFactor(i) == 3 for i in range(homology.countInvariantFactors()))
        if k % 3:
            assert group.countGenerators() <= 1
    return rho, tau, r, b, p, q, lab, faces, c


if __name__ == '__main__':
    rng = Random(44013)
    charts = 0
    for k in (4, 6, 8, 10, 12, 14, 16):
        sample = list(range(k))
        done = 0
        while done < 4:
            rng.shuffle(sample)
            rho, tau, *_ = shifted_rims(sample)
            if len(list(cycles(compose(rho, tau)))) == 1:
                verify(sample, done == 0 and k <= 12)
                done += 1
                charts += 1
    for k in (4, 6):
        total = 0
        for order in permutations(range(k)):
            rho, tau, *_ = shifted_rims(order)
            total += len(list(cycles(compose(rho, tau)))) == 1
        from math import factorial
        assert total >= 2*factorial(k-2)
    print(f"Checked the actual disjoint return ledgers in {charts} full-rim charts.")
