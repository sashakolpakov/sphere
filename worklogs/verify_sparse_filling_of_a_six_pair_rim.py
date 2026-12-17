"""Verify a sparse six-pair sphere filling on its native triangulation."""
from itertools import permutations, product
from math import comb, factorial
from fractions import Fraction

from regina import engine as regina

from verify_reversing_cycle_registrations import (
    compose, cycles, group_from_words, inverse, signed_words, triangulation,
)
from verify_two_rim_triangle_returns import rim_chart


# Cyclic square orders, grouped as A/B/C/D on opening, closing, dummy.
STYLES = (
    (1, 0, 5, 1, 0, 8, 2, 4, 5, 3, 2, 0),
    (6, 0, 5, 1, 0, 8, 7, 9, 7, 3, 7, 4),
    (6, 0, 9, 3, 10, 8, 7, 9, 7, 3, 8, 4),
    (8, 6, 8, 8, 11, 8, 8, 9, 8, 3, 8, 8),
)
# Root of each selected return, before inserting extra slots in the old gaps.
STARTS = (
    (0, 9),
    (0, 33),
    (1, 24, 72, 146, 149, 152, 155, 158, 161),
    (0, 2, 3, 6, 9, 12, 17, 22, 23, 25, 26, 28, 29, 31, 32, 34, 35,
     342, 345, 348, 351, 354, 357),
)
PHASES = (0, 5, 4, 0, 4, 4, 0, 0, 3, 1, 2, 4)


def square_choices():
    choices = []
    for p in permutations(range(4)):
        blocks = list(cycles(p))
        if any(c != sorted(c) for c in blocks):
            continue
        if sorted(sorted(c) for c in blocks) == [[0, 2], [1, 3]]:
            continue
        choices.append(p)
    assert len(choices) == 14
    return choices


