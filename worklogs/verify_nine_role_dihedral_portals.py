"""Check the symbolic peripheral matrices and actual two-reflection role arrows."""

from functools import reduce

from sympy import Matrix

from verify_four_comparisons_for_paired_doublets import compose, cycles, inverse
from verify_fixed_barbell_action import CHOICES, RESTRICTED


def perimeter(slot, u, k, mul, inv):
    product = lambda *args: reduce(mul, args)
    if slot == 5:
        s = product(inv(u), inv(u), k, u, k)
        w = mul(s, k)
        b = mul(k, u)
        c = mul(b, inv(w))
        a = mul(b, c)
        e = product(inv(a), k, a)
    else:
        s = product(k, inv(u), inv(u), k, u)
        w = mul(k, s)
        b = mul(inv(w), u)
        c = product(s, b, inv(w)) if slot == 3 else mul(b, inv(w))
        a = mul(b, c)
        e = product(inv(a), s, w, a)
    f = mul(e, inv(a))
    return e, s, [a, b, c, u, w, f, f]


def check_matrices(slot, width):
    p = Matrix([[1, 1], [0, 1]])
    k = Matrix([[0, 1], [1, 0]])
    e, s, _ = perimeter(slot, p.inv()*k, k, lambda a, b: a*b, lambda a: a.inv())
    assert e*s == Matrix([[width-1, -width], [width, -width-1]])
    assert s**2 == e**2 == Matrix.eye(2)


def check_polygon_lift(slot, t=11, m=3):
    mul = lambda a, b: compose(b, a)  # arrows in order crossed
    n = t*m
    identity = list(range(n))
    p = [i-i%t+(i+1)%t for i in identity]
    k = [i-i%t+(-i)%t for i in identity]
    e, s, arrows = perimeter(slot, mul(inverse(p), k), k, mul, inverse)
    assert mul(e, e) == mul(s, s) == identity
    r = mul(e, s)
    assert sorted(map(len, cycles(r))) == [t]*m
    linker = identity.copy()
    for i in range(m):
        linker[i*t] = ((i+1) % m)*t
    clock = mul(r, linker)
    assert len(cycles(clock)) == 1
    x = [(i+1)*n+j if i<8 else clock[j] for i in range(9) for j in range(n)]
    y = [CHOICES[0][i]*n+g[j] for i, g in enumerate([identity]+arrows+[identity]) for j in range(n)]
    transition = compose(inverse(x), y)
    z = compose(inverse(transition), compose(y, transition))
    for i, role in enumerate(RESTRICTED):
        voltage = e if i == 6 else s if i in (1, slot) else identity
        assert z[i*n:(i+1)*n] == [role*n+j for j in voltage]
    assert len(cycles(z)) + len(cycles(compose(x, z))) == 9*n + 1
    return 9*n


if __name__ == '__main__':
    for slot, width in ((3, 5), (4, 7), (5, 3)):
        check_matrices(slot, width)
        size = check_polygon_lift(slot)
        print(f'Role {slot}: width {width}, true planar restricted chart on {size} sheets')
