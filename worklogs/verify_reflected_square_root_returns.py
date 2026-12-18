"""Compare the four cyclic words with the signed reflection and cut-cycle formulas."""

from collections import Counter
from itertools import permutations

from verify_modular_corner_returns import cycles
from verify_pairing_triples_in_the_modular_count import word_class
from verify_phase_port_cyclic_repair import cyclic_reduce


def word(letters):
    return word_class(tuple(cyclic_reduce(letters)))


def check(g):
    h = len(g)
    m = 2*h+1
    k = 2*m
    f = [0]*m
    y = [0]*m
    for i, target in enumerate(g, 1):
        other = m-1-target
        f[i], f[other] = other, i
        y[i], y[other] = i, -i
    pi = [2*f[v//2]+1-v%2 for v in range(k)]
    reflection = [(1-v)%k for v in range(k)]
    middle = [reflection[v] for v in pi]
    shifted = [(v+1)%k for v in middle]
    third = Counter(word(y[v//2] for v in o) for o in cycles(middle))
    fourth = Counter(word(y[v//2] for v in o) for o in cycles(shifted))
    third.pop((), None)
    fourth.pop((), None)
    expected3 = Counter(word(i+1 for i in o) for o in cycles(g))
    assert third == Counter({w:4*n for w,n in expected3.items()})
    z = [[i+1,g[i]+1] for i in range(h)]
    u = [g[g[i]] for i in range(h)]
    returns = [(v+1)%h for v in u]
    expected4 = Counter(word(letter for i in o for letter in z[i]) for o in cycles(returns) if 0 not in o)
    assert fourth == Counter({w:2*n for w,n in expected4.items()})
    geodesic_defect = h+1-len(cycles(u))-len(cycles(returns))
    num_even = sum(len(o)%2 == 0 for o in cycles(g))
    assert geodesic_defect >= 0 and geodesic_defect % 2 == 0
    # Compare the predicted free rank to the rational rank of the actual words.
    from fractions import Fraction
    pivots = {}
    for w in list(third)+list(fourth):
        row = [Fraction(w.count(i)-w.count(-i)) for i in range(1,h+1)]
        for i in range(h):
            if not row[i]:
                continue
            if i not in pivots:
                pivots[i] = [v/row[i] for v in row]
                break
            scale = row[i]
            row = [v-scale*a for v,a in zip(row,pivots[i])]
    assert h-len(pivots) == num_even+geodesic_defect


if __name__ == '__main__':
    for h in range(1,6):
        for g in permutations(range(h)):
            check(g)
    for g in ((1,4,5,2,0,3), (1,2,3,4,5,6,7,0), (1,0,4,2,3,6,7,8,5)):
        check(g)
    print('Verified the reflected cycle words, seam cancellation and free-rank count.')