def phased_rim(perm):
    k = len(perm)
    m = 3*k
    rho = tuple(range(1, 2*k)) + (0,) + tuple(range(2*k, m))
    tau = list(range(m))
    for i, entry in enumerate(perm):
        j, dummy = k+entry, 2*k+i
        tau[i], tau[j], tau[dummy] = j, dummy, i
    assert len(list(cycles(compose(rho, tau)))) == 1
    r, b, _, _, _ = rim_chart(tau, rho)
    sigma = (*range(2*m, 3*m), *range(m), *range(m, 2*m), *(3*m+t for t in tau))
    n = len(r)
    phase = [PHASES[s//k] for s in range(n)]
    rotation = tuple(3*(i//3)+(i+1)%3 for i in range(6*n))
    p, labels = [-1]*(6*n), [0]*(6*n)
    for s, target in enumerate(sigma):
        for j in range(3):
            x = 3*((phase[s]//3)*n+s)+j
            y = 3*((1-phase[target]//3)*n+target)+(phase[s]-j)%3
            p[x], p[y] = y, x
            labels[x], labels[y] = s+1, -s-1
    q = compose(inverse(rotation), p)
    return k, r, rotation, b, p, q, labels


def orbit_from(p, x):
    out = [x]
    y = p[x]
    while y != x:
        out.append(y)
        y = p[y]
    return out


def directed_comparisons(k, r):
    n = len(r)
    choices = square_choices()
    rims = [ring for ring in cycles(r) if len(ring) > 1]
    assert len(rims) == 2
    for layer, style in enumerate(STYLES):
        comparison = list(range(6*n))
        for i, j in enumerate(r):
            square = [3*i+1, 3*j, 3*(n+j)+1, 3*(n+i)]
            for t, target in enumerate(choices[style[i//k]]):
                comparison[square[t]] = square[target]
        for bank in range(2):
            for rim_index, ring in enumerate(rims):
                face = [3*(bank*n+s)+2 for s in (ring if not bank else ring[::-1])]
                length = len(face)
                if rim_index == 0:
                    # Upper main keeps indices not divisible by three.
                    # Lower main keeps even indices after a shift by one.
                    step, offset = ((3, 0), (2, 1))[bank]
                    support = [t for t in range(length) if (t+offset)%step]
                elif layer >= 2-bank:
                    support = list(range(length))
                else:
                    support = []
                for t, target in zip(support, support[-1:]+support[:-1]):
                    comparison[face[t]] = face[target]
        yield comparison


def verify():
    k, r, rotation, b, p, q, letters = phased_rim((2, 0, 4, 5, 3, 1))
    n = len(r)
    rows = []
    lanes = [set() for _ in rotation]
    joined = {}
    for level, comp in enumerate(directed_comparisons(k, r)):
        target = compose(comp, q)
        out_lane, in_lane = 4-level, 5+level
        for root in STARTS[level]:
            orbit = orbit_from(target, root)
            rows.append([letters[i] for i in orbit])
            for i in orbit:
                j, nxt = q[i], target[i]
                lanes[i].add(out_lane)
                lanes[j].add(in_lane)
                x, y = (j, in_lane), (nxt, out_lane)
                assert x not in joined and y not in joined
                joined[x], joined[y] = y, x
    size = len(rotation)
    number = {(i, 0): i for i in range(size)}
    for i, lane in enumerate(lanes):
        for h in sorted(lane):
            number[i, h] = size
            size += 1
    rot, ordinary, registration = ([-1]*size for _ in range(3))
    for i, lane in enumerate(lanes):
        path = [i, *(number[i,h] for h in sorted(lane)), rotation[i]]
        for x, y in zip(path, path[1:]):
            rot[x] = y
        ordinary[i] = b[i]
        registration[i] = p[i]
        for h in lane:
            x = number[i,h]
            registration[x] = number[q[i],9-h]
            ordinary[x] = number[joined[i,h]]
    assert compose(registration, compose(rot, registration)) == inverse(rot)
    assert sum(len(list(cycles(row))) for row in (
        rot, ordinary, compose(inverse(rot), ordinary))) == size+2*(k+2)
    pins = [[3*k+1], *([5*k+i+1] for i in range(k))]
    initial = signed_words(b, p, letters) + pins
    assert group_from_words(n, initial).abelianisation().rank() == 36
    assert len(rows) == 36 and sum(map(len, rows)) == 386
    assert group_from_words(n, initial+rows).countGenerators() == 0
    tri = triangulation((tuple(range(size)), rot, ordinary, registration))
    assert tri.size() == 2408 and tri.isConnected() and tri.isValid() and tri.isClosed()
    group = regina.GroupPresentation(tri.fundamentalGroup())
    group.simplify()
    assert group.countGenerators() == 0
    print("36 signed circuits, total length 386, closed 2408-tetrahedron native table, trivial group.")


def sheet_return(colours):
    d = len(colours)
    identity = tuple(range(len(colours[0])))
    value = identity
    for j in range(d):
        t = (2*j) % d
        value = compose(compose(inverse(colours[(t+1) % d]), colours[t]), value)
    return value


def check_repeated_orders():
    for h in (3, 5, 7):
        identity = tuple(range(h))
        shift = identity[1:] + identity[:1]
        count = 0
        for pi in permutations(identity):
            word = compose(inverse(pi), compose(shift, compose(pi, inverse(shift))))
            assert sheet_return((identity, shift, pi)) == word
            assert sheet_return((identity,)*3+(shift,)+(pi,)*5) == word
            count += len(list(cycles(word))) == 1
        assert count == 2*factorial(h)//(h+1)
    for h, d in ((3, 3), (3, 5), (5, 3)):
        identity = tuple(range(h))
        count = sum(len(list(cycles(sheet_return((identity, *p))))) == 1
                    for p in product(permutations(identity), repeat=d-1))
        expected = sum(Fraction((-1)**r, h*comb(h-1, r)**(d-2))
                       for r in range(h))
        assert Fraction(count, factorial(h)**(d-1)) == expected
    print("Verified the repeated-colour commutator and the full-contour counts.")


if __name__ == "__main__":
    check_repeated_orders()
    verify()
