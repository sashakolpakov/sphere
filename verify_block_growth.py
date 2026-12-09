"""Exact arithmetic checks for the 49/100 bound. The polynomial checks use SymPy."""
from fractions import Fraction as F
from itertools import combinations_with_replacement

import sympy as s


def mixed():
    x, y, z = s.symbols('x y z', nonnegative=True)
    sectors = [
        (x, x+y, x+y+z, 'abc'),
        (x, x+y+z, x+y, 'acb'),
        (4*x+3*y, 4*x+3*y+z, 3*x+3*y, 'cab-high'),
        (4*x+4*y, 4*x+4*y+z, 3*x, 'cab-low'),
    ]
    for a, b, c, tag in sectors:
        m = a/2
        n = 2*(a if tag in ('abc','acb') else c)/3
        p = 2*(b if tag == 'abc' else c)/3
        t = n if tag == 'cab-low' else m
        u = a+b+c-m-n-p+t
        pair_unions = [a+b-m, a+c-n, b+c-p]
        for pair in pair_unions:
            assert min(s.Poly(u-pair, x, y, z).coeffs()) >= 0
        diff = (s.Rational(9,20)*(1/a+1/b)+s.Rational(2,3)/c
                -sum(1/v for v in pair_unions)+1/u)
        poly = s.Poly(s.together(diff).as_numer_denom()[0], x, y, z)
        assert min(poly.coeffs()) >= 0
        print(tag, 'monomials', len(poly.terms()), 'least coefficient', min(poly.coeffs()))


def pure():
    failures = set()
    checks = 0
    for a in range(2,101):
        for b,c in combinations_with_replacement(range(a,a+4),2):
            m, n, p = a//2, a//2, b//2
            for t in range(1,m+1):
                if a == b == c == 2*t:
                    continue  # A closed component of exactly a tetrahedra, but N>100.
                difference = sum(F(1,2*d)-F(1,12*d*(d+1)) for d in (a,b,c))
                difference -= F(1,a+b-m) + F(1,a+c-n) + F(1,b+c-p)
                difference += F(1,a+b+c-m-n-p+t)
                checks += 1
                if difference < 0:
                    failures.add((a,b,c,t))
    expected = {(a,a,a+1,a//2) for a in range(2,101,2)}
    assert failures == expected
    print('pure face inequalities', checks, 'defective tuples', len(failures))


def pure_symbolic():
    x = s.symbols('x', nonnegative=True)
    for parity in (0, 1):
        a = 2*x+2+parity
        least = []
        for h, j in combinations_with_replacement(range(4), 2):
            b, c = a+h, a+j
            m = x+1
            p = x+1+(parity+h)//2
            t = m-int(parity == 0 and h == 0 and j in (0,1))
            difference = sum(s.Rational(1,2)/d-1/(12*d*(d+1)) for d in (a,b,c))
            difference -= 1/(a+b-m)+1/(a+c-m)+1/(b+c-p)
            difference += 1/(a+b+c-2*m-p+t)
            coefficients = s.Poly(s.together(difference).as_numer_denom()[0], x).all_coeffs()
            assert min(coefficients) > 0
            least.append(min(coefficients))
        print('pure parity', parity, 'least coefficients', least)


def blocks():
    a, h = s.symbols('a h')
    theta = s.Rational(1,12)
    common = (1/a+1/(2*(a+1))-2/(3*a)-4/(3*a+2)+1/(2*a+1))
    deficit = theta*(2/(a*(a+1))+1/((a+1)*(a+2)))-common
    weights = (1+(a-1)/(2*(a+1))+theta*(2/(a+1)+(a-1)/((a+1)*(a+2)))
               +(3*a-2)*(s.Rational(1,4)+theta/6))
    gap = s.factor(a-weights-2*a*deficit)
    poly = s.Poly(gap.as_numer_denom()[0].subs(a,h+4),h)
    assert min(poly.coeffs()) > 0
    assert deficit.subs(a,2) == s.Rational(1,720)
    assert F(1,6)-F(13,144) > F(4,720)  # Two parallel-edge circuits, no third.
    minimum = F(23,25)**2/84-F(1,2*101*102)
    assert minimum > F(1,100)
    print('block numerator', poly.all_coeffs(), 'final minimum', minimum)


if __name__ == '__main__':
    mixed()
    pure_symbolic()
    pure()
    blocks()
