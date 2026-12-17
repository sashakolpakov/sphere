"""Exact effective-chain coefficients at reduced rank two for planar cubic face charts."""
from collections import Counter
from fractions import Fraction
from itertools import product

from regina import engine as regina

from census_spheres_from_six_site_face_charts import all_maps
from verify_clock_cycle_substitution import cycles
from verify_matching_conjugates_on_six_site_faces import matchings


def chain_states(left, right, generator):
    for phase in range(3):
        yield 0, [(i, right[(phase-j) % 3], generator) for j, i in enumerate(left)]
    for i, j in product(range(3), repeat=2):
        yield 1, [(left[i], right[j], generator),
                  (left[(i+1) % 3], left[(i+2) % 3], 0),
                  (right[(j+1) % 3], right[(j+2) % 3], 0)]


def trivial(s, terms):
    mate, letters = [-1]*12, [0]*12
    for a, b, x in terms:
        mate[a], mate[b] = b, a
        letters[a], letters[b] = x, -x
    group = regina.GroupPresentation(2)
    seen = set()
    for start in range(12):
        if start in seen:
            continue
        word = regina.GroupExpression()
        x = start
        while x not in seen:
            name = letters[x]
            if name:
                word.addTermLast(abs(name)-1, 1 if name > 0 else -1)
            seen.update((x, mate[x]))
            x = s[mate[x]]
        assert x == start
        group.addRelation(word)
    group.simplify()
    if group.countGenerators() == 0:
        return True
    assert not group.abelianisation().isTrivial(), str(group)
    return False


def coefficients():
    result = Counter()
    for u, s, aut, components in all_maps(4):
        if components != 1:
            continue
        ports = cycles(u)
        for pairs in matchings(list(range(4))):
            first, second = [tuple(ports[x] for x in pair) for pair in pairs]
            for a, b in product(chain_states(*first, 1), chain_states(*second, 2)):
                if trivial(s, a[1] + b[1]):
                    result[a[0], b[0]] += Fraction(1, aut)
    return result


def totals(m, coeffs):
    a = coeffs[0, 0]
    b = coeffs[1, 0] + coeffs[0, 1]
    c = coeffs[1, 1]
    full_sum = (4 ** (m+1)-1)//3
    d_sum = Fraction(full_sum-(m+1), 3)
    dd_sum = Fraction((m+1)*(4**m+1)-2*full_sum, 9)
    answer = 6*(m+2)*((m+1)*a+d_sum*b+dd_sum*c)
    assert answer.denominator == 1
    return int(answer)


if __name__ == '__main__':
    coeffs = coefficients()
    assert coeffs[0, 0] == Fraction(109, 4)
    assert coeffs[1, 0] + coeffs[0, 1] == 161
    assert coeffs[1, 1] == 216
    print(dict(coeffs))
    for N in range(1, 9):
        e = 2*N
        count = totals(e-2, coeffs)
        assert 6*count == e*((54*e-37)*4**e-87*e+19)
        print(N, count)
